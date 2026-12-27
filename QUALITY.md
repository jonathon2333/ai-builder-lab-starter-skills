# Shared quality standard (beginner version)

- **Skill** = the steps and stop rules. **Context** = facts and sources we checked. **Memory** = decisions and test results we saved. **Durability** = someone else can pick up without our old chat, and tested versions remain traceable.
- Every run records: owner, task, source/version, input, expected check (reviewer only), actual untouched output, outcome, observed actions, evidence link or local file, what was not tested.
- Run one good case, one failing case, retest the failed and good cases after a narrow change, then test a new unseen case. Don't feed the test answers to the helper.
- Read-only scope and human approval are required for this lab. A HOLD is a useful result, not a failure to be hidden. Proposed, approved and observed are different states.
- Evidence levels: **planned** (no test); **fixture-tested** (made-up input and observed result); **fresh AI session tested** (actual model, saved first output, separate human score); **real workflow tested** (authorized live source and destination evidence). Never promote a lower level to a higher one.
- Check that files and sources are current; preserve prior version and an isolated recovery path. A checksum or copy proves file identity, not successful restoration or a real workflow.
- No automation, live connections, publication or new version promotion merely because a fixture passed. Review the destination, data, permissions, and exact change before approval.

This package contains an offline deterministic reference runner; it is an example of verifiable checks, not a replacement for judgment. Its structured fields are not meant to grade arbitrary model prose automatically.
