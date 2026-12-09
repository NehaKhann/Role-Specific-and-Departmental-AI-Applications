# Day 03 speaker notes

## 101 How AI changes commercial work

Sales qualifies prospects, marketing attracts buyers, and customer service resolves issues. The film introduces where each team spends time finding and checking information.

Embedded original film. Business scenes are illustrative. The product film uses actual interactive browser capture.

## 102 What this Day 3 reference covers

The examples use fictional business records. Four features run real models on the submitted inputs.

Business decisions - Learn how teams choose which prospects to contact, judge campaign spending and handle customer requests.
Working examples - See the values entered, how the models process them and what the outputs can support.
Prototype and future work - Inspect the local website, then see what would be needed to use it with real customer records.

## 103 How a customer relationship develops

A lead is a potential buyer. An opportunity is a specific deal being considered. One account can have many of both.

Attract - Marketing tracks where prospects came from. For example, a webinar registration gives sales a reason to follow up.
Qualify and sell - Sales checks business fit and need, then tracks a possible deal through a proposal, negotiation and a final outcome.
Support and retain - Service records issues such as failed exports. A sales team can review unresolved problems before a renewal conversation.

## 104 Choose which sales leads deserve follow-up

A salesperson has limited time. Frequent website visits may signal interest, but they cannot establish whether the business needs the product.

Traditional approach - Compare activity logs with salesperson notes and decide which prospects to contact first.
AI-assisted approach - Customer360 combines engagement, visits, business fit and days since last activity to estimate conversion on fictional training data.
Example decision - A lead with many visits and weak fit needs a qualification conversation. The model score cannot confirm a sales opportunity.

## 105 Compare what campaigns achieve for their cost

An impression is one appearance of an ad. A click opens its link. A conversion is the intended action, such as submitting a registration.

Traditional approach - A marketer combines campaign reports and divides spend by conversions. Counting clicks alone can favour campaigns that attract less qualified traffic.
Example comparison - Field Operations spent USD 5,100 for 29 conversions, about USD 176 each. Partner Launch spent USD 2,250 for 58, about USD 39 each.
Decision and limit - Use that comparison only if both campaigns counted the same outcome and assigned credit using the same rules. These figures are fictional.

## 106 Decide when support should escalate

Agents need to distinguish a routine question from a blocked customer process that requires a specialist.

Traditional approach - Read the ticket, search policy documents and check with a specialist when an issue falls outside normal instructions.
AI-assisted response - For an unopened-hardware return, the assistant retrieves the relevant policy and suggests a cited answer. An agent checks eligibility.
Exception - The Juniper Mill export still fails after a workaround. Confirm the business impact and escalate. The prototype does not assign or resolve live tickets.

## 107 Four working uses of artificial intelligence

Customer360 AI lets users run these four workflows. Operational decisions and approvals remain with the responsible team.

Lead scoring - Enter four lead signals to estimate a conversion probability. Inspect the factors that raised or lowered it.
Sentiment analysis - Submit a comment. The classifier estimates whether it is positive and flags uncertain text for review.
Content drafting - Give a local language model approved facts and a format. Edit the returned draft before using it.
Policy assistance - Ask a support question. The assistant retrieves related policy passages and returns a cited answer or escalation.

## 108 How the four AI features differ

A model can classify an input, generate new text, or help find relevant evidence. These outputs answer different business questions.

Classification - Lead scoring classifies potential conversions from numeric signals. Sentiment classifies text from word patterns learned during training.
Generation - Qwen is a language model running on this computer. It generates new wording from a brief and can add details that were never approved.
Retrieval then generation - The assistant first finds relevant policy passages by meaning. Qwen uses them when composing a reply, which an agent checks against the source.

## 109 How lead scoring combines four inputs

Logistic regression is a classification algorithm. It combines weighted inputs and converts the total to a probability between 0 and 100 percent.

Training data - The model learned from 360 fictional prospects. A simulated conversion process used engagement, visits, business fit and time since contact.
Calculate the score - Standardise each input against its training average, then multiply it by its learned weight. Add the contributions to the model's starting value.
Interpret the drivers - Contributions are expressed on the model's internal scale, called log-odds. Positive values raise the score. They are not percentage-point changes.

## 110 Why three leads received different scores

The bars show estimated conversion likelihood in the fictional training population. The model has not been calibrated for real buyers.

