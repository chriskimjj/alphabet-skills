---
name: g
description: Invoke Matt Pocock's grill-with-docs workflow for the current plan with standalone g, G, or ㅎ, or for a request ending with that separate token.
---

# G — Grill with docs

A standalone command selects the active plan in this conversation. A suffix selects the entire preceding request. Ignore literal examples, quotations, paths and code. If no plan is identifiable, ask which plan to discuss.

Run [grill-with-docs](references/grill-with-docs.md). Resolve its two Skill calls by reading and following both bundled instructions in this invocation: [grilling](references/grilling.md) and [domain-modeling](references/domain-modeling.md). Resolve their format links relative to the bundled file. When independent fact-finding tools are unavailable, inspect the sources directly and report that limitation. Use the project's actual documentation root. If no project is attached, continue the interview in chat and establish the destination before writing.

The bundled instructions and formats are from [Matt Pocock's skills at 6634aff](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills), distributed under the [MIT license](references/LICENSE).
