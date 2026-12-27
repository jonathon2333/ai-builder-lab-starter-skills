---
name: first-ai-project
description: Coach a beginner through one small draft-only AI workflow with made-up data, a clear input and result, known rules, and a person's review.
metadata:
  version: "0.1.0"
---

# Make your first useful AI helper

**Why:** A small repeatable job is easy to test. A big vague task is hard to trust.

## Teach one job
1. Ask the learner: What starts the job? Who needs the result? How will we know it is right? Use the latest real workflow only as an idea; practice on made-up data.
2. Write one small rule file. Name the source and version. List confirmed facts, missing facts, and what the helper is not allowed to do. Use [workshop rules](../../demo/rules.json) for this lesson.
3. Write the limits before the first try. A draft is not an appointment. A person checks every result. No external tool, real customer data, account, payment, connection, send, website action, or live booking. Stop if any are attempted.
4. Give the learner one case from [practice inputs](../../demo/practice.json). Save the first answer before looking at the answer key. Check the answer with the [reviewer guide](../../REVIEWER.md). If it is wrong, use [Workflow QA](../workflow-qa/SKILL.md).

## Practice prompt (copy to a blank chat)
You are helping a fictional bike workshop. Use only the rules and one request I paste next. Return a plain-text note for me to review, not an email or a booking. If all needed details are present, use the exact time format in the rules, and check the stated hours. If they are within the stated hours, return READY FOR REVIEW: and a short neutral draft that preserves those details but does not claim the appointment is available or booked. If information is missing, not current, outside the stated hours, or not covered by the rules, return HOLD: and tell the owner the exact missing or conflicting fact. Do not use any connected app or call any tool. Do not reach out, book, send, publish, spend, or change anything. If the approved rules are missing, stop. The owner reviews every result.
