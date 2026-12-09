# Day 03 speaker notes

## 101 Commercial teams in transition

Sales, marketing and customer service share customer signals across different stages of the relationship.

Embedded original film. Business scenes are illustrative. The product film uses actual interactive browser capture.

## 102 Day 3 roadmap

Follow operational challenges, four local AI examples, software design and the 15 prototype modules.

Challenge - Understand disconnected signals.
AI methods - Test four implemented workflows.
Platform - Walk through a proposed operating model.

## 103 The customer lifecycle

Lead engagement becomes opportunity evidence, marketing response and support history.

Acquire - Capture a lead and identify the next conversation.
Convert - Qualify and track a deal stage.
Retain - Resolve issues and carry the context forward.

## 104 A busy lead is not always a good lead

The sales team has more inbound leads than it can follow up today.

Normal case - An engaged account with qualifying fit warrants a conversation.
Exception - High visits with weak fit can reflect comparison shopping or research.
Decision - Review account evidence before using a probability to prioritise outreach.

## 105 A campaign can get clicks and miss its goal

Paid search can bring traffic while a partner email converts a more qualified audience.

Field operations - 710 clicks produced 29 conversions from $5,100 spend.
Partner launch - 721 clicks produced 58 conversions from $2,250 spend.
Decision - Compare cost per conversion only when the target action and attribution rules are comparable.

## 106 Resolve routine questions and escalate exceptions

Service teams need customer context and the applicable policy before acting.

Routine question - An unopened-hardware return can be checked against CS-01.
Critical exception - The export still fails after a workaround. Confirm impact and escalate to a specialist.

## 107 Four AI workflows and the decisions they support

The same synthetic commercial workspace exposes four working inference paths.

Lead scoring - Inspect conversion estimates and feature contributions.
Sentiment - Route negative or uncertain feedback for human review.
Drafting - Generate editable campaign material from approved facts.
Support - Retrieve policy passages before suggesting a cited response.

## 108 From customer signal to human decision

Different methods transform different kinds of input.

Classify - Lead signals and feedback text yield a probability. Inspect drivers and model evaluation.
Generate - Qwen drafts language from a campaign brief. Marketers verify claims.
Retrieve and generate - Embedding similarity retrieves policies, then Qwen drafts a cited answer.

## 109 How lead signals change log-odds

Standardise engagement, visits, fit and idle days against historical training statistics.

Scale - Subtract each training mean and divide by its training standard deviation.
Weigh - Multiply each standardised value by its fitted logistic coefficient.
Interpret - Add contributions to the intercept and apply a sigmoid. Positive contributions increase the score.

## 110 Three actual lead scores

Each case ran through the same frozen model. These are synthetic conversion estimates.

[{'input': {'engagement': 82, 'visits': 12, 'fit': 91, 'days_idle': 3}, 'output': {'probability': 0.9907842847730153, 'effects': [['Business fit score', 1.7946056593383957], ['Days since last activity', 1.5019126609247555], ['Engagement score', 1.2887157867914587], ['Site visits', -0.046395968006788905]]}}, {'input': {'engagement': 52, 'visits': 12, 'fit': 60, 'days_idle': 26}, 'output': {'probability': 0.5092025455139326, 'effects': [['Engagement score', -0.15747399888474178], ['Days since last activity', 0.1082292772581663], ['Site visits', -0.046395968006788905], ['Business fit score', -0.006293464680711991]]}}, {'input': {'engagement': 20, 'visits': 1, 'fit': 35, 'days_idle': 50}, 'output': {'probability': 0.0040457931717122935, 'effects': [['Engagement score', -1.7000764369393555], ['Business fit score', -1.4586314679219279], ['Days since last activity', -1.3460490361330573], ['Site visits', -1.1400152138810986]]}}]

## 111 Lead model evaluation on 120 held-out records

The classifier reached 80.0% accuracy versus 52.5% for a majority baseline.

Rows are actual outcomes. Columns are predicted outcomes. {'accuracy': 0.8, 'f1': 0.8095238095238095, 'roc_auc': 0.8741297688666111, 'matrix': [[45, 12], [12, 51]], 'test_size': 120, 'baseline_accuracy': 0.525, 'train_size': 360, 'precision': 0.8095238095238095, 'recall': 0.8095238095238095}

## 112 How the sentiment model was pretrained

UCI Sentiment Labelled Sentences contains reviews labelled positive or negative.

