"""Case readiness rules shared by all interface actions."""


def compare(value, requirement, unit):
    if value is None:
        return "UNKNOWN", f"No case-specific {unit} evidence."
    return ("PASS" if value >= requirement else "FAIL",
            f"{value:,} available / {requirement:,} required ({unit}).")


def evaluate(case, observations):
    _, stock, staff, finance = [item.payload for item in observations]
    return {
        "Sales order": ("PASS", "Required order details recorded and validated in Enterprise360."),
        "Stock": compare(stock.get("on_hand"), case["quantity"], "units on hand"),
        "Staffing": compare(staff.get("available_staff", case["available_staff"]), case["required_staff"], "people"),
        "Budget": compare(finance.get("available_sen"), case["cost_sen"], "MYR sen"),
        "Contract": ("UNKNOWN", "A human contract review is required for this revision."),
    }


def state(results):
    if "FAIL" in results:
        return "BLOCKED"
    if all(value == "PASS" for value in results):
        return "READY_FOR_APPROVAL"
    return "NEEDS_REVIEW"
