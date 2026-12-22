# Independent review

Only on explicit request. For a high-risk change, propose it in one line and go on. Finish your own check first.

**The reviewer gets** the request in the user's words, the diff or the branch with its base, how to run the checks, and what is out of scope.

**The reviewer does not get** the conversation, your summary, your reasoning, or the defect you suspect. A reviewer handed a hypothesis tends to return it confirmed.

Ask for three lists: defects, each with an input, a wrong result, and a file and line; what the request asked for and the diff does not do; what the diff does and nobody asked for. The reviewer reads and runs checks. It does not edit.

A different model gives a more independent read. The diff then leaves for another provider, so that choice is the user's. With no second agent, write the brief to a file outside the repo for the user to paste into a new session.

A finding is a claim: reproduce it before you act. Report which findings held, which did not and why, and who reviewed. One round. If the fixes need another look, show only their diff.

---
Written for mstack.