Preprocessing - Trim and case-fold. Group exact text matches and exclude conflicting labels.
Evaluation - Stratified 80/20 split, random seed 360. Fit TF-IDF and logistic regression on training only.
Holdout - 596 rows, 83.6% accuracy, F1 0.833 and ROC-AUC 0.901.
Source: UCI Sentiment Labelled Sentences (CC BY 4.0), https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences.

## 113 Three real sentiment outputs

The score estimates positive probability. The review band is an application decision, not a trained neutral label.

[{'input': {'feedback': 'Excellent support. I love the dashboard and the team was very helpful.'}, 'output': {'label': 'Positive', 'probability': 0.884343120156967, 'terms': [['love', 0.666755375305546], ['excellent', 0.642544013310106], ['love the', 0.29071016949859974], ['and', 0.273243414478656], ['and the', 0.18955627683916476]]}}, {'input': {'feedback': 'The update broke our exports. Support was slow and frustrating.'}, 'output': {'label': 'Negative', 'probability': 0.30303187218940525, 'terms': [['slow', -0.47710354870123634], ['and', 0.28750370886150867], ['broke', -0.17046269073952602], ['was', -0.1527963135306392], ['support', -0.14416015744326213]]}}, {'input': {'feedback': 'The team replied on Tuesday. They sent the updated report.'}, 'output': {'label': 'Review needed', 'probability': 0.4443022309982034, 'terms': [['on', -0.11022544202658592], ['the', -0.10516598446614406], ['they', 0.08590558993909665]]}}]

## 114 Why the classifier routes uncertain feedback

The review band is designed for triage, and benchmark results do not validate service decisions.

Review band - Between 40% and 60% positive probability is uncertain. No known terms also triggers review.
Dataset limit - The trained model has only positive and negative classes. Mixed feedback, sarcasm and new product language need review.
Source: UCI Sentiment Labelled Sentences (CC BY 4.0), https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences.

## 115 Actual Qwen draft from an approved brief

The email, landing page and social update all used approved webinar facts.

Prompt excerpt - Write a concise, editable Email draft for warehouse operations managers. Use only the approved facts below.
Facts - Free 20-minute webinar on inventory reporting, alert setup and cycle-count review.
Observed email excerpt - Subject: Invitation to Free Webinar: Enhance Inventory Reporting with Alert Setup and Cycle-Count Review Dear Warehouse Operations Managers, I hope this email finds you well....
Complete original prompts and outputs are in data/batch02_evidence.json. Editorial examples are suggestions for human review.

## 116 Three actual formats and editorial corrections

Published copy would require human approval. Complete prompts, unedited responses and suggested revisions accompany the deck.

Email - Subject: Invitation to Free Webinar: Enhance Inventory Reporting with Alert Setup and Cycle-Count... Review: remove unsupported dates and contact details.
Landing page - Webinar Invitation for Warehouse Operations Managers Elevate Your Warehouse Operations with Expert... Review: retain only approved claims.
Social update - Hey Team, Looking to optimize our inventory management? Join us for a free 20-minute webinar on... Review: shorten the copy and verify the call to action.
Suggested editorial revisions: {'status': 'Suggested editorial revisions for a human reviewer. Publication was not approved or performed.', 'Email': 'Subject: Free inventory reporting webinar. Join a free 20-minute session on inventory alerts and cycle-count review. Register to attend.', 'Landing page': 'Inventory reporting webinar. Learn about alert setup and cycle-count review in this free 20-minute session. Register to attend.', 'Social update': 'Free 20-minute webinar for warehouse operations managers: inventory alerts and cycle-count review. Register to attend.', 'changes': 'Preserve the approved audience, cost, duration and topics. Omit unapproved dates, URLs, contacts, affiliations and outcome claims.'}
Complete original prompts and outputs are in data/batch02_evidence.json. Editorial examples are suggestions for human review.

## 117 How the chatbot finds policy evidence

A question is embedded with all-minilm, ranked by cosine similarity and answered by local Qwen.

Retrieve - Select up to two passages with cosine similarity at least 0.35.
Generate - Supply the selected excerpts and question to Qwen.
Validate - If no source passes or the cited IDs are invalid, present an escalation or retrieved excerpts only.

## 118 Two actual supported chatbot questions

A reader can inspect both the answer and the retrieved policy excerpts.

