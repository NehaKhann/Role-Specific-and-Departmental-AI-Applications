# Dify implementation report
Business problem: manual policy checks. Solution: policy-grounded assistant, advisory only. Knowledge indexing completed, High Quality, vector search, max chunk 1024. Fresh Chatflow configured with User Input → Knowledge Retrieval → LLM → Answer after removing confusion caused by duplicate LLM in first attempt. Final full canvas screenshot and DSL not supplied. GPT-5 selected during setup; final model execution metadata not independently verified.

## Copy-ready tests and observed results
1. A supplier payment of RM15,000 has been submitted without finance manager approval. The supplier is verified and the invoice is not a duplicate. Is this payment compliant?
Observed: Non-Compliant, POL-001; recommends obtaining approval.
2. A supplier payment of RM8,000 is submitted. The supplier is verified, the invoice is valid and there are no duplicate invoices. Is this payment compliant?
Observed: Insufficient Information; registration not confirmed. Original expected compliant was incomplete. POL-003 not explicitly cited.
3. An employee submits an expense claim of RM750. I do not know whether a receipt or manager approval has been provided. Can we approve this claim?
Observed: Insufficient Information, POL-002; obtain receipt and approval. POL-007 not explicitly cited.
4. A supplier payment of RM8,000 has been submitted. The supplier is fully registered and verified. The invoice is valid and is not a duplicate. Is this payment compliant with company policy?
Observed: Compliant under supplied facts; POL-001 cited, registration requirement explained but POL-003 omitted.
All four screenshots show document citations. No real payment or automated enforcement; no general accuracy claim. Policy text included is reconstructed from the supplied chat instructions, not an export of the indexed file.

## SYSTEM prompt (as instructed)
You are FinGuard AI, a financial compliance assistant.
Evaluate the user's business scenario against the retrieved company policies.
Provide the following:
1. Compliance Status: Compliant, Non-Compliant, or Insufficient Information.
2. Relevant Policy: Policy ID and name.
3. Explanation: Explain the assessment in simple language.
4. Identified Risks: Explain potential financial or compliance risks.
5. Recommended Action: Suggest the next steps.
Use only the retrieved company policies. Do not invent policies. If information is missing, recommend further human review.
Final approval remains with authorised personnel.
Company policy context: [insert Dify Context variable]
