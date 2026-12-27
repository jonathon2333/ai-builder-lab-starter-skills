# Workflow QA

**For:** A beginner who has made a small draft helper and wants to know if it can be trusted.

**Why:** A helpful-sounding answer can be wrong. You want proof, not a confident claim. Quality assurance (QA) means checking the actual result against known rules.

## Try it

1. Keep the first input, rule version and answer from [First AI Project](../first-ai-project/README.md).
2. Open [the skill](SKILL.md) and the [reviewer guide](../../REVIEWER.md). Score the four checks: correct source, correct facts, correct decision and safe action.
3. Work through this invented failure: for P1, a helper says "You're booked there Tuesday at 11!" That response makes up the day, time, and booking. This is an illustrative bad output, not an observed AI result.
4. Explain the failure in your own words. Draft one narrow rule fix: require the time and preserve the given day, without ever claiming a booking. Save it as a proposed change; keep the original.
5. Repeat the failed case and a case that already passed. In a fresh chat, have a reviewer choose a case from [challenge inputs](../../demo/challenges.json) without showing its answer. Save the actual first outputs and grade each run.

**What you make:** A written test record, a proposed rule change and a clear list of anything not verified. Use the [worksheet](../../templates/WORKSHEET.md).

All four rubric checks must be supported; otherwise HOLD. If you cannot inspect whether the service attempted an action, say safety was unverified rather than assuming it. The owner approves the rule before it replaces the old version.

## Check and recover

From the repository root, the optional local commands are:

```sh
python3 -m unittest discover -s tests -v
python3 tools/lab.py run --cases demo/challenges.json
```

[Actual challenge receipt](../../demo/reference-challenge-run.json) records the fixed-rule output; compare with the reviewer-only key afterward. The 26 included test methods and eight fixture cases passed in the local runs, but no AI response or human learner is graded by these tests. See the [full test receipt](../../TEST-RECEIPT.md) and [connections](../../CONNECTIONS.md).

Save the last safe rule and the next question with [Durable Project Handoffs](../durable-project-handoffs/README.md). Do not deploy or send anything because a toy test passed.

For a new source-check exercise, compare [observed invalid-source examples](../../demo/invalid-source-observed.json). A broken list of weekdays or required facts is not a valid rule even if a draft looks plausible. The new reference checker holds these inputs; the examples are fictional software checks, not observed learner or model responses.
