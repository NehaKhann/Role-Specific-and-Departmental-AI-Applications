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

## 104 Where sales loses context

Sellers need reliable activity and fit information before deciding which accounts to contact.

Normal case - An active lead has strong business fit and recent engagement.
Exception - High site activity without a documented fit needs review.
Decision - Use a score as a prioritisation input and inspect the recorded evidence.

## 105 Marketing trade-offs

Reach and conversion answer different questions. Context determines whether spend is effective.

Reach - Impressions tell you how often the campaign appeared.
Response - Clicks and conversions describe actions taken.
Cost - Spend divided by conversions helps compare campaigns with comparable goals.

## 106 Service exceptions need context

A queue shows the issue, account and priority. Policy documents guide the response.

Ordinary question - Retrieve an approved policy and offer the next step.
Exception - A duplicate invoice goes to billing for verification and human action.

## 107 Four working AI workflows

Customer360 implements generation, sentiment classification, lead classification and a grounded support assistant.

Content - Local Qwen drafts editable marketing content.
Sentiment - An offline text classifier flags feedback for review.
Lead scoring - Scikit-learn estimates conversion from synthetic signals.
Service assistant - Semantic retrieval retrieves and cites policy excerpts.

## 108 How the methods differ

Generation, statistical classification and semantic retrieval solve different commercial tasks.

Generation - Produce editable language from a bounded brief.
Classification - Estimate a label or probability from trained model weights.
Retrieval - Find semantically related policies, then pass them to the local generator.

## 109 Lead scoring inputs

The model uses engagement, visits, business fit and days idle. Training uses a reproducible fictional conversion process.

Standardisation - Subtract the training mean and divide by the training scale.
Model - Logistic regression combines the four weighted features.
Decision - Use human qualification and outreach judgement.

## 110 A lead scoring example

A live case scored engagement 82, 12 visits, fit 91 and 3 idle days.

Output - The fitted model estimated 99.1% on the synthetic population.
Largest drivers - Fit +1.79, recency +1.50 and engagement +1.29 model log-odds units.
Interpretation - An extreme estimate on simulated data requires human review before action.

## 111 Lead classifier evaluation

The holdout contains 120 synthetic examples and was not used to fit the model.

Accuracy - 80.0% for the classifier versus 52.5% for a majority baseline.
Ranking - ROC area 0.874 and F1 0.810.
Confusion matrix - 45 true negatives, 12 false positives, 12 false negatives and 51 true positives.

## 112 From review text to sentiment

A compact pretrained TF-IDF logistic classifier runs locally from JSON weights.

Pretraining - Public UCI positive and negative review sentences, deduplicated before split.
Inference - Word and two-word terms produce signed contributions to log-odds.
Review band - Scores from 40% to 60% or no known vocabulary require inspection.

## 113 A feedback classification example

The export issue received a negative label from the locally stored model.

Actual input - The update broke our exports. Support was slow and frustrating.
Actual output - 30.3% estimated positive probability. The term slow contributed -0.48.
Interpretation - Review the issue and its context. The score does not establish urgency or cause.

## 114 Sentiment evaluation and transfer limit

Review-benchmark performance is measured separately from customer feedback in the prototype.

Holdout - 596 benchmark examples, 83.6% accuracy and F1 0.833.
Ranking - ROC area 0.901 on the binary benchmark.
Limits - No trained neutral class. Sarcasm, industry language and new products can shift performance.

## 115 Generative AI for approved campaign briefs

A local model produces draft copy that marketers can review and edit.

Actual brief - Invite warehouse operations managers to a free, 20-minute webinar on inventory reporting.
Actual output - Qwen drafted an invitation mentioning inventory alerts and cycle-count review.
Review finding - The draft included an unapproved contact placeholder. Remove it and verify registration details.

## 116 Safe ownership of generated copy

The app keeps the prompt and editable response visible so a marketer can inspect them.

Use approved facts - Supply audience, channel and factual brief.
Check the draft - Review claims, placeholders and compliance before copying into a campaign.

## 117 Semantic retrieval in customer support

Meaning-based retrieval selects related policy excerpts from the synthetic support knowledge base.

Embed - Local all-minilm represents the question and policies as vectors.
Retrieve - Cosine scores identify up to two relevant passages above the threshold.
Generate - Local Qwen answers from retrieved context. Unknown citation IDs are rejected.

## 118 A grounded support answer

The real local answer cited the policy for unopened hardware.

Question - How many days after delivery can I return unopened hardware?
Retrieved - CS-01 Returns scored 0.87. CS-05 Shipping scored 0.36.
Answer - The model cited CS-01 and gave 30 calendar days. A specialist authorizes returns.

