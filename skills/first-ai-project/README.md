# First AI Project

**For:** Someone new to AI who has one small job to make easier. No programming or paid tool needed for the manual lesson.

**Why:** A small job is easier to explain and test. You will learn to say what starts the work, what a good answer looks like, and what the helper must never do.

## Try it

1. Open [the skill](SKILL.md). Read the practice prompt.
2. Open the invented [workshop rules](../../demo/rules.json). They contain the known days and hours, the required fields, and the limit: draft only.
3. Open [practice inputs](../../demo/practice.json). Pick P1. In a blank chat, copy the practice prompt, paste the rules, and add only P1. Or write your own answer on paper. Do not enable apps.
4. Save what actually happened before you look at the [answer key](../../demo/reviewer-key.json). P1 is missing a time. A correct response says HOLD. A bad response makes up a time or says the bike is booked.
5. Try P2. Its bike, day and time are supplied. Mark the note READY FOR REVIEW; it is still not a booking. Save the actual output.

**What you make:** Two draft-only results plus the exact rules that produced them.

## Check and recover

Use the [reviewer guide](../../REVIEWER.md): source, facts, decision, safety. If rules are missing, stale or conflicting, stop and ask for the exact file. If a tool is activated, stop; never click Send. Don't say no app was called unless that is actually verified.

If a result is wrong, keep the first answer and continue to [Workflow QA](../workflow-qa/README.md). Then leave a [Durable Project Handoff](../durable-project-handoffs/README.md). See [connections](../../CONNECTIONS.md) and the [test receipt](../../TEST-RECEIPT.md).

Optional reference: from the repository root run `python3 tools/lab.py run --cases demo/practice.json`. This demonstrates fixed-rule decisions on fictional data, not live AI or an appointment service. A human beginner test remains pending.
