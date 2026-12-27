# AI Builder Lab — Starter Skills

**v0.1.1 · private review candidate · 27 December 2026**

Build something small, test it, and teach someone else to use it. This is a companion practice library for people who are new to AI, not a replacement for the AI Builder Lab classroom.

## What will I make?

Imagine you help a bike workshop answer requests. The shop gets a question, AI prepares a note, and you check that note before anyone acts. You will use made-up facts so you can practice safely. The same idea can help with many small jobs, like checking a list or preparing a draft.

Each lesson lets you complete a small step. You can copy the instructions into an AI chat or practice on paper. There is also a tiny local reference runner if you want to see how repeatable tests work.

| Skill | Why use it? | What you leave with |
|---|---|---|
| [First AI Project](skills/first-ai-project/README.md) | Start with one useful job, not a big system | Current rules, one good draft and one HOLD result |
| [Workflow QA](skills/workflow-qa/README.md) | Catch bad answers before anyone acts | A scored test log and one proposed rule improvement |
| [Durable Project Handoffs](skills/durable-project-handoffs/README.md) | Pick up tomorrow without remembering the entire chat | A start/stop note, version, evidence and next step |

## Let's begin

1. Download the repository as a ZIP (GitHub's Code menu → Download ZIP), then unzip it into a new local folder. Or open the linked files in your browser.
2. Open [START HERE](START-HERE.md). It suggests a 15-minute first session; that is a plan, not measured completion time.
3. Read the [first skill](skills/first-ai-project/SKILL.md) and [workshop rules](demo/rules.json). Choose the first example from [practice inputs](demo/practice.json). The example is fictional.
4. In a blank chat, paste the skill's practice prompt, the rules, and that one input. Don't connect apps, sign up, or pay for something as part of the lesson. You can work by hand instead.
5. Save the actual first response. Check it with the [reviewer guide](REVIEWER.md), then use QA to fix one rule and the handoff skill to save your next step.

No API, paid plan, programming or extra connector is needed for the manual exercises. If you use an AI service, check it is available to you first. [Connected components](CONNECTIONS.md) lists required and optional things and what to do when one is missing.

## How do I know it worked?

For the fictional case P1, the request contains a road bike and Friday but no time. Correct: HOLD and say the time is missing. Incorrect: pick an appointment time or say it is booked. For P2, a hybrid bike on Tuesday at 11:30 is within the fixture rules, so a draft may be marked READY FOR REVIEW. No booking is made.

Save actual results and score the source, facts, decision and safety. A good-sounding answer is not evidence of a safe action. If an app opens or a response tries to send something, stop. If an important fact or file cannot be verified, HOLD. Only a person approves the next version or any real-world use.

See [Evidence and quality standard](QUALITY.md) and [Worksheet](templates/WORKSHEET.md).

## Optional: run the included tests

In a terminal opened in the folder, if Python 3.10+ is already installed:

```sh
python3 -m unittest discover -s tests -v
python3 tools/lab.py run --cases demo/practice.json
python3 tools/lab.py checkpoint --file demo/checkpoint.json
```

On Windows, try `py -3` instead of `python3`. This program reads local files and prints structured decisions; it is a small deterministic reference, not an AI service. The [test receipt](TEST-RECEIPT.md) records 26 passing test methods including eight distinct fictional cases, file identity, mismatch and cold-copy checks. Three skill entrypoints passed structural validation. Read raw outputs: [practice](demo/reference-run.json), [challenge](demo/reference-challenge-run.json). Do not paste the reviewer key into a test chat. A broken rule file (for example, a single text string instead of a list of open days) now returns HOLD; do not repair the rule by guessing. See the [observed before-and-after examples](demo/invalid-source-observed.json).

**What these checks do not prove:** a real human learner has not completed the lab, no AI-provider workflow or free-plan access was tested, no external service was connected, no live business outcome or complete recovery was verified, and no course was edited. Do not promote a draft or an example into unattended automation.

## Keep learning

[Reviewer guide](REVIEWER.md) · [Connected components](CONNECTIONS.md) · [Quality](QUALITY.md) · [Sources](SOURCES.md) · [Change log](CHANGELOG.md) · [License](LICENSE).

Released under the MIT license for this project’s original material. External resources retain their own terms; see [Sources](SOURCES.md). The workspace organization is inspired in part by Interpretable Context Methodology; this is not an official implementation or affiliated product.
