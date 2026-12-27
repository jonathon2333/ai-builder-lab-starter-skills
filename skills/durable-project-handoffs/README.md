# Durable Project Handoffs

**For:** A beginner who has done one small workflow and needs someone else (or their future self) to continue it.

**Why:** If work only lives in chat history, the next person may not find it. A good handoff tells them which file is current, which result really happened, where the evidence is, and what to do next.

## Try it

1. Open [the skill](SKILL.md). Copy [the worksheet](../../templates/WORKSHEET.md) into your private practice folder or onto paper.
2. Find the exact current skill and rules. Record the owner and version, what is permitted, last tested result, evidence file, and next safe action. Mark proposed and verified facts separately. Use the invented workshop only.
3. Open [the sample checkpoint](../../demo/checkpoint.json). It names the rules, practice inputs and actual reference output. A fresh reader should be able to find each one.
4. Ask a person (or a blank chat with only these files) to explain the current version, result, missing proof and next step. Save what they actually respond; never assume a check passed because you expected it to.
5. If a needed file is missing or differs from the saved version, return HOLD and name it. Keep the last working version. Do not overwrite a live project. Close with one next step and its owner.

**What you make:** A human-readable start/stop record with a known version, evidence, and a safe pickup point.

## Check and recover

Optional local verification, from the repository root:

```sh
python3 tools/lab.py checkpoint --file demo/checkpoint.json
python3 -m unittest discover -s tests -v
```

The reference checker returns REOPEN_VERIFIED only if the checkpoint's required files and hashes match, the fixed teaching rules have valid structure and scope, and the fictional case output agrees. The tests change and remove files in isolated temporary copies to verify that mismatches HOLD. This is file and reference-result readback, not proof of full restoration, a live connection, or a fresh human/AI test. See [test receipt](../../TEST-RECEIPT.md), [quality](../../QUALITY.md) and [connections](../../CONNECTIONS.md).

If Python or an app is not available, read the files yourself. Say exactly what you checked and what remains unverified. A person must approve real use or any new version.

A newly calculated checksum alone cannot make a broken rule valid. A matching saved reference output must still HOLD if the teaching rule structure is invalid. The checker does not authenticate the owner or prove that a model actually used the rules.