[{'input': {'engagement': 82, 'visits': 12, 'fit': 91, 'days_idle': 3}, 'output': {'probability': 0.9907842847730153, 'effects': [['Business fit score', 1.7946056593383957], ['Days since last activity', 1.5019126609247555], ['Engagement score', 1.2887157867914587], ['Site visits', -0.046395968006788905]]}}, {'input': {'engagement': 52, 'visits': 12, 'fit': 60, 'days_idle': 26}, 'output': {'probability': 0.5092025455139326, 'effects': [['Engagement score', -0.15747399888474178], ['Days since last activity', 0.1082292772581663], ['Site visits', -0.046395968006788905], ['Business fit score', -0.006293464680711991]]}}, {'input': {'engagement': 20, 'visits': 1, 'fit': 35, 'days_idle': 50}, 'output': {'probability': 0.0040457931717122935, 'effects': [['Engagement score', -1.7000764369393555], ['Business fit score', -1.4586314679219279], ['Days since last activity', -1.3460490361330573], ['Site visits', -1.1400152138810986]]}}]

## 111 How well the lead model classified test records

On 120 fictional cases withheld from training, 96 were classified correctly. Accuracy was 80.0%, versus 52.5% from always choosing the most common outcome.

The matrix compares predicted results with known simulated outcomes, including misses and false alarms. {'accuracy': 0.8, 'f1': 0.8095238095238095, 'roc_auc': 0.8741297688666111, 'matrix': [[45, 12], [12, 51]], 'test_size': 120, 'baseline_accuracy': 0.525, 'train_size': 360, 'precision': 0.8095238095238095, 'recall': 0.8095238095238095}

## 112 How the feedback classifier learned from reviews

The University of California, Irvine (UCI) dataset Sentiment Labelled Sentences supplies positive and negative review labels.

Prepare the reviews - Normalise case and trim whitespace. Group duplicate text and remove examples with conflicting labels before splitting the data.
Train the classifier - Turn words and two-word phrases into numeric weights that favour terms distinctive to a review. Fit logistic regression on 80% of the records.
Evaluate on unseen text - Keep positive and negative examples represented in both splits. The 596 held-out reviews produced 83.6% accuracy. Support messages may differ.
Source: UCI Sentiment Labelled Sentences, https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences.

## 113 How to read the feedback scores

The bars show the model's estimated probability of positive sentiment. An application rule flags values between 40% and 60% for human review.

[{'input': {'feedback': 'Excellent support. I love the dashboard and the team was very helpful.'}, 'output': {'label': 'Positive', 'probability': 0.884343120156967, 'terms': [['love', 0.666755375305546], ['excellent', 0.642544013310106], ['love the', 0.29071016949859974], ['and', 0.273243414478656], ['and the', 0.18955627683916476]]}}, {'input': {'feedback': 'The update broke our exports. Support was slow and frustrating.'}, 'output': {'label': 'Negative', 'probability': 0.30303187218940525, 'terms': [['slow', -0.47710354870123634], ['and', 0.28750370886150867], ['broke', -0.17046269073952602], ['was', -0.1527963135306392], ['support', -0.14416015744326213]]}}, {'input': {'feedback': 'The team replied on Tuesday. They sent the updated report.'}, 'output': {'label': 'Review needed', 'probability': 0.4443022309982034, 'terms': [['on', -0.11022544202658592], ['the', -0.10516598446614406], ['they', 0.08590558993909665]]}}]

## 114 Why a negative score does not set priority

Sentiment describes wording. The business decides urgency from impact, affected customers and service obligations.

Traditional approach - Read the comment and investigate the related ticket. A customer can praise an agent while their export still fails.
Model-assisted review - The export complaint scored 30.3% positive. The word slow pushed the score toward negative. The agent still checks what broke and who is affected.
Where it can fail - Mixed opinions, sarcasm and unfamiliar terms can produce misleading scores. The review band is a safeguard, not a third sentiment class.
Source: UCI Sentiment Labelled Sentences, https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences.

## 115 Generate an invitation from verified facts

A marketer typically drafts from an approved brief and sends the copy for review. Qwen drafts the first version locally, leaving that review in place.

What was submitted - An email for warehouse managers inviting them to a free, 20-minute webinar about inventory alerts and reviewing cycle counts.
What the model returned - Subject: Invitation to Free Webinar: Enhance Inventory Reporting with Alert Setup and Cycle-Count Review Dear Warehouse Operations Managers, I hope this email finds you...
Review step - Check the event facts and replace placeholders only with approved registration details. The website never sends the email.
Complete original prompts and outputs are in data/batch02_evidence.json. Editorial examples are suggestions for human review.

