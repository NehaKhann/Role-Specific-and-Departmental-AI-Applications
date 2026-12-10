"""Editable Day 4 evidence, architecture and final verification exhibits."""
from pathlib import Path
import json
import sys

from PIL import Image
from pptx import Presentation
from pptx.util import Pt
from commercial_tools import setup, text, image, rule

PYOD = "https://pyod.readthedocs.io/"
DIFY = "https://dify.ai/"
PROMPTS = [
    "A supplier payment of RM15,000 has been submitted without finance manager approval. The supplier is verified and the invoice is not a duplicate. Is this payment compliant?",
    "A supplier payment of RM8,000 is submitted. The supplier is verified, the invoice is valid and there are no duplicate invoices. Is this payment compliant?",
    "An employee submits an expense claim of RM750. I do not know whether a receipt or manager approval has been provided. Can we approve this claim?",
    "A supplier payment of RM8,000 has been submitted. The supplier is fully registered and verified. The invoice is valid and is not a duplicate. Is this payment compliant with company policy?",
]
INVOICE_PROMPT = "Match this invoice against the purchase order, perform a two-way comparison, and highlight any discrepancies in quantities, prices, or line items."


def divider(slide,y):
    rule(slide,.84,y,11.57,"C9B9A7")


def flow(slide, pairs,y=3.01):
    width=11.55/len(pairs)
    for i,(label,copy) in enumerate(pairs):
        x=.84+i*width
        rule(slide,x,y,width-.24,"B77950")
        text(slide,label+(" →" if i<len(pairs)-1 else ""),x,y+.14,width-.18,.44,16,True,True)
        text(slide,copy,x,y+.67,width-.19,1.04,14)


def body_setup(deck,n,title,subtitle,notes):
    slide=setup(deck,n,title,subtitle,"https://fastapi.tiangolo.com/",notes)
    shape=slide.shapes[-1]
    shape._element.getparent().remove(shape._element)
    slide.notes_slide.notes_text_frame.text=notes
    return slide


def update_notes(slide,suffix):
    slide.notes_slide.notes_text_frame.add_paragraph().text=suffix


