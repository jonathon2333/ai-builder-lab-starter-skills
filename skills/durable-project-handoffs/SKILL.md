---
name: durable-project-handoffs
description: Help a beginner preserve one draft-only workflow with versioned rules, a decision note, a test receipt, a pickup record and a cold reopen check.
metadata:
  version: "0.1.0"
---

# Leave a good handoff

**Why:** You should be able to stop for dinner and pick up tomorrow without remembering every chat.

1. Keep one project folder. Use [templates](../../templates/WORKSHEET.md) only if the project has no equivalent record. Save the current skill, rules, sample input and actual test result. Never save passwords or private data.
2. In START HERE, record the goal, owner, current rule version, approved scope, last verified result, exact evidence location, next action and any HOLD. Use a relative file name instead of a private cloud URL in shared examples.
3. Log important decisions. Was it proposed, approved, or verified? A copied file is not a restored project; record these separately.
4. Give someone else a fresh task: "Open START HERE and the named files. Without the old chat, tell me what is current, what you may do, which test ran, and the next safe action." Ask them to run the exact sample if safe. Record the actual response and what was not proven.
5. Confirm the version, file identity and test output match. If artifacts are missing, conflicting, or stale, HOLD. If a new version has not been approved, leave the last safe one active. Restore only in an isolated folder; never overwrite a real system as a lesson.
6. Save one stop receipt. The next reviewer should not have to guess.

## Practice prompt
Read only the fictional project checkpoint and referenced files provided. Return the exact current version, what the last test really demonstrated, what is still unverified, the owner and next safe step. If a referenced file is missing or conflicting, return HOLD and name it. Do not read other private files, connect any service, send, change anything, claim a restore, or promote a version. If you can't verify a checksum yourself, say so and ask the reviewer to verify it.