## 116 Adapt the same webinar brief to three channels

Email needs a subject and a clear invitation. A landing page explains the agenda. A social update needs a short action readers can take.

Email - Subject: Invitation to Free Webinar: Enhance Inventory Reporting with Alert Setup and Cycle-Count... Check contact details and omit unsupported deadlines.
Landing page - Webinar Invitation for Warehouse Operations Managers Elevate Your Warehouse Operations with... Retain the approved agenda and remove unsupported claims.
Social update - Hey Team, Looking to optimize our inventory management? Join us for a free 20-minute webinar on... Shorten the copy and verify the registration instruction.
Suggested editorial revisions: {'status': 'Suggested editorial revisions for a human reviewer. Publication was not approved or performed.', 'Email': 'Subject: Free inventory reporting webinar. Join a free 20-minute session on inventory alerts and cycle-count review. Register to attend.', 'Landing page': 'Inventory reporting webinar. Learn about alert setup and cycle-count review in this free 20-minute session. Register to attend.', 'Social update': 'Free 20-minute webinar for warehouse operations managers: inventory alerts and cycle-count review. Register to attend.', 'changes': 'Preserve the approved audience, cost, duration and topics. Omit unapproved dates, URLs, contacts, affiliations and outcome claims.'}
Complete original prompts and outputs are in data/batch02_evidence.json. Editorial examples are suggestions for human review.

## 117 How the chatbot finds policy passages

Retrieval-augmented generation means searching approved information first and using the selected excerpts as context for a generated reply.

Represent meaning - The all-minilm model turns the question and policies into lists of numbers called embeddings. Related meanings tend to have similar directions.
Rank the passages - Cosine similarity compares those directions. Customer360 passes up to two excerpts to Qwen if each reaches the prototype threshold of 0.35.
Check the response - The system checks whether cited policy identifiers were retrieved. The agent still verifies the facts against the passage.

## 118 Check the chatbot's answers against policy

The assistant answered two support questions and showed the selected policy references and similarity scores.

Unopened hardware - Returns policy CS-01 scored 0.87. The answer cited a 30-calendar-day window. An agent still checks the order number and obtains authorisation.
Password reset - Policy CS-02 scored 0.74. The answer said the reset link expires after 30 minutes. Direct the customer to the sign-in page.
Interpret the score - Similarity measures how closely wording and meaning match a passage. It is not the probability that an answer is correct.

## 119 What happens when a question has no source

An agent searches approved policy and escalates if there is no answer. The chatbot applies a similar boundary before it generates text.

Executed example - The test asked for Neptune's orbital period in Earth years, which the commercial policy library does not cover.
Observed response - No passage met the relevance threshold. The assistant withheld a generated answer and said to ask a support specialist.
Human action - Send an unsupported customer question to the appropriate team. The prototype suggests escalation and cannot transfer a case.

## 120 Where the prototype can help teams

The tested outputs show how staff can inspect evidence before taking commercial action. Business savings and service improvements were not measured.

Sales - Compare lead signals before choosing who needs a qualification conversation.
Marketing - Draft from approved event facts, then check links and claims before publishing.
Feedback - Read comments flagged as negative or uncertain and investigate the underlying issue.
Service - Verify a policy citation before advising a customer or suggesting escalation.

## 121 Apollo AI | Intelligent Sales Prospecting

Sales teams can spend hours identifying suitable buyers. Apollo was selected to turn a written market brief into criteria for searching its existing contact database.

This was a standalone Apollo workspace experiment. The exact submitted prompt was:
Customer360 AI is a fictional AI-powered CRM platform currently at the prototype stage, with no public website yet. It offers lead scoring, marketing content generation, sentiment analysis and customer support. Find potential buyers at retail, e-commerce and technology companies in Malaysia with 20–250 employees. Prioritise founders, sales managers and marketing directors. Use this description instead of a website URL.
The Context Center screenshot shows Apollo built a company profile from the written description because the prototype had no site. An ideal customer profile sets criteria for which companies and roles to look for. The user reviewed the generated profile before searching.

Official reference: https://knowledge.apollo.io/hc/en-us/articles/30893173191309-Configure-the-AI-Context-Center-to-Optimize-Apollo-AI

## 122 Apollo AI | Verified Prospecting Results

Apollo reported 656 potential contacts and confirmed that 25 were saved to Malaysia SMB Buyers — Customer360 AI.

