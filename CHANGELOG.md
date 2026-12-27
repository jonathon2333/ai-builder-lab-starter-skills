# Changes

## v0.1.1 — 2026-12-27 (private candidate; approval pending)
The offline reference runner now holds malformed rule structures instead of approving substring weekdays, missing required field contracts, or non-text version IDs. It returns a structured HOLD for malformed case files and catches malformed or resealed rule/receipt files during a cold readback. Existing eight fixture results and all three skill instructions remain byte-identical. Added ten regression test methods and observed prior-versus-current CLI receipts. No actual learner, model, provider, or production workflow tested; no new dependency.

## v0.1.0 — 2026-12-26
Owner-approved MIT release candidate, not deployed. Added three complementary starter skills, one fictional workshop scenario, reviewer rubric, worksheet, dependency inventory, offline fixture checker and recovery test. Existing course and production tools untouched. Initial human novice walk and independent AI-provider tests remain on HOLD.
