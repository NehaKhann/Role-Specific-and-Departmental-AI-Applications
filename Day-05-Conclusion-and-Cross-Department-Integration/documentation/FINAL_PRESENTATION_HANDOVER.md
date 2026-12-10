# Final Enterprise360 AI usability and presentation handover

[Enterprise360 AI](http://127.0.0.1:3105/) opens to a business introduction, four-department integration map and links to the Command Centre and guided Business Scenarios. All 11 destinations open working application views. The seven scenarios load example inputs into the actual case form. The practice outage deliberately withholds stock evidence for that assessment. It is labelled as a simulation and cannot be used on a live case.

## Verified journeys

The acceptance run used its own database. **E360-001** in that database was the successful practice case. A human recorded four staff, reassessed, obtained Ollama guidance, completed the contract review and recorded a simulated approval. **E360-002** was the separate live order. All four sources returned business evidence over HTTP. Stock passed with 120 gloves for 100 requested. Staffing stayed unconfirmed and FinGuard returned MYR 12 against MYR 8,000 required. Contract review did not clear those blockers. Reassessment and simulated rejection were verified. Both decisions persisted after restarting the isolated server.

The existing canonical walkthrough database on port 3105 was preserved. Its approved fixture is E360-001, and its previously recorded live case is E360-004. Reference numbers are local to each database.

The 12-test automated suite passed. Chrome verified all navigation destinations, both complete workflows, evidence-backed Ollama guidance, input validation, disabled approval, the practice outage and a 390-pixel mobile viewport. Reassessment disables competing write actions until the new revision returns. The website uses the established read-only departmental connectors.

## Deliverables

- [Editable Day 5 PowerPoint](../presentation/output/Day_05_Enterprise360_AI.pptx) and [matching PDF](../presentation/output/Day_05_Enterprise360_AI.pdf)
- [Business user guide with copyable inputs](ENTERPRISE360_USER_GUIDE.md)
- [Ordered genuine Chrome capture manifest](USABILITY_EVIDENCE.md) and [verification report](USABILITY_VERIFICATION.md)
- [Speaker notes](SPEAKER_NOTES.md), [first-time reader review](SLIDE_QUALITY_REVIEW.md) and [diagram mapping](DIAGRAM_MAPPING.md)

The deck retains 50 slides, numbered 201–250, with dividers on 207 and 218. Slides 238–247 show the updated navigation, scenario inputs, evidence review, cited advice, human decisions and audit. The earlier slides were reviewed and clarified using business questions and plain-language explanations. The editable exhibits and source diagrams remain available. The previous release is preserved in Git history.

To regenerate the usability walkthrough slides, run `presentation/source/update_usability_deck.py` with the Day 5 directory, staging directory containing the ordered browser captures under `evidence/`, and the baseline deck from commit `af6632f`. Export the resulting editable PowerPoint from desktop PowerPoint.
