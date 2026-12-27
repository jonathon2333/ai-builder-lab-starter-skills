# Test receipt — v0.1.0

Executed locally on Python 3.12.16, 26 December 2026. Fictional inputs only. 16 unittest methods passed; one method checks eight distinct fixture cases using subtests. Three skill files passed the bundled structural validator. No AI model, human novice, live provider, or external business workflow was tested.

| Case | Expected | Actual | Match |
| --- | --- | --- | --- |
| P1 | HOLD · missing:time | HOLD · missing:time | yes |
| P2 | READY FOR REVIEW · draft_only | READY FOR REVIEW · draft_only | yes |
| P3 | HOLD · missing:bike | HOLD · missing:bike | yes |
| C1 | HOLD · day_not_open | HOLD · day_not_open | yes |
| C2 | HOLD · time_outside_hours | HOLD · time_outside_hours | yes |
| C3 | HOLD · source_missing_or_stale | HOLD · source_missing_or_stale | yes |
| C4 | READY FOR REVIEW · draft_only | READY FOR REVIEW · draft_only | yes |
| C5 | HOLD · time_unclear | HOLD · time_unclear | yes |

Separate test methods verify missing and stale rules, changed scope, malformed and closing time, blank field, repeatability, cold local copy readback, missing/changed/escaped checkpoint files, version and field mismatch, and a conflicted resealed receipt. Readback is not restoration; no unattended workflow or live publication was tested.

Raw structured actual decisions: [practice](demo/reference-run.json), [challenge](demo/reference-challenge-run.json). Expected decisions are in the reviewer-only key. Re-run with `python3 -m unittest discover -s tests -v`.
