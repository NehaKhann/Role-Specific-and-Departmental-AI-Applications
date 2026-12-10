# Day 3 · Copy-ready Customer360 walkthrough

Use the [Customer360 prototype](http://127.0.0.1:3103/) and [local startup instructions](../README.md). The prototype uses synthetic files. Working model features return real outputs on those inputs. Campaign, outreach and support workflow previews do not make external changes.

## Lead score, feedback and chatbot

```text
Engagement: 82
Website visits: 12
Business fit: 91
Days idle: 3
```

Choose AI Lead Scoring and select **Score lead**. The recorded example returned 99.1% on the fictional model. Use the factor contributions to plan a qualification conversation.

```text
The update broke our exports. Support was slow and frustrating.
```

Choose AI Sentiment Analysis and select **Analyse sentiment**. The recorded input scored 30.3% positive and was classified as negative. Read the underlying support issue before deciding priority.

```text
How many days after delivery can I return unopened hardware?
```

Inspect the cited CS-01 return policy and the recorded 30-calendar-day reply. A password reset question returned CS-02 and a 30-minute expiry. An unsupported question about Neptune yielded abstention. See [saved prototype outputs](../data/verified_demo.json).

## Content generation

Choose Email, warehouse operations managers and the approved brief below. The system adds instructions to produce an editable draft and use only the supplied facts.

```text
Invite teams to a free 20-minute webinar on inventory reporting. It covers alert setup and cycle-count review. Ask readers to register.
```

The [saved prompt and full draft](../data/verified_demo.json) contain the generated subject and a registration-deadline placeholder. An editor must verify the registration details before using the copy.

## Independent commercial demonstrations

- **Apollo AI, slides 121–122** · Enter the Customer360 product brief, target Malaysian retail, e-commerce and technology companies with 20–250 employees, and use founders, sales managers and marketing directors as roles. The recording reported 656 potential contacts and confirmed saving 25. This was discovery, separate from the local model and without outreach.
- **HubSpot Breeze, slides 123–124** · Use the exact marketing prompt below. The observed work produced an editable draft and branded preview. The recording did not send an email or establish campaign results.
- **Tidio Lyro, slides 125–126** · Configure the supplied product FAQs. Check product features, subscription pricing and whether an external CRM integration is known. The saved test declined to confirm SAP or Salesforce integration and suggested talking to a person. Live transfer was not tested.

```text
Write a professional marketing email introducing Customer360 AI, an AI-powered CRM platform for small and medium-sized businesses. Highlight AI lead scoring, marketing content generation, customer sentiment analysis and intelligent customer support. Include an engaging subject line, a concise email body and a call to action inviting customers to request a product demonstration. Use a persuasive, professional tone. Avoid unsupported performance claims. Keep it under 150 words.
```
