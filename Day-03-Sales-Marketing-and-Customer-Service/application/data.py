"""Deterministic fictional commercial activity for the prototype."""
from random import Random

COMPANIES = ("Alder Works","Baylight Studio","Copperline Supply","Delta Grove","Elm Harbor","Fable Transit",
             "Granite Ledger","Horizon Loom","Ivory Peak","Juniper Mill","Kestrel Trade","Lumen Yard")
CHANNELS=("Organic search","Partner referral","Webinar","Paid search")
STAGES=("Discovery","Qualified","Proposal","Negotiation","Won","Lost")
FEATURES=("engagement","visits","fit","days_idle")
FEATURE_LABELS=("Engagement score","Site visits","Business fit score","Days since last activity")
LEADS=[
    (f"L-{i+101}",name,CHANNELS[i%4],STAGES[i%6],38+(i*17)%61,2+(i*5)%17,50+(i*11)%49,1+(i*9)%29)
    for i,name in enumerate(COMPANIES)
]
PIPE=[
    (f"OP-{i+201}",name,STAGES[i%6],(21+i*7)*1000,("Nov","Dec","Jan")[i%3])
    for i,name in enumerate(COMPANIES)
]
CUSTOMERS=[
    (f"C-{i+301}",name,("Growth","Enterprise","Small business")[i%3],(18+i*5)*1000,
     ("Active","Renewal due","At risk","Active")[i%4],["Adoption check-in","Quarterly review","Renewal conversation"][i%3])
    for i,name in enumerate(COMPANIES)
]
CAMPAIGNS = (
    ("Holiday readiness","Webinar","Active",12800,640,39,3900),
    ("Partner launch","Email","Completed",9700,721,58,2250),
    ("Field operations","Paid search","Active",18300,710,29,5100),
    ("Service playbook","Organic search","Completed",6400,523,44,1600),
    ("Trial nurture","Email","Planned",0,0,0,0),
    ("Retention clinic","Webinar","Paused",2800,137,6,1100),
)
FEEDBACK=(
    ("F-501","Alder Works","Chat","The onboarding session was excellent and the team was helpful.","Positive"),
    ("F-502","Baylight Studio","Email","The update broke our exports. Support was slow and frustrating.","Negative"),
    ("F-503","Copperline Supply","Survey","The report arrived on Tuesday. We forwarded it to finance.","Review needed"),
    ("F-504","Delta Grove","Chat","Support solved my issue quickly. I love the new dashboard.","Positive"),
    ("F-505","Elm Harbor","Survey","The delivery was late and the replacement process was terrible.","Negative"),
    ("F-506","Fable Transit","Email","I received the new dashboard but haven't used it yet.","Review needed"),
    ("F-507","Juniper Mill","Survey","The agent was helpful, but I still cannot export the report.","Review needed"),
    ("F-508","Granite Ledger","Chat","The new team invite worked and the instructions were clear.","Positive"),
)
TICKETS=(
    ("T-701","Baylight Studio","Export fails after update","Open","High",27),
    ("T-702","Copperline Supply","Update billing contact","Pending customer","Normal",12),
    ("T-703","Alder Works","Invite analyst","Resolved","Normal",5),
    ("T-704","Elm Harbor","Duplicate renewal invoice","Escalated","High",51),
    ("T-705","Delta Grove","Download usage report","Resolved","Normal",9),
    ("T-706","Ivory Peak","Account access review","Open","High",19),
    ("T-707","Juniper Mill","Export still failing after workaround","Escalated","Critical",64),
    ("T-708","Granite Ledger","Confirm team invitation","Resolved","Normal",3),
)
SALES=(108,112,117,114,125,133,129,138,142,151,147,158)
POLICIES={
    "CS-01":("Returns","Unopened hardware can be returned within 30 calendar days of delivery. The customer needs the original order number. A support specialist authorizes returns."),
    "CS-02":("Password reset","Select Forgot password on the sign-in page. A reset link is sent to the registered email and expires after 30 minutes. Support never asks for your password."),
    "CS-03":("Support hours","Standard support is available Monday to Friday, 09:00 to 18:00 local time. Critical service interruptions are routed to the on-call support queue."),
    "CS-04":("Billing errors","For a duplicate invoice, collect the invoice numbers and escalate them to billing. Agents must not promise a refund before the billing team verifies the duplicate."),
    "CS-05":("Shipping","Standard dispatch takes two business days after order confirmation. Tracking appears in the order details once the parcel is handed to the carrier."),
    "CS-06":("Access management","An account administrator can invite colleagues from Settings, then Team. Choose the least privileged role the colleague needs."),
}

def training_leads():
    r=Random(360)
    for _ in range(480):
        values=(r.randrange(8,101),r.randrange(0,26),r.randrange(20,101),r.randrange(0,60))
        engagement,visits,fit,idle=values
        signal=.045*(engagement-52)+.075*(visits-9)+.055*(fit-62)-.047*(idle-22)
        # Noise prevents a deterministic separation. This is a fictional conversion process.
        converted=int(signal+r.gauss(0,1.55)>0)
        yield (*values,converted)
