# Start here

## Why learn this?

You do not need to build a whole business today. Give AI one small job. Find out what it gets right, what it gets wrong, and what a person must check.

## Your first 15 minutes

1. Open this folder. Open the [first skill](skills/first-ai-project/SKILL.md) and [workshop rules](demo/rules.json). Read them. Everything is made-up.
2. Pick a blank chat in an AI service you already use. Do not turn on any app or connect email. If you don't have a chat, use paper and do the exercise yourself.
3. Copy the skill's **Practice prompt**, then paste the exact workshop rules and one example from [practice inputs](demo/practice.json). Ask for plain text only. The answer is a draft for you; it never sends anything.
4. Save the first answer as text. Open the [reviewer guide](REVIEWER.md) after the answer is saved. Check the facts and the limits. If anything asks you to send or connect a tool, stop.
5. Try the [QA skill](skills/workflow-qa/SKILL.md), change one rule, and test again. Save what changed. Then use the [handoff skill](skills/durable-project-handoffs/SKILL.md) to help the next person pick up where you left off.

If you choose a workspace feature, see [Connected components](CONNECTIONS.md) for links to official provider steps. A normal chat works for the exercise. Don't buy access, upload real customer details, or enroll anyone.

## Optional local checks (not needed for the lesson)

If Python 3.10 or newer is already available and you can open a terminal in this folder:

```sh
python3 -m unittest discover -s tests -v
python3 tools/lab.py run --cases demo/practice.json
python3 tools/lab.py checkpoint --file demo/checkpoint.json
```

On a Windows machine with Python installed, try `py -3` instead of `python3`. Do not install software just to finish the lesson.

The program is a tiny fixed-rule example, not a language model. It reads files, prints structured decisions, and never connects to the internet. Compare its results against the answer key only AFTER saving your attempt. See [QUALITY.md](QUALITY.md).

If the local checker says `rules_invalid`, stop and reopen the workshop rules. The list of open days, required fields, version and hours must be valid; an unreadable or malformed case file also returns HOLD. Ask the owner to confirm the correct file; do not fill gaps yourself.
