# Domain model

For building and sharpening the project's vocabulary while you design, and for recording the decisions that a later reader would otherwise undo.

## While you talk through a design

- **Challenge against the glossary.** When the user uses a term in a way that conflicts with `GLOSSARY.md`, say so at once: "The glossary defines cancellation as X, and you seem to mean Y. Which is it?"
- **Sharpen vague words.** When a term is overloaded, propose one canonical word: "By account, do you mean the Customer or the User?"
- **Test with scenarios.** Invent concrete cases at the edges and make the user say which concept each belongs to.
- **Check the code.** When the user states how something works, read the code. If they disagree, say it: "The code cancels whole Orders, and you just said partial cancellation exists. Which is right?"

## The glossary

When a term is settled, write it down then, not at the end. One `GLOSSARY.md` at the repo root for most repos; create it when the first term is resolved.

```md
**Order**:
A request by a **Customer** for goods, fixed at checkout.
_Avoid_: Purchase, transaction
```

- Pick one word per concept and list the others under `_Avoid_`.
- One or two sentences. Say what it is, not what it does.
- Only terms specific to this project. No general programming concepts.
- No implementation details. It is a glossary, not a spec.

A repo with several contexts has a `GLOSSARY-MAP.md` at the root that lists each context, where its glossary lives, and how the contexts relate.

## Decision records

Offer one only when all three are true:

1. it is hard to reverse;
2. a future reader would be surprised without the context;
3. there were real alternatives, and one was chosen for a reason.

If any is missing, skip it. Good candidates: the architectural shape, how contexts integrate, a technology with lock-in, who owns which data, a deliberate deviation from the obvious path, a constraint the code does not show, and a rejected alternative that someone will propose again.

A record can be one paragraph: the context, what was decided, and why. Put it in `docs/adr/NNNN-slug.md`, numbered after the highest existing one. Add a status, the options considered, or the consequences only when they help.

Write to the glossary and the decision folder when the user is working on the model with you. In any other task, propose the entry and let them decide.

---
Adapted from `domain-modeling` (mattpocock/skills, MIT), with its two format files folded in. See `../THIRD_PARTY.md`.
