"""Focused Day 03 Batch 02 layout and evidence overlays."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
E=json.loads((ROOT/"data/batch02_evidence.json").read_text(encoding="utf8"))
M=E["metrics"]

def short(text,limit=115):
    text=" ".join(text.split()).replace("**","")
    return text if len(text)<=limit else text[:limit].rsplit(" ",1)[0]+"..."

def update(slides):
    def put(n,title,caption,style,body):
        slides[n-101]=[title,caption,style,body]
    put(104,"A busy lead is not always a good lead","The sales team has more inbound leads than it can follow up today.","rows",
        "Normal case=An engaged account with qualifying fit warrants a conversation.~Exception=High visits with weak fit can reflect comparison shopping or research.~Decision=Review account evidence before using a probability to prioritise outreach.")
    put(105,"A campaign can get clicks and miss its goal","Paid search can bring traffic while a partner email converts a more qualified audience.","rows",
        "Field operations=710 clicks produced 29 conversions from $5,100 spend.~Partner launch=721 clicks produced 58 conversions from $2,250 spend.~Decision=Compare cost per conversion only when the target action and attribution rules are comparable.")
    put(106,"Resolve routine questions and escalate exceptions","Service teams need customer context and the applicable policy before acting.","columns",
        "Routine question=An unopened-hardware return can be checked against CS-01.~Critical exception=The export still fails after a workaround. Confirm impact and escalate to a specialist.")
    put(107,"Four AI workflows and the decisions they support","The same synthetic commercial workspace exposes four working inference paths.","four",
        "Lead scoring=Inspect conversion estimates and feature contributions.~Sentiment=Route negative or uncertain feedback for human review.~Drafting=Generate editable campaign material from approved facts.~Support=Retrieve policy passages before suggesting a cited response.")
    put(108,"From customer signal to human decision","Different methods transform different kinds of input.","columns",
        "Classify=Lead signals and feedback text yield a probability. Inspect drivers and model evaluation.~Generate=Qwen drafts language from a campaign brief. Marketers verify claims.~Retrieve and generate=Embedding similarity retrieves policies, then Qwen drafts a cited answer.")
    put(109,"How lead signals change log-odds","Standardise engagement, visits, fit and idle days against historical training statistics.","rows",
        "Scale=Subtract each training mean and divide by its training standard deviation.~Weigh=Multiply each standardised value by its fitted logistic coefficient.~Interpret=Add contributions to the intercept and apply a sigmoid. Positive contributions increase the score.")
    put(110,"Three actual lead scores","Each case ran through the same frozen model. These are synthetic conversion estimates.","leadcases","High, medium and low executed examples")
    put(111,"Lead model evaluation on 120 held-out records","The classifier reached 80.0% accuracy versus 52.5% for a majority baseline.","matrix","Rows are actual outcomes. Columns are predicted outcomes.")
    put(112,"How the sentiment model was pretrained","UCI Sentiment Labelled Sentences contains reviews labelled positive or negative.","rows",
        "Preprocessing=Trim and case-fold. Group exact text matches and exclude conflicting labels.~Evaluation=Stratified 80/20 split, random seed 360. Fit TF-IDF and logistic regression on training only.~Holdout=596 rows, 83.6% accuracy, F1 0.833 and ROC-AUC 0.901.")
    put(113,"Three real sentiment outputs","The score estimates positive probability. The review band is an application decision, not a trained neutral label.","sentcases","Positive, negative and uncertain cases from real model calls")
    put(114,"Why the classifier routes uncertain feedback","The review band is designed for triage, and benchmark results do not validate service decisions.","columns",
        "Review band=Between 40% and 60% positive probability is uncertain. No known terms also triggers review.~Dataset limit=The trained model has only positive and negative classes. Mixed feedback, sarcasm and new product language need review.")
    put(115,"Actual Qwen draft from an approved brief","The email, landing page and social update all used approved webinar facts.","rows",
        "Prompt excerpt=Write a concise, editable Email draft for warehouse operations managers. Use only the approved facts below.~Facts=Free 20-minute webinar on inventory reporting, alert setup and cycle-count review.~Observed email excerpt="+short(E["studio"][0]["output"]["text"],175))
    put(116,"Three actual formats and editorial corrections","Published copy would require human approval. Complete prompts, unedited responses and suggested revisions accompany the deck.","rows",
        "Email="+short(E["studio"][0]["output"]["text"],104)+" Review: remove unsupported dates and contact details."
        +"~Landing page="+short(E["studio"][1]["output"]["text"].replace("#",""),100)+" Review: retain only approved claims."
        +"~Social update="+short(E["studio"][2]["output"]["text"],105)+" Review: shorten the copy and verify the call to action.")
    put(117,"How the chatbot finds policy evidence","A question is embedded with all-minilm, ranked by cosine similarity and answered by local Qwen.","rows",
        "Retrieve=Select up to two passages with cosine similarity at least 0.35.~Generate=Supply the selected excerpts and question to Qwen.~Validate=If no source passes or the cited IDs are invalid, present an escalation or retrieved excerpts only.")
    s=E["rag"][0]["output"]["sources"]
    put(118,"Two actual supported chatbot questions","A reader can inspect both the answer and the retrieved policy excerpts.","rows",
        f"Unopened return=CS-01 Returns scored {s[0][3]:.2f}. Its excerpt allows returns within 30 calendar days with original order number.~Password reset=CS-02 scored {E['rag'][1]['output']['sources'][0][3]:.2f}. The reset link expires after 30 minutes.~Interpretation=Check eligibility and the policy passage. The app cannot authorise a return or reset an account.")
    put(119,"Unsupported question routed to a person","The assistant withheld a generated answer when the policy library did not cover the question.","columns",
        "Executed input=What is the orbital period of Neptune in Earth years?~Observed outcome=No sufficiently related policy was retrieved. Ask a support specialist.")
    put(129,"Implemented system architecture","FastAPI handles browser requests, local files and four working inference flows.","architecture","FastAPI validates HTTP form values and renders results. It reads classifier weights for lead scoring and sentiment. Ollama handles text generation and embedding-based retrieval. There is no transactional database.")
    put(130,"Actual HTTP requests and responses","FastAPI returns HTML for module actions and JSON for the health endpoint.","rows",
        "Readiness=GET /health returned 200 with status ok and service customer360.~Working inference=POST /?module=scoring with engagement 52, visits 12, fit 60 and idle days 26 returned 200 HTML with 50.9%.~Validation and simulation=Invalid engagement 900 returned 422. POST to the simulated pipeline returned 405.")
    put(131,"Proposed commercial data relationships","The running prototype uses local files. This ERD shows a possible future transactional database.","erd","All PKs and FKs shown are proposed. Account has many leads, opportunities, feedback items and tickets. Campaign has many events. A policy article can appear in many retrieval traces.")
    put(150,"Four decisions Customer360 AI supports","The working AI responds to inputs. The commercial team decides what action to take.","four",
        "Prioritise outreach=Compare a lead estimate with real qualification evidence.~Review campaign copy=Correct the editable draft using approved facts.~Triage feedback=Read flagged feedback and assign human follow-up.~Check service policy=Verify the cited excerpt and escalate exceptions.")

ANNOTATIONS={
 "dashboard":"Eight nonclosed opportunities sum to $420,000. Unresolved tickets require follow-up.",
 "leads":"Example: filter Partner referral to find leads from one acquisition channel.",
 "scoring":"Captured case: 99.1%. Business fit and recent activity provide the largest positive effects.",
 "pipeline":"Preview escalation for a stalled deal. No opportunity status is written.",
 "crm":"Filter At risk to find accounts that need a renewal conversation.",
 "forecast":"The observed series ends at $158,000. The next period is an illustrative trend, without holdout validation.",
 "campaigns":"Trial nurture is planned. Cost per conversion is undefined when there are zero conversions.",
 "studio":"Open the actual prompt and edit the response. Three complete outputs are recorded in the evidence file.",
 "segments":"Growth, Enterprise and Small business are predefined account groups. The chart counts accounts without clustering.",
 "campaign-analytics":"Partner launch: $2,250 divided by 58 conversions is about $39 per conversion.",
 "feedback":"Juniper Mill reports helpful service but an unresolved export issue. Read the full comment.",
 "sentiment":"The export complaint scored 30.3% positive. The review band is not a trained third class.",
 "tickets":"T-707 is critical and escalated, with 64 hours open in the synthetic snapshot.",
 "chatbot":"CS-01 supports the 30-day answer. Open the excerpt to check eligibility.",
 "experience":"Three of eight tickets are resolved. The 38% display is rounded, from 37.5%.",
}
GIFS={109:"lead",112:"sentiment",115:"generation",117:"retrieval",130:"http",118:"service"}