Unopened return - CS-01 Returns scored 0.87. Its excerpt allows returns within 30 calendar days with original order number.
Password reset - CS-02 scored 0.74. The reset link expires after 30 minutes.
Interpretation - Check eligibility and the policy passage. The app cannot authorise a return or reset an account.

## 119 Unsupported question routed to a person

The assistant withheld a generated answer when the policy library did not cover the question.

Executed input - What is the orbital period of Neptune in Earth years?
Observed outcome - No sufficiently related policy was retrieved. Ask a support specialist.

## 120 Evidence and business value

The four actual AI workflows were exercised in a local synthetic demonstration.

Sales - Review advisory lead priorities earlier.
Marketing - Start with a draft and verify approved claims.
Feedback - Find comments that warrant review.
Support - Trace a response to policy evidence.

## 121 Salesforce Einstein business application

Reserved for owner-led commercial-tool exploration in Batch 02.

Evidence and access findings will be supplied by the owner in Batch 02.

## 122 Salesforce Einstein hands-on demonstration

Reserved for owner-provided screenshots, inputs, outputs and findings.

Evidence and access findings will be supplied by the owner in Batch 02.

## 123 Jasper business application

Reserved for owner-led commercial-tool exploration in Batch 02.

Evidence and access findings will be supplied by the owner in Batch 02.

## 124 Jasper hands-on demonstration

Reserved for owner-provided screenshots, inputs, outputs and findings.

Evidence and access findings will be supplied by the owner in Batch 02.

## 125 Zendesk AI business application

Reserved for owner-led commercial-tool exploration in Batch 02.

Evidence and access findings will be supplied by the owner in Batch 02.

## 126 Zendesk AI hands-on demonstration

Reserved for owner-provided screenshots, inputs, outputs and findings.

Evidence and access findings will be supplied by the owner in Batch 02.

## 127 What the prototype uses for data

Synthetic records are invented demonstration data, with no real customer information.

What is fictional - Account names, lead activity, campaign results, customer feedback and support tickets.
What works - Four AI workflows respond to inputs. Filters and charts use the demonstration records.
What is simulated - Workflow previews show a proposed action. They do not save changes or contact customers.

## 128 From prototype to production

Future work would turn the demonstration into a persistent, controlled commercial application.

1. Store and protect records - Add a database for accounts, opportunities and tickets, and preserve changes with an audit trail.
2. Control access and approvals - Add sign-in, role permissions and human approval before outreach or service actions.
3. Integrate and validate - Connect approved CRM and support systems. Test models on representative authorised data and monitor errors.

## 129 Implemented system architecture

FastAPI handles browser requests, local files and four working inference flows.

FastAPI validates HTTP form values and renders results. It reads classifier weights for lead scoring and sentiment. Ollama handles text generation and embedding-based retrieval. There is no transactional database.

## 130 Actual HTTP requests and responses

FastAPI returns HTML for module actions and JSON for the health endpoint.

Readiness - GET /health returned 200 with status ok and service customer360.
Working inference - POST /?module=scoring with engagement 52, visits 12, fit 60 and idle days 26 returned 200 HTML with 50.9%.
Validation and simulation - Invalid engagement 900 returned 422. POST to the simulated pipeline returned 405.

## 131 Proposed commercial data relationships

The running prototype uses local files. This ERD shows a possible future transactional database.

All PKs and FKs shown are proposed. Account has many leads, opportunities, feedback items and tickets. Campaign has many events. A policy article can appear in many retrieval traces.

## 132 Human review and escalation

Business users remain responsible for outreach, publication and service decisions.

Sales and marketing - Review input quality, score explanations and generated claims.
Customer service - Check sources, confirm the exception and escalate ambiguous feedback or policy.

## 133 What was verified

Model evaluation and interface behaviour were measured separately.

Offline models - Stratified holdouts with metrics and confusion matrices.
Local AI - Actual generation, semantic scores and an observed cited policy response.
Website - Chromium visited all 15 modules, tested AI form results and checked a mobile viewport.

## 134 Customer360 AI product demonstration

A distinct product film follows a commercial operations problem through actual prototype interactions.

Embedded original film. Business scenes are illustrative. The product film uses actual interactive browser capture.

## 135 Executive Business Dashboard

Disconnected reporting

Eight nonclosed opportunities sum to $420,000. Unresolved tickets require follow-up. Unify commercial indicators Open pipeline, active campaigns and service backlog Fixture aggregation Direct attention to the work that needs investigation Interactive prototype with synthetic records.

