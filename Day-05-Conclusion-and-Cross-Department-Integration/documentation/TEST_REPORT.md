# Phase 2 test report

- **Automated suite** · 10 passed using isolated SQLite files. Covered validation, fixture approval and rejection, insufficient stock, insufficient budget, missing staffing, contract pending, stale revision, duplicate decision, foreign key enforcement, transaction rollback, deterministic summary and no departmental writes. The timeout and malformed responses were injected mocks.
- **Real HTTP** · E360-002 retrieved stock and Finance budget from the original departmental services. Sales and HR returned unavailable observations. The hub stayed responsive and blocked approval due to the live budget shortfall and missing staffing and contract review.
- **Real Chrome** · Created E360-001, assessed it, recorded a fictional contract review, approved it, inspected the audit display and checked overflow at a 390-pixel viewport. Captured the blocked live case and its source results separately.
- **Process restart** · Stopped and restarted the Day 5 server using the same isolated database. One simulated decision remained and both cases were accessible.
- **AI** · Deterministic fallback returned four citations for the fixture. Live Ollama generation was not exercised.
- **Presentation** · See [handover](PHASE_02_HANDOVER.md) for release status.