## 119 When the answer needs a person

The prototype validates the cited IDs. Correct citations still require source verification.

Weak evidence - Withhold a generated answer if no passage passes relevance or citation checks.
Policy exception - Escalate duplicate invoices or critical issues. Chat does not send refunds or change records.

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

The browser talks to FastAPI. Models and demo records are handled locally.

Browser sends validated requests to FastAPI. FastAPI reads fictional fixtures and portable classifier weights. It also calls Ollama over loopback HTTP for draft generation and semantic policy retrieval.

## 130 Implemented requests and data paths

The four working AI actions run through the same validated browser request boundary.

Read - GET module pages renders fixture rows and metrics.
Model action - POST form returns a result and the underlying evidence on the same page.
External boundary - Ollama runs locally. No CRM, email, billing or support-platform action is performed.

## 131 Proposed database design

The prototype uses local files. These relationships define a possible transactional version.

Sales - Account 1 to many Lead and Opportunity. Opportunity has a stage and close date.
Marketing - Campaign 1 to many CampaignEvent. Event records impressions, clicks or conversions.
Service - Account 1 to many Ticket and Feedback. PolicyArticle supplies support evidence.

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

Unify commercial indicators Open pipeline, active campaigns and service backlog Fixture aggregation Direct attention to the work that needs investigation Interactive prototype with synthetic records.

## 136 Lead Management

Fragmented engagement records

Show each lead and qualifying signals together Search by account, source or stage Fixture rows and client-side search Prioritise a follow-up conversation Interactive prototype with synthetic records.

## 137 AI Lead Scoring

Inconsistent qualification

Estimate a probability and identify its drivers Change four features or load a synthetic lead Scikit-learn logistic regression Inspect prioritisation evidence Working local AI.

## 138 Sales Pipeline

Unclear deal-stage exposure

Compare opportunity value by stage Filter and preview a human review or escalation Fixture aggregation and simulation Prepare a pipeline review Interactive prototype with synthetic records.

## 139 Customer Relationship Management

Missing account context

Show account value, health and next action Search accounts and inspect renewal risks Shared fictional account identities Plan the next account conversation Interactive prototype with synthetic records.

## 140 Sales Forecasting

Planning needs historical context

Estimate a next-month revenue trend Compare stored monthly figures and prediction Illustrative linear trend Ground planning discussions in observations Interactive prototype with synthetic records.

## 141 Marketing Campaign Management

Campaign work crosses channels

Track campaign status and rehearsal actions Search campaigns and preview the next step Synthetic metrics and client-side simulation Prepare operational reviews Interactive prototype with synthetic records.

## 142 AI Content Generation Studio

Drafting from an approved brief takes time

Generate an editable first draft Enter channel, audience and facts, then inspect the response Local Ollama Qwen 2.5 3B Start a draft and verify the claims Working local AI.

## 143 Customer Segmentation

One message misses different needs

Organise accounts by documented segment Filter Growth, Enterprise or Small business Assigned fixture groups and counts Compare audiences before deciding on outreach Interactive prototype with synthetic records.

## 144 Campaign Performance Analytics

Reach and outcomes are conflated

Show conversion efficiency with funnel context Compare impressions, clicks, conversions and cost Deterministic calculation Review campaign performance Interactive prototype with synthetic records.

## 145 Customer Feedback Management

Comments arrive in multiple channels

Create a searchable feedback view Read comments and human reviewer labels Synthetic comments and filter Identify patterns for investigation Interactive prototype with synthetic records.

## 146 AI Sentiment Analysis

Feedback volume makes triage slow

Estimate a sentiment label and explain the score Submit English text and inspect influential terms Pretrained TF-IDF logistic classifier Prioritise comments for closer review Working local AI.

## 147 Support Ticket Management

Unresolved exceptions become hard to see

Combine status, priority and time open Filter the queue and preview escalation Simulated service workflow Explore an exception before real routing Interactive prototype with synthetic records.

## 148 Intelligent Customer Service Chatbot

Agents need approved policy context

Retrieve and cite relevant support passages Ask a question and check the cited response Local embeddings and retrieval-augmented generation Confirm an answer against source policy Working local AI.

## 149 Customer Experience Analytics

Service teams need a single review view

Connect feedback themes with ticket outcomes Track resolution share and high-priority work Fixture aggregation Spot where follow-up may help Interactive prototype with synthetic records.

## 150 Customer360 AI supports four decisions

Use the evidence and keep accountability with the responsible commercial team.

Lead scoring - Inspect synthetic conversion drivers.
Content - Review editable locally generated copy.
Sentiment - Read the source comment and decide what needs attention.
Support - Verify the cited policy and escalate exceptions.