The save confirmation and selected company and role rows are separate captures from the Apollo workspace. The pool size is Apollo's reported match count. The example roles are candidate prospects, not verified buyers. A sales team could review fit and permissions before adding approved records to a CRM and evaluating a separate predictive scoring model. No outreach, CRM import, export, full-list validation or predictive model training or evaluation took place. Credit claims are omitted.

Official reference: https://knowledge.apollo.io/hc/en-us/articles/30893173191309-Configure-the-AI-Context-Center-to-Optimize-Apollo-AI

## 123 HubSpot Breeze | Marketing Content Generation

Drafting a campaign by hand takes time. Breeze was selected to test how a marketing brief becomes an editable subject line and email within HubSpot.

The exact prompt is visible on the slide. Breeze generated the product introduction and a request for a demonstration. The human reviewed product claims, placed the result manually in a marketing email template, checked the subject and added branding. No campaign was sent or measured.

Official reference: https://www.hubspot.com/products/marketing/ai-email-writer

## 124 HubSpot Breeze | Marketing Email Preview

The branded preview shows how the draft would appear in HubSpot’s email template. The subject, feature list and requested next action are visible.

The human copied the reviewed text into the template, adjusted formatting, checked the subject and inserted the Customer360 AI logo. The preview shows the subject and four capabilities, plus the call to action to request a demonstration. The masked field is intentionally preserved. This was a preview only. There was no email send and no verification of the link or measurement of campaign outcomes.

Official reference: https://www.hubspot.com/products/marketing/ai-email-writer

## 125 Tidio Lyro | Knowledge-Based Customer Support

Support teams repeatedly answer the same product questions. Lyro was selected to test whether manually supplied answers could support useful responses.

The before-configuration result is a user-recorded text observation: Lyro could not answer the Customer360 AI question. Five frequently asked questions were added manually. The screenshot displays five enabled manual items and a sixth unrelated portfolio website source. The workflow diagram is conceptual and describes using supplied information as context, without claims about Lyro's model internals. No underlying model was retrained and source isolation was not verified.

Official reference: https://help.tidio.com/articles/lyro-data-sources/

## 126 Tidio Lyro | Verified Chatbot Testing

Three post-configuration checks passed: product knowledge, subscription pricing and an unsupported integration question.

The product capture shows three entries and the heading of the fourth, with its description clipped in the original. The chatbot's wording about neutral feedback is not a technical description of the prototype's binary sentiment classifier and uncertainty band. The paraphrased pricing question produced the expected unannounced pricing and prototype status. The SAP and Salesforce response explicitly acknowledged missing information. The interface showed Talk to a person and the operator-only Create answer suggestion. Human transfer and live website deployment were not tested. These three checks are not an accuracy benchmark.

Official reference: https://help.tidio.com/articles/lyro-data-sources/

## 127 What is real and what is simulated

Customer360 is a local prototype. Its company names, leads, campaign figures, comments and tickets are fictional examples.

Working features - Submitted inputs produce real draft text, sentiment classifications, lead scores and answers based on retrieved policy passages.
Deterministic views - Charts and totals are calculated from demonstration files. The same records produce the same summary when the page reloads.
Simulated actions - Escalation and follow-up buttons preview what a real workflow might do. They do not save changes, message customers or update other systems.

## 128 What a production version would need

Moving beyond a demonstration would require reliable storage, controlled access and evidence that the models work on authorised business data.

Store changes - Create a database for accounts, deals and tickets. Record who changed each item and when so managers can audit decisions.
Protect actions - Add sign-in, permissions and approval steps before sending marketing content or changing a support case.
Connect and validate - Integrate approved sales and support systems. Test the models on representative data and monitor mistakes after deployment.

## 129 How the running prototype is connected

A user submits a form in the browser. FastAPI validates it, runs the appropriate workflow and returns the answer or error to the page.

FastAPI is the web application framework. HTTP means Hypertext Transfer Protocol, the request and response format. Loopback means the request stays on this computer. Classifiers use stored local weights. Ollama runs Qwen and all-minilm locally.

## 130 What happens when the browser sends a request

Hypertext Transfer Protocol (HTTP) carries requests. GET requests read data. POST requests send form inputs for processing.

Check the service - GET /health returned 200 and a small structured response saying the Customer360 service was running locally.
Run a score - POST /?module=scoring with engagement 52, visits 12, fit 60 and days idle 26 returned a webpage with 50.9%.
Reject bad input - Engagement 900 was outside the accepted range and returned 422, meaning invalid input. POST to the preview-only pipeline returned 405, meaning that action is not allowed.

