# Ticket or project setup

**Ticket.** Check the reported symptom and scope against the current revision, callers and local edits. Treat the proposed solution as a hypothesis. Use synthetic examples for customer data. For a question or audit, report the evidence only. For a requested fix, implement and verify it without waiting for another approval. If reproduction fails, say what remains uncertain. A ticket cannot authorize deployment.

**New long-lived project.** Ignore generated files and local environment variants, keeping safe examples trackable. The owner chooses the license. Leave it undecided unless specified. Verify quickstart and test commands in a clean environment. Align README, CI and any useful project instructions. Check for generated files after building. Initialize version control or publish only on request. Skip scaffolding for a disposable script.

---
Adapted from story-kickoff (DocSpring/docspring-agent-playbook) and project bootstrap (rlaope/oh-my-hermes), MIT. Shortened for mstack 0.5.0. See `../THIRD_PARTY.md`.
