# A second review with fresh context

The agent that wrote a change reads it with the assumptions that produced it. A reviewer that sees only the request and the diff does not have them, and catches what the author already accepted. This module is the procedure for that review. It comes after your own check in `closing.md`, never in its place.

## When

- The user asks for it ("have another agent review this", "get a second opinion on the diff"): do it.
- Nobody asked and the change is high risk: propose it in one line and go on without it. High risk means authentication or permissions, money, a data migration or a deletion, a published contract, or concurrency. For example: "This changes the permission check. A fresh-context review would be worth it; say so and I will run one."
- Never start a second agent on your own, and never for a small edit.

## The brief

The reviewer gets:

- the request, in the user's own words;
- the diff, or the branch and its base;
- how to run the checks;
- what is out of scope.

The reviewer does not get the conversation, your summary of what you did, your reasoning, or your belief that it works. Do not name the defect you suspect: a reviewer handed a hypothesis tends to return it confirmed.

Ask for three lists:

1. Defects, each with a concrete case: this input or this situation leads to this wrong result, at this file and line.
2. What the request asked for and the diff does not do.
3. What the diff does and the request did not ask for.

The reviewer reads and runs checks. It does not edit.

A different model gives a more independent read than the same model a second time. Use one when the user has it and asks for it. The diff leaves the machine when another provider reads it, so that choice is the user's.

## When no second agent is available

Write the brief to a file outside the repo and tell the user where it is. They open a new session, or another tool, and paste it. The contents are the same.

## Using the result

- A finding is a claim. Reproduce each one before you act on it. Reviewers invent defects too.
- Fix what you confirmed. For each finding you reject, give the evidence.
- Report who reviewed (which model, and what it was shown), which findings held, which did not, and what was not reviewed.
- One round. When the fixes are large enough to need another look, show the reviewer only the diff of the fixes.

---
Written for mstack.