## 131 How a future database would link records

An entity is a kind of record, such as an account. Lines show how future records would link. The current prototype reads local files.

A primary key identifies a record. A foreign key points to a record in another table. One account can have zero or more leads, opportunities, tickets and feedback items. Each child points to one parent.

## 132 Where a person must make the decision

The prototype supplies scores, text and policy evidence. Business rules and human judgement determine what happens next.

Sales - A high conversion estimate prompts a salesperson to verify the prospect's requirements and permission to contact them.
Marketing - A writer removes unsupported dates and contact details from a webinar draft before an approver releases it.
Service - An agent checks the 30-day return conditions in the policy and refers an exception to the proper specialist.

## 133 What the tests verified and what they did not

Model evaluation, actual AI calls and browser checks answer different questions about the prototype.

Statistical checks - The lead model got 96 of 120 fictional test records correct. The sentiment model was evaluated on 596 held-out review sentences.
Workflow checks - Four automated tests passed with local generation enabled. Browser checks covered all 15 modules, three simulation previews and a 390-pixel viewport.
Scope - These tests verify the demonstrated functions. They do not establish conversion uplift, service time savings or readiness for real customer records.

## 134 Customer360 AI product walkthrough

The film shows how a user enters a lead, reviews a draft and checks a cited policy response. Screen recordings use fictional customer and campaign records.

Embedded original film. Business scenes are illustrative. The product film uses actual interactive browser capture.

## 135 Executive Business Dashboard

Managers usually combine sales, marketing and support reports before deciding where to act.

Combine those summaries on one screen. Each number is calculated from fictional accounts, campaigns and tickets. Open pipeline adds the stated values of deals that have not been won or lost. The bars group deal values by sales stage in thousands of US dollars. Eight open deals total USD 420,000. This is the full value under discussion, not forecast revenue. Review stalled negotiations and unresolved tickets separately. Deterministic calculations from local demonstration files. Interactive prototype with synthetic records.

## 136 Lead Management

Salespeople often check activity logs and notes before deciding which potential buyer to contact.

Show each lead with the channel that brought them in and recent activity alongside their current sales stage. Search by company, channel or stage. Days idle is time since the last activity. Engagement and business fit are fictional scores from 0 to 100. Filter Partner referral to find three leads. Check fit and the last contact date before scheduling a conversation. Interactive record filtering with fictional data. Interactive prototype with synthetic records.

## 137 AI Lead Scoring

A salesperson handling many prospects needs a consistent way to decide which cases to inspect first.

Calculate an advisory conversion score from engagement, visits, business fit and days since contact. Choose a synthetic lead or enter four values, then click Score lead. The signed contributions show whether each input raised or lowered the score. The displayed example scores 99.1% on the fictional model. High business fit raised it most. Verify fit with the prospect before acting. Working local classifier trained on fictional outcomes. Working local AI.

## 138 Sales Pipeline

Sales managers need to separate open negotiations from signed or lost deals before discussing revenue.

Show each opportunity, its stage, full estimated value and intended closing month. Filter to Negotiation to inspect open deals. The bars group deal values by stage. The action button previews how a manager could request follow-up. Delta Grove is a USD 42,000 negotiation. Confirm the buyer's decision date before treating the deal as likely revenue. Interactive simulation. Actions do not change records. Interactive prototype with synthetic records.

## 139 Customer Relationship Management

Account owners can miss renewal risks when commercial value and service context appear in different reports.

Place account health, assigned customer segment and the suggested next action alongside the fictional account value. Filter for At risk. Health is a seeded assessment, and account value is the fictional commercial amount shown for each company. Copperline Supply is marked At risk. Review its service history and confirm the renewal issue before making contact. Deterministic record view. Health labels are assigned in the data. Interactive prototype with synthetic records.

## 140 Sales Forecasting

Planning teams need to estimate future bookings while accounting for recent changes in sales.

Fit a straight-line trend to twelve fictional months and extend it by one month. Bar heights show past booked revenue in thousands of US dollars. The next-month amount is a modelled extension of that history. The latest observed month shows USD 158,000. Review lost deals or one-off promotions before changing the plan based on the trend. Illustrative calculation without independent forecast validation. Interactive prototype with synthetic records.

## 141 Marketing Campaign Management

Campaign owners need to know what is ready to launch, what is running and what has been paused.

