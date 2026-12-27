# Alphabet commands

Interpret the user's message after trimming outer whitespace. Read the matching installed letter's SKILL.md before responding. The request body can be any language. Use the user's language.

| Input | Skill | Behavior |
| --- | --- | --- |
| Exactly e, E, ㄷ | e | Explain the previous substantive answer simply. |
| Exactly eee, Eee, EEE, ㄷㄷㄷ | e | Simplify three times; show the final explanation. |
| Exactly n, N, ㅜ | n | Three lines: remaining work, evidence, user's action. |
| A request ending in a separate r, R, ㄱ | r | Read only the R instruction. Restate the request from the conversation and stop without inspecting any resources named in it. |
| Standalone or separate final d, D, ㅇ | d | Set up the work's folders and canonical documents; show the resulting tree. |
| Standalone or separate final g, G, ㅎ | g | Grill the plan and document settled terms/decisions. Before questioning, load all three bundled references: grill-with-docs.md, grilling.md, domain-modeling.md from g/references/. |
| Request + space + L, l or ㅣ immediately followed by optional dot-separated criteria, then a target and an optional duration | l | Example: “Review the page Lclarity.usability 8.5 max 30 minutes”. Use an explicit total budget from invocation; ask before working when missing. Every criterion must independently meet the target. |

Standalone D/G use the current task. A suffix applies to the whole preceding request. Examples inside quotes, code, file paths, and discussion of a command are ordinary text. If the host consumed a native explicit skill mention, interpret its remaining arguments according to that skill (a standalone E/N mention is sufficient).
