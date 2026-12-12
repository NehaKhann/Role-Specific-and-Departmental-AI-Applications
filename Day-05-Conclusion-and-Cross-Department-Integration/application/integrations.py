"""Read-only departmental adapters. Service health never substitutes for business facts."""
from dataclasses import dataclass
import json
import os
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import ProxyHandler, HTTPRedirectHandler, Request, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


HTTP = build_opener(ProxyHandler({}), NoRedirect())
ASSISTANT_MODEL = "qwen2.5:3b"


@dataclass(frozen=True)
class Observation:
    source: str
    mode: str
    payload: dict
    endpoint: str | None = None
    error: str | None = None


def request_json(url, *, body=None, timeout=2):
    content = None if body is None else json.dumps(body).encode()
    request = Request(url, data=content, headers={"Content-Type": "application/json"})
    with HTTP.open(request, timeout=timeout) as response:
        return json.loads(response.read(2_000_001))


def source(name, port, path, transform):
    url = f"http://127.0.0.1:{port}{path}"
    try:
        return Observation(name, "LIVE", transform(request_json(url)), url)
    except (URLError, OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        return Observation(name, "UNAVAILABLE", {}, url, type(exc).__name__)


def health(payload):
    if payload["status"] != "ok":
        raise ValueError("Unexpected service health response")
    return {"health": "ok", "scope": "Service reachability only"}


def sales(payload):
    accounts, opportunities = payload["account_count"], payload["opportunity_count"]
    stages = payload["stages"]
    example = payload["example"]
    if (payload["synthetic"] is not True or payload["source"] != "crm_sqlite"
            or any(type(n) is not int or n < 0 for n in (accounts, opportunities))
            or not isinstance(stages, dict)
            or any(type(n) is not int or n <= 0 for n in stages.values())
            or sum(stages.values()) != opportunities):
        raise ValueError("Invalid stored CRM summary")
    if opportunities:
        if (not isinstance(example, dict)
                or not all(isinstance(example.get(k), str) and example[k] for k in ("opportunity_id", "account_id", "stage"))
                or example["stage"] not in stages):
            raise ValueError("Invalid stored opportunity")
    elif example is not None:
        raise ValueError("Expected no example for an empty pipeline")
    return {"context_only": True, "source": "crm_sqlite", "account_count": accounts,
            "opportunity_count": opportunities, "stages": stages, "example": example}


def workforce(payload, on):
    active, leave = payload["active_headcount"], payload["on_approved_leave"]
    if (payload["synthetic"] is not True or payload["department"] != "Operations" or payload["date"] != on
            or payload["case_staffing_confirmed"] is not False
            or any(type(n) is not int or n < 0 for n in (active, leave)) or leave > active):
        raise ValueError("Invalid workforce context")
    return {"context_only": True, "department": "Operations", "date": on,
            "active_headcount": active, "on_approved_leave": leave,
            "scope": "Aggregate headcount and approved leave. No case assignment or shift availability."}


def stock(payload, sku):
    if not isinstance(payload, list) or not all(isinstance(row, dict) for row in payload):
        raise ValueError("Expected inventory rows")
    matches = [row for row in payload if row.get("sku") == sku]
    if not matches:
        return {"sku": sku}
    units = matches[0]["stock"]
    if len(matches) != 1 or type(units) is not int or units < 0:
        raise ValueError("Invalid stock")
    return {"sku": sku, "on_hand": units}


def budget(payload, period, contract):
    if not isinstance(payload["budgets"], list) or not isinstance(payload["contracts"], list):
        raise ValueError("Expected budget and contract rows")
    matches = [r for r in payload["budgets"] if r["department"] == "Operations" and r["period"] == period]
    result = {"period": period, "department": "Operations", "currency": "MYR"}
    if matches:
        row, = matches
        amount, actual, variance = (row[k] for k in ("amount", "actual", "variance"))
        if any(type(n) is not int for n in (amount, actual, variance)) or amount - actual != variance:
            raise ValueError("Invalid budget arithmetic")
        result.update(available_sen=variance, allocation_sen=amount, posted_expense_sen=actual)
    result["contract_reference_matched"] = bool(contract and any(
        str(row.get("id")) == contract for row in payload["contracts"]
    ))
    return result


def collect(case):
    if case["mode"] == "FIXTURE":
        scenario = case["scenario"]
        return [
            Observation("Sales", "FIXTURE", {"scope": "Synthetic order entered in hub"}),
            Observation("Supply Chain", "FIXTURE", {"sku": case["sku"], **(
                {"on_hand": 80 if scenario == "stock_short" else 120} if case["sku"] == "GLV-101" else {})}),
            Observation("Human Resources", "FIXTURE",
                        {} if scenario == "staff_missing" else {"available_staff": 4}),
            Observation("Finance, Legal and Compliance", "FIXTURE",
                        {"available_sen": 600000 if scenario == "budget_short" else 1000000}),
        ]
    period = case["requested_date"][:7]
    return [
        source("Sales", int(os.environ.get("E360_CRM_PORT", "3103")), "/api/integrations/sales", sales),
        source("Supply Chain", 8101, "/inventory?" + urlencode({"search": case["sku"]}),
               lambda rows: stock(rows, case["sku"])),
        source("Human Resources", 3102, "/api/integrations/workforce?" + urlencode({"on": case["requested_date"]}),
               lambda data: workforce(data, case["requested_date"])),
        source("Finance, Legal and Compliance", 8104, "/api/records?" + urlencode({"period": period}),
               lambda data: budget(data, period, case["contract_ref"])),
    ]


def assistant(case, evidence, gates):
    gaps = [gate["gate_name"] for gate in gates if gate["result"] != "PASS"]
    status = "Review " + ", ".join(gaps) + "." if gaps else "All recorded gates pass. A manager decides."
    facts = [{key: row[key] for key in ("evidence_id", "source", "mode", "payload_json")} for row in evidence
             if row["mode"] != "UNAVAILABLE"]
    ids = [row["evidence_id"] for row in facts]
    fallback = {"mode": "Deterministic", "summary": status if gates else "Assess the case before requesting a summary.",
                "citations": ids}
    if not facts or len(facts) < 4 or os.getenv("E360_OLLAMA") != "1":
        return fallback
    actions = {
        "Stock": "Ask Supply Chain to confirm stock for the requested product.",
        "Staffing": "Ask the workforce coordinator to confirm case-specific staffing.",
        "Budget": "Ask Finance to reconcile the budget or revise the estimated cost.",
        "Contract": "Ask Legal to record human contract review for this revision.",
    }
    options = [actions[gate] for gate in gaps if gate in actions]
    if not options:
        options = ["Review the passing evidence and ask a manager to decide."]
    try:
        response = request_json("http://127.0.0.1:11434/api/generate", timeout=20, body={
            "model": ASSISTANT_MODEL, "stream": False, "options": {"temperature": 0, "num_predict": 240},
            "format": {"type": "object", "properties": {
                "action": {"type": "string", "enum": options},
                "citations": {"type": "array", "items": {"type": "string", "enum": ids},
                              "minItems": 1, "maxItems": 4}},
                "required": ["action", "citations"], "additionalProperties": False},
            "prompt": "Choose one next action for the recorded failed or unknown checks. "
                      "Use only the supplied facts. Cite evidence IDs and return JSON with action and citations. "
                      + json.dumps({"options": options, "facts": facts, "gates": gates}),
        })
        answer = json.loads(response["response"])
        citations = answer["citations"]
        if (answer["action"] in options and isinstance(citations, list) and citations
                and all(isinstance(v, str) and v in ids for v in citations)):
            return {"mode": "Ollama", "summary": status + " " + answer["action"], "citations": citations}
    except (URLError, OSError, ValueError, TypeError, KeyError):
        pass
    return fallback
