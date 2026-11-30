# Apps with an LLM or an agent

For code where a model takes part in a decision that matters: chat with tools, retrieval, memory, agents, MCP.

Prompt injection alone is not a finding. The finding is the code that gives authority to text: the place where model output, a retrieved document, a tool description, or a memory entry is trusted.

- **Authorize before you retrieve.** Filter by tenant and permissions in the query itself and in every cache key. A filter applied after retrieval, or asked of the model, is not a control.
- **Each tool validates its arguments and authorizes on the server,** as if a stranger had called it. The model is not a trusted caller.
- **A tool runs with the authority of the user who asked,** not with a broad service credential.
- **An action with effects outside the conversation** (send, pay, delete, publish) is bound to what the user approved: the same target, the same amount, the same content.
- **Model output is untrusted input** to whatever renders or runs it: HTML, SQL, a shell, a URL fetcher.
- **Memory is written with its origin and its tenant.** Something read from a web page does not become an instruction for a later session.
- **A guardrail prompt is not a boundary.** Count only deterministic checks, isolation, and limited credentials.
- **Limit what a loop can spend:** steps, tokens, tool calls, and money.

State the attacker, whose session is affected, the identity the action runs as, the exact action, and the observable impact.

For the full list of classes, read `../guides/attack-classes/AI-AND-LLM.md`. For the OWASP lists, read `owasp-reference.md`.

---
Written for mstack.
