---
name: d
description: Build the project directory and sources of truth for the active request when the user sends d, D, or ㅇ alone or as a separate final token.
---

# D — Set up the work

A standalone command selects the current task in this conversation. A trailing command selects the entire preceding request. Ignore literal letters in quotations, code, paths and examples. If there is no identifiable task, ask which work to set up. Honor an explicit request for a preview.

## Choose the home

Read the project's placement rules and look for the existing owner of this work. Check its entry document, conventions and relevant canonical files. Prefer a suitable workstream under that project. If two plausible homes would make different files authoritative and the evidence cannot choose between them, ask that one question before writing. When the home is clear, proceed with setup.

## Build a usable structure in one pass

Identify what goes in, what the user will do repeatedly, and what comes out. Create the needed folders and canonical documents together. Fill them with the user's actual objective, quantities, constraints and known decisions. Use prompts or fields for future observations, clearly distinguish drafts, and leave results unclaimed. The request supplies context for setup; stop after setup unless separately asked to perform the work.

Use the local equivalents of these document roles. Pick only those that serve this task:

| Role | Suggested contents |
| --- | --- |
| README | How to start, where each kind of information lives, links to the working documents |
| CONTEXT | Purpose, scope, vocabulary, constraints |
| PLAN | Goal, deliverables, work sequence, observable completion criteria |
| STATUS | Completed work and evidence, current state, blockers, next action |
| DECISIONS | Accepted decision, date, reason; use existing ADRs where applicable |

Choose workflow-specific files as well. For five customer interviews yielding three improvements, a usable first pass might include a filled plan, draft common questions, an interview record template and a findings document structured around improvement, supporting interview and priority. Link an existing question bank when it owns the questions. Never invent interviews or conclusions to fill the structure.

Give each kind of information one authoritative home. Preserve existing content and naming, link shared sources, and add only missing material. A repeated invocation or interrupted setup should converge on the same structure. Check current contents before each update.

Read back the resulting documents and verify links resolve. Show a compact tree with each file's role and whether it was created, updated or reused. End with the first file to open and the first concrete action.
