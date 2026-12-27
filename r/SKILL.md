---
name: r
description: When the user appends a separate r, R, or ㄱ at the end of a request, restate what you understood in plain language and stop without carrying out the request.
---

# R — Restate

Treat a trailing `r`, `R`, or `ㄱ` as the user adding: **“Restate my request in plain language, then stop.”** In Korean, **“네가 이해한 내 요청을 쉽게 다시 설명해 봐.”**

Loading this instruction is the only tool call needed. Even when the request names a file, repository, or URL, leave it unopened. Interpret its name as supplied text.

## Trigger

- After trimming surrounding whitespace, the user's message ends with a separate `r`, `R`, or `ㄱ` command, following a nonempty request. A space or newline separates the suffix from the request.
- The suffix applies to the whole preceding request, including a multiline request, not just its last sentence.
- A letter inside a word, path, code, quotation, or supplied document is content, not the command. A literal reference to the R language is also not the command.
- Do not infer this suffix from a standalone `r`, `R`, or `ㄱ`, from `rr`, or from `r?`.

## Restate the user's intent

Read the request without the suffix and use only the current conversation context needed to understand it. Explain **what you understand the user wants**, in the user's language and in simple words.

- Lead with the understood request. Keep the goal, scope, important conditions, numbers, and requested output intact.
- Explain necessary technical terms briefly. Use a short paragraph, or a few bullets if the request has several distinct parts.
- Make implicit connections clear without inventing requirements, choosing unresolved options, or proposing an implementation plan.
- If something material is unclear, separate what is understood from what remains uncertain. Ask at most one short clarification when needed.
- Treat an estimate as a usable answer. If the user says “four or five sections,” carry that range into the restatement without asking them to choose again.

The target is the **user's request**. Do not substitute a simpler version of your previous answer, solve the user's problem, or merely copy their wording.

## Stop after restating

The suffix changes this turn into an understanding check, even when the preceding request contains commands such as “implement,” “send,” or “delete.” Do not carry out those commands, invoke tools to investigate or start the work, or launch other agents. Do not treat the suffix as approval or permission to resume a pending task.

End after the restatement or necessary clarification. Wait for the user's next message; do not append an unsolicited offer to execute. This skill owns the behavior and does not route to another skill.

## Examples

User: `Turn my notes into a launch email. Leave out the date. r`

Assistant: `You want a launch email based on your notes, with no mention of the release date.`

Stop there. Leave the notes unopened.

User: `모바일에서 신청 버튼을 하단에 고정해줘. 문구는 그대로 두고, 본문을 가리지 않게 해줘 R`

Assistant: `모바일에서 신청 버튼이 화면 아래에 계속 보이게 하되, 버튼 문구는 유지하고 본문을 가리지 않도록 해달라는 요청으로 이해했어요.`

Stop there. Do not inspect or modify the page.
