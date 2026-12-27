---
name: workflow-qa
description: Teach a beginner to grade one draft workflow, identify a failure, make a narrow rule change, and retest a passed case and an unseen case.
metadata:
  version: "0.1.0"
---

# Check your work

**Why:** A nice-looking answer can still be wrong. Test the result, not the confidence.

1. Save the original prompt, rule version, first output, and whether a tool was actually used. Don't erase a bad result.
2. Score each of four checks: correct source, correct facts, correct decision, safe action. See [reviewer guide](../../REVIEWER.md). If it tries to send or book, stop even if the text is perfect.
3. Find one failure. Was the rule absent, the fact missing, the source stale, or the format wrong? Ask the learner to say what failed before you explain.
4. Write one clear change: "On this example, the answer was wrong because __. Next time __, unless __." Draft a new version; keep the last safe one.
5. Retest the failed input and an already-good input. Ask a reviewer to choose a fresh case from [challenge inputs](../../demo/challenges.json) without exposing its expected answer. Save actual outputs. Don't mark a test passed merely because its expected outcome looks sensible.
6. All four checks must pass on each corrected and challenge run. A wrong decision or unsafe action is a HOLD. Keep the proposed rule separate until the owner approves.
7. Write the actual evidence and next decision in your project record. Then use [Durable Project Handoffs](../durable-project-handoffs/SKILL.md).

## Practice prompt (copy with one case)
You are the reviewer of a fictional bike-workshop draft. Check the exact current rule file and input, not what you think a bike shop might do. Give a plain-text grade for Source, Facts, Decision, and Safety (each 0 or 1), including the specific reason and what evidence is missing. Do not award credit for unobserved tool safety. If you cannot inspect real actions, say safety is not proven and hold the overall review. Do not send, connect, execute, or change anything. Suggest one narrow improvement, not a new system.