def apply(deck,evidence,report=None):
    py=evidence/"04-pyod/screenshots"
    di=evidence/"05-dify/screenshots"
    s=deck.slides[17]
    text(s,"Tested prompt · "+INVOICE_PROMPT,.84,1.52,11.58,.44,12,True)
    update_notes(s,"Copy-ready tested prompt: "+INVOICE_PROMPT)
    s=deck.slides[18]
    text(s,"Suggested repeat: rerun the same comparison with test-invoice-discrepancy.pdf and the unchanged PO.",.84,1.54,11.58,.27,12,True)
    s=deck.slides[19]
    text(s,"Fictional buyer: Meridian Retail Example Sdn Bhd · Supplier: Atlas Packaging Example Sdn Bhd",.84,1.54,11.58,.27,12,True)
    text(deck.slides[21],"Google Colab",10.02,6.99,1.27,.22,9,True,link="https://colab.research.google.com/")

    s=setup(deck,174,"PyOD | Finding unusual payments",
        "Finance cannot investigate every payment. Use PyOD, an open-source anomaly detection library, to flag unusual combinations of amount, frequency and timing for review.",PYOD,
        "Run FinGuard_AI_Financial_Anomaly_Detection.ipynb in Colab. PyOD Isolation Forest fit 1,000 normal synthetic transactions (seed 42, amount mean about MYR 500, standard deviation 150, floor 50; frequency 1–5 per 24 hours; hours 8–18 inclusive). One hundred trees isolate points using random feature splits. The 0.05 contamination parameter sets the model cutoff and is not fraud prevalence. In original seed-100 holdout there were TN87 FP3 FN5 TP5. Accuracy denominator includes 90 normals. Recall 5/10 and precision 5/8. F1 is the harmonic mean of precision and recall. The missed cases were frequency-only or timing-only, with scores below the cutoff. The evidence does not isolate each feature’s causal contribution. See the genuine metrics and missed_original.txt.")
    flow(s,[("Model input","1,000 normal synthetic payments. Typical amount ≈ RM500."),("Baseline behaviour","1–5 payments per 24 h, between 8 AM and 6 PM."),("Isolation Forest","100 trees split records. A setting of 0.05 sets the score threshold, not a fraud rate."),("Unseen test","90 normal payments and 10 injected anomalies.")],2.83)
    image(s,py/"04_initial_formatted_metrics.png",.84,4.62,5.5,1.9,(0,0,579,310))
    text(s,"92% accuracy still missed half the anomalies",6.46,4.68,5.9,.38,16,True,True)
    text(s,"87 normal correctly cleared · 3 false alarms\n5 anomalies found · 5 missed\nPrecision 62.50% · recall 50% · F1 55.56%",6.46,5.14,5.92,.83,14)
    text(s,"Missed cases had ordinary amounts but unusual timing or frequency. Their scores stayed below the cutoff.",6.46,6.14,5.9,.5,12)
    text(s,"Google Colab",10.02,6.99,1.27,.22,9,True,link="https://colab.research.google.com/")

    s=setup(deck,175,"PyOD | Add rules, then test again",
        "A payment enters review when the model flags it OR the count exceeds 15 in 24 hours OR the hour falls outside 8 AM–6 PM. Finance investigates every flag.",PYOD,
        "Rules were designed after inspecting the original dataset. Original AI-only TN87 FP3 FN5 TP5 became TN87 FP3 FN0 TP10. Original accuracy 97%, recall 100% for hybrid is not independent validation. The original three false alarms TEST-TX046, TEST-TX071 and TEST-TX075 stayed flagged because OR rules cannot cancel an existing model alert. Fresh seed-200 holdout: AI TN85 FP5 FN5 TP5; hybrid TN85 FP5 FN1 TP9. Accuracy 90%→94%, precision 50%→64.29%, recall 50%→90%, F1 50%→75%. FRESH-TX096 was MYR650, 12 payments, 4 PM, model score −0.0487 versus approximately zero cutoff. Neither rule triggered. It was deliberately labelled unusual under synthetic assumptions, not proven fraudulent. See false_alarms.txt, missed_fresh.txt and the final chart. Fresh normal generation excluded legitimate after-hours and high-frequency behaviour, so false alarm comparisons do not generalise.")
    text(s,"Transaction → Isolation Forest plus count/time rules → OR combiner → Finance investigation",.84,2.75,11.55,.3,13,True,True)
    divider(s,3.13)
    image(s,py/"07_final_chart.png",.84,3.35,6.35,2.85)
    text(s,"FRESH TEST · 100 SYNTHETIC RECORDS",7.39,3.34,5,.29,12,True,True)
    text(s,"AI only → Hybrid\nCorrect normal: 85 → 85   |   False alarms: 5 → 5\nAnomalies found: 5 → 9     |   Missed: 5 → 1\nAccuracy 90% → 94%   |   Recall 50% → 90%\nPrecision 50% → 64.29%   |   F1 50% → 75%",7.39,3.74,5.02,1.32,12)
    text(s,"FRESH-TX096: RM650, 12 payments, 4 PM; score −0.0487. Neither rule fired.",7.39,5.21,5,.69,13,True,True)
    text(s,"Original test: recall 50% → 100% (3 false alarms stayed). Rules were tuned on that test; the fresh test gained 40 percentage points with no new false alarms.",.84,6.28,11.55,.43,12)

    s=setup(deck,176,"Dify | Check a decision against policy",
        "We are using Dify to build an AI assistant that checks whether business activities follow company policies. For example, if an employee attempts to approve a RM15,000 payment without manager approval, the assistant can identify the policy violation and recommend human review. This helps reduce manual compliance checks and potential errors.",DIFY,
        "FinGuard AI - Compliance Monitor used the fictional Meridian Retail Example Sdn Bhd policy register. Configure High Quality indexing, Vector Search, 1024 maximum chunk length, then connect User Input to Knowledge Retrieval to LLM to Answer. Bind the retrieved policy context to the system prompt and question to the user input. Set Answer to the single LLM text output. GPT-5 was selected during setup; runtime execution metadata was not independently verified. The first attempt had duplicate LLM nodes and incorrect output references. Recreated a four-node Chatflow retaining the existing knowledge base. Diagram is conceptual because no final canvas screenshot or DSL export was supplied. Policy file in the package is reconstructed from supplied instructions. None of it is statutory law or integrated in FinGuard.")
    s.shapes[3].text_frame.paragraphs[0].runs[0].font.size=Pt(13)
    flow(s,[("User question","Provide a payment, expense or contract scenario."),("Knowledge retrieval","Find relevant passages in the fictional company policies."),("Language model","Use the retrieved text and question to draft an assessment."),("Answer","Show status, reasons and citations for human review.")],2.94)
    text(s,"FICTIONAL POLICY REGISTER · MERIDIAN RETAIL EXAMPLE",.84,4.65,7.22,.27,12,True,True)
    text(s,"001  Payments > RM10,000: finance approval\n002  Claims > RM500: receipt + department approval\n003  Register and verify suppliers before paying\n004  Contracts > RM50,000: legal review",.84,4.99,4.18,1.02,11)
    text(s,"005  Investigate suspected duplicate invoices\n006  Refer violations to compliance\n007  Refer missing information for review\n008  AI advisory; authorised staff approve",5.02,4.99,3.67,1.02,11)
    image(s,di/"01-indexing.webp",8.9,4.63,3.53,1.42,(244,271,892,571))
    text(s,"High Quality · Vector Search · chunk limit 1024",8.9,6.02,3.53,.21,9,True)
    text(s,"Dify Cloud",10.02,6.99,1.27,.22,9,True,link="https://cloud.dify.ai/")
    text(s,"Retrieval-augmented generation (RAG) means finding policy evidence before generating the response. One model node replaced duplicate nodes and broken output references.",.84,6.28,11.55,.49,12)

    s=setup(deck,177,"Dify | Four policy checks you can repeat",
        "Use the exact test prompts below. Each saved response cited the policy document. Some relevant policy IDs were omitted. Humans still review decisions.",DIFY,
        "Exact provided prompts and outcomes are recorded on this slide and in LIVE_DEMO_PROMPTS.md. The four answers were appropriate to these fictional scenarios, but some specific IDs were omitted. Test 2 was initially expected to be compliant, yet registration had not been supplied; test 4 added it explicitly. Test 3 had missing receipt and department approval. Test 1 lacked required finance-manager approval. A real payment was never approved, blocked or processed. These four cases do not establish general compliance accuracy. The SYSTEM prompt as instructed and original evidence README are in the Dify folder.")
    outcomes=[
        ("NON-COMPLIANT","POL-001 · obtain finance manager approval.","02-noncompliant.webp"),
        ("INSUFFICIENT INFORMATION","Registration unconfirmed; POL-003 omitted.","03-registration-missing.webp"),
        ("INSUFFICIENT INFORMATION","POL-002 · request receipt and approval.","04-expense-missing.webp"),
        ("COMPLIANT IN THIS SCENARIO","Under RM10,000; registered, verified and no duplicate.","05-compliant.webp"),
    ]
    for i,(prompt,(status,detail,file)) in enumerate(zip(PROMPTS,outcomes),1):
        y=2.81+(i-1)*.98
        divider(s,y-.04)
        text(s,f"TEST {i} · {status}",.84,y,7.63,.22,11,True,True)
        text(s,prompt,.84,y+.25,7.63,.45,11)
        text(s,detail,.84,y+.69,7.63,.21,10,True)
        with Image.open(di/file) as im:
            height=im.height
        image(s,di/file,8.65,y+.03,3.78,.61,(23,75,735,min(height,220)))
        image(s,di/file,8.65,y+.67,3.78,.23,(32,height-76,342,height-17))

    s=body_setup(deck,181,"FinGuard system architecture",
        "The browser sends JSON requests to FastAPI over loopback. The backend validates data and writes business records to SQLite. Local Ollama handles cited text generation.",
        "Implemented architecture: HTML/CSS/JS frontend at 127.0.0.1:3104, FastAPI JSON API at 8104, SQLite business tables and document bytes, Ollama at 11434. pypdf parses digital documents; numpy estimates trends and scikit-learn scores anomalies. These run in the backend process. No SSO, external payments or five-tool integrations exist. Production identity and integration are future work.")
    text(s,"Browser · 3104 → FastAPI · 8104",.84,3.42,5.8,.42,22,True,True)
    text(s,"Native web technologies keep the client lightweight. FastAPI applies consistently typed validation and business checks across modules.",.84,4.01,5.46,1.15,16)
    for y,label,detail in [(3.15,"FastAPI → SQLite","Commit decisions, ledger and audit together in one local transaction."),
                           (4.12,"FastAPI → Local Ollama · 11434","Pass relevant excerpts for advisory analysis. The model cannot write records."),
                           (5.12,"FastAPI → In-process services","Extract digital PDFs, extrapolate revenue trends and score unusual transactions.")]:
        text(s,label,6.6,y,5.8,.35,15,True,True)
        text(s,detail,6.6,y+.38,5.8,.53,13)
    text(s,"Backend also runs digital PDF extraction, NumPy trend forecasts and scikit-learn anomaly scoring. Five independent tools run separately.",.84,6.11,11.55,.53,14,True)

    s=body_setup(deck,184,"From flagged item to human decision",
        "FinGuard applies its stored rules to documents and transactions. Scores and language-model responses provide review evidence. Only a human decision can start a posting.",
        "The independent commercial tools use separate workspaces and fixtures. In FinGuard invoice duplicates and mismatches block approval. Higher amounts require a different second reviewer. Contract clause review and anomaly investigation create or update internal review state and audit. Consult DAY_04_ARCHITECTURE.md for invoice sequence, compliance decision flow and the actual schema.")
    flow(s,[("Collect evidence","Parse PDF, match stored PO, read contract passage or score a transaction."),("Apply controls","Rules determine valid fields, approval thresholds and review queues."),("Human decision","Resolve exceptions, reject or approve. High-value invoices need a second reviewer."),("Record result","Write the review to audit. Post approved invoices once with a unique source key.")],3.39)
    text(s,"A flag requests investigation. The assistant cannot post transactions or make a final compliance decision.",.84,6.1,11.55,.53,14,True)

    s=deck.slides[48]
    for sh in s.shapes:
        if sh.has_text_frame and "Replace pending experiment frames" in sh.text:
            sh.text_frame.paragraphs[0].runs[0].text="Monitor model and control quality"
        if sh.has_text_frame and "Add missing tool experiment evidence" in sh.text:
            sh.text_frame.paragraphs[0].runs[0].text="Verify an approved OCR runtime and evaluate models and controls on authorised representative cases."
    notes=s.notes_slide.notes_text_frame
    notes.text=notes.text.replace("Add missing tool experiment evidence in Batch 2.",
                                  "Evaluate models and controls on authorised representative cases.")
    update_notes(s,"All five independent tool experiments now have evidence. Deployment controls and representative testing remain future work.")
    if report:
        update_notes(deck.slides[47],report)


if __name__ == "__main__":
    src,evidence,target=map(Path,sys.argv[1:4])
    deck=Presentation(src)
    apply(deck,evidence,sys.argv[4] if len(sys.argv)>4 else None)
    deck.save(target)