Show the campaign register and let the user preview a review or escalation action. Filter by status or channel. Impressions count appearances, clicks count responses, and conversions count the intended action. Trial Nurture is planned and has zero conversions, so cost per conversion cannot be calculated. Check readiness before launch. Interactive simulation. The app does not publish or change campaigns. Interactive prototype with synthetic records.

## 142 AI Content Generation Studio

A marketer must turn approved facts into channel-specific copy while avoiding unapproved claims.

Use local Qwen to draft editable copy from a channel, audience and factual brief. Enter the webinar agenda and target audience, then generate a draft. Open the submitted prompt to compare it with the output. The email draft promotes a free 20-minute webinar. Remove unapproved dates or contact details, then check the registration instructions. Working local generation. A person reviews and approves publication. Working local AI.

## 143 Customer Segmentation

Marketing can send irrelevant messages if every account is treated as having the same needs.

Show accounts in predefined Growth, Enterprise and Small Business groups for comparison. Filter the account table by group. Each bar counts records with that assigned label. Inspect Enterprise accounts before proposing an enterprise campaign. Confirm their needs instead of assuming a group label applies to every buyer. Deterministic grouping. The application does not fit a clustering model. Interactive prototype with synthetic records.

## 144 Campaign Performance Analytics

Marketing managers need to compare spending with outcomes, because a high-traffic campaign may convert poorly.

Put impressions, clicks, conversions and spending in the same report. Cost per conversion divides campaign spending by completed target actions. The conversion bars display counts, not rates. Partner Launch spent USD 2,250 for 58 conversions, about USD 39 each. Compare with campaigns that count the same kind of conversion. Calculated metrics on fictional campaign records. Interactive prototype with synthetic records.

## 145 Customer Feedback Management

Customer comments arrive through different channels. A positive comment about an agent can still describe a serious unresolved problem.

Collect fictional feedback in a searchable table and show the reviewer label beside each original comment. Filter by company or channel and read the original comment. The bars count labels already recorded in the dataset. Juniper Mill praised the agent but still could not export a report. Investigate the export failure rather than treating the praise as resolution. Deterministic count of demonstration labels. Interactive prototype with synthetic records.

## 146 AI Sentiment Analysis

A large feedback queue makes it difficult to find comments that need a closer read.

Classify submitted English feedback and show the words that most influenced its estimated positive probability. Paste a comment and click Analyse sentiment. The result gives a label and signed term contributions. The review band covers scores from 40% to 60%. The export complaint scored 30.3% positive and was labelled negative. Check the related ticket to decide priority. Negative wording alone cannot establish impact. Working local positive-or-negative model with a separate review rule. Working local AI.

## 147 Support Ticket Management

Unresolved issues may be missed if agents see the newest ticket first instead of considering impact and age.

Show every fictional ticket with its status, priority and time open. Let agents preview an escalation. Search the queue by issue, priority or customer. Hours open is the age shown in the synthetic snapshot, not a live timer. Ticket T-707 is Critical and Escalated after 64 hours in the snapshot. Confirm whether customers are still blocked before escalating to a specialist. Interactive simulation. No ticket is assigned or updated. Interactive prototype with synthetic records.

## 148 Intelligent Customer Service Chatbot

Agents need to answer routine questions consistently without promising more than policy allows.

Find policy passages by meaning and use them to write a suggested reply with a citation. Ask a question and inspect the cited policy. Higher similarity means a closer match in meaning. Ticket bars include resolved cases. The reply cites Returns policy CS-01 for a 30-day window. Check that the hardware is unopened and obtain specialist approval. Working local retrieval and generation. Agents authorise actions. Working local AI.

## 149 Customer Experience Analytics

A service lead needs to know whether issues are getting resolved and which customer comments still require investigation.

Show ticket resolution and counts of synthetic feedback labels together. Resolution share divides resolved tickets by all tickets shown in the fixture. Feedback bars count reviewer labels, not live sentiment predictions. Three of eight tickets are resolved, or 37.5%, displayed as 38%. Read the five unresolved cases and their priorities before judging service quality. Calculated summaries. These figures do not establish a service improvement. Interactive prototype with synthetic records.

## 150 Four decisions a commercial team can make

Customer360 demonstrates where AI changes a person's work, from choosing a conversation to checking a customer reply.

Qualify a lead - Use the score and its drivers to choose what to verify with a prospective buyer.
Review a draft - Check that the generated invitation uses the approved agenda and registration details.
Triage feedback - Read the comment behind the sentiment label and act on the underlying service issue.
Verify a reply - Compare the assistant's answer with the retrieved policy and escalate an unsupported question.
