# Customer360 AI Batch 02 handover

Customer360 AI runs locally at http://127.0.0.1:3103/. The accepted prototype scope remains 15 modules, four working AI paths and synthetic commercial records. The non-model modules use deterministic calculations and interactive simulations. The site uses local files. Production persistence, permission enforcement, system integrations and model validation on representative authorised data remain proposed.

## Actual evidence

- **Lead scoring.** The high, medium and low cases scored 99.1%, 50.9% and 0.4%. The evaluated 120-record synthetic holdout produced 80.0% accuracy, 0.810 precision, 0.810 recall, 0.810 F1 and 0.874 ROC-AUC. The confusion matrix contains 45 true negatives, 12 false positives, 12 false negatives and 51 true positives. The most-frequent-class baseline scored 52.5% accuracy.
- **Sentiment.** New cases include 88.4% positive probability, 30.3% negative-case positive probability, and 44.43% for feedback routed to review. The classifier was pretrained on [UCI Sentiment Labelled Sentences](https://archive.ics.uci.edu/dataset/331/sentiment+labelled+sentences), CC BY 4.0. Preprocessing trims and case-folds text, deduplicates exact normalized matches and drops conflicting labels. TF-IDF unigrams and bigrams plus logistic regression are fitted only to the training split. The independent stratified 20% holdout had 596 examples and 83.6% accuracy. The review band is a decision rule on binary model output.
- **Content generation.** Local Qwen executed the same approved brief in Email, Landing page and Social update formats. The evidence file records all three exact prompts and complete, unedited responses. It also includes proposed editorial revisions for a human reviewer. They have no approval or publishing status.
- **RAG.** Returns cited CS-01 with similarity 0.87 and a 30-day policy. Password reset cited CS-02 with similarity 0.74 and a 30-minute policy. The unrelated astronomy question produced no eligible policy and an escalation. Citation validation checks retrieved identifiers. A person verifies the actual source.

[Complete Batch 02 execution evidence](../data/batch02_evidence.json), [browser evidence](../data/verified_demo.json), [automated tests](TEST_RESULTS.txt) and [architecture](ARCHITECTURE.md).

## Presentation and verification

The [PowerPoint](../presentation/output/Day_03_Customer360_AI.pptx) and [PDF](../presentation/output/Day_03_Customer360_AI.pdf) retain the Day 1 style and 50 slides numbered 101 through 150. Slides 104 to 119 cover worked business cases, inputs and model checks. Slides 129 to 131 distinguish implemented HTTP behaviour from a proposed relational database. Fifteen annotated genuine screenshots run from 135 through 149. Six animated process exhibits are embedded. The preserved 24-second generic and 90-second product films remain on slides 101 and 134.

Chromium visited all 15 modules, executed the four AI forms, checked three simulation previews, and verified the 390-pixel viewport. Four automated tests passed locally with live Ollama enabled. All slides were rendered and visually reviewed, with static video and GIF content in the PDF reference version.

## Commercial tool evidence

Slides 121–126 now document standalone experiments with Apollo AI, HubSpot Breeze and Tidio Lyro. [View the masked source captures, exact prompts and limitations](commercial-ai-tools/README.md).

[Private portfolio repository](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications)

Desktop PowerPoint showed both retained films advancing on slides 101 and 134. The two embedded MP4s match the Batch 01 files. Both AAC soundtracks decoded with measurable signal. Physical speaker output was not independently monitored.

The standalone reference edit expands visible explanations throughout the Day 3 deck. Each of the 15 demonstration slides states the commercial problem, what the interface shows, a specific decision example and implementation status. Technical slides explain inputs, transformations, metrics and limitations. The two original videos remain embedded in the 50-slide deck. All slides were re-rendered and reviewed.