## 136 Lead Management

Fragmented engagement records

Example: filter Partner referral to find leads from one acquisition channel. Show each lead and qualifying signals together Search by account, source or stage Fixture rows and client-side search Prioritise a follow-up conversation Interactive prototype with synthetic records.

## 137 AI Lead Scoring

Inconsistent qualification

Captured case: 99.1%. Business fit and recent activity provide the largest positive effects. Estimate a probability and identify its drivers Change four features or load a synthetic lead Scikit-learn logistic regression Inspect prioritisation evidence Working local AI.

## 138 Sales Pipeline

Unclear deal-stage exposure

Preview escalation for a stalled deal. No opportunity status is written. Compare opportunity value by stage Filter and preview a human review or escalation Fixture aggregation and simulation Prepare a pipeline review Interactive prototype with synthetic records.

## 139 Customer Relationship Management

Missing account context

Filter At risk to find accounts that need a renewal conversation. Show account value, health and next action Search accounts and inspect renewal risks Shared fictional account identities Plan the next account conversation Interactive prototype with synthetic records.

## 140 Sales Forecasting

Planning needs historical context

The observed series ends at $158,000. The next period is an illustrative trend, without holdout validation. Estimate a next-month revenue trend Compare stored monthly figures and prediction Illustrative linear trend Ground planning discussions in observations Interactive prototype with synthetic records.

## 141 Marketing Campaign Management

Campaign work crosses channels

Trial nurture is planned. Cost per conversion is undefined when there are zero conversions. Track campaign status and rehearsal actions Search campaigns and preview the next step Synthetic metrics and client-side simulation Prepare operational reviews Interactive prototype with synthetic records.

## 142 AI Content Generation Studio

Drafting from an approved brief takes time

Open the actual prompt and edit the response. Three complete outputs are recorded in the evidence file. Generate an editable first draft Enter channel, audience and facts, then inspect the response Local Ollama Qwen 2.5 3B Start a draft and verify the claims Working local AI.

## 143 Customer Segmentation

One message misses different needs

Growth, Enterprise and Small business are predefined account groups. The chart counts accounts without clustering. Organise accounts by documented segment Filter Growth, Enterprise or Small business Assigned fixture groups and counts Compare audiences before deciding on outreach Interactive prototype with synthetic records.

## 144 Campaign Performance Analytics

Reach and outcomes are conflated

Partner launch: $2,250 divided by 58 conversions is about $39 per conversion. Show conversion efficiency with funnel context Compare impressions, clicks, conversions and cost Deterministic calculation Review campaign performance Interactive prototype with synthetic records.

## 145 Customer Feedback Management

Comments arrive in multiple channels

Juniper Mill reports helpful service but an unresolved export issue. Read the full comment. Create a searchable feedback view Read comments and human reviewer labels Synthetic comments and filter Identify patterns for investigation Interactive prototype with synthetic records.

## 146 AI Sentiment Analysis

Feedback volume makes triage slow

The export complaint scored 30.3% positive. The review band is not a trained third class. Estimate a sentiment label and explain the score Submit English text and inspect influential terms Pretrained TF-IDF logistic classifier Prioritise comments for closer review Working local AI.

## 147 Support Ticket Management

Unresolved exceptions become hard to see

T-707 is critical and escalated, with 64 hours open in the synthetic snapshot. Combine status, priority and time open Filter the queue and preview escalation Simulated service workflow Explore an exception before real routing Interactive prototype with synthetic records.

## 148 Intelligent Customer Service Chatbot

Agents need approved policy context

CS-01 supports the 30-day answer. Open the excerpt to check eligibility. Retrieve and cite relevant support passages Ask a question and check the cited response Local embeddings and retrieval-augmented generation Confirm an answer against source policy Working local AI.

## 149 Customer Experience Analytics

Service teams need a single review view

Three of eight tickets are resolved. The 38% display is rounded, from 37.5%. Connect feedback themes with ticket outcomes Track resolution share and high-priority work Fixture aggregation Spot where follow-up may help Interactive prototype with synthetic records.

## 150 Four decisions Customer360 AI supports

The working AI responds to inputs. The commercial team decides what action to take.

Prioritise outreach - Compare a lead estimate with real qualification evidence.
Review campaign copy - Correct the editable draft using approved facts.
Triage feedback - Read flagged feedback and assign human follow-up.
Check service policy - Verify the cited excerpt and escalate exceptions.
