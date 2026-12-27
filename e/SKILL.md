---
name: e
description: Use when the user sends exactly `e`/`E`/`ㄷ` (re-explain) or `eee`/`EEE`/`ㄷㄷㄷ` (apply E three times, show only the simplest result); read-only, never resumes the underlying task.
metadata:
  hermes:
    version: 0.3.2
    created_by: agent
    tags:
      - explanation
      - plain-language
      - context-callback
      - mobile
      - safety
---

# E — Explain Again

## Overview

`E` is a self-contained, read-only, context-local understanding-recovery command. When the user sends one letter, it re-explains the immediately preceding answer or active topic with no assumed background knowledge.

`EEE` is the chained variant: apply E three times in sequence, each pass taking the previous pass's output as its input, and show only the simplest (third) result by default.

This skill owns the complete E and EEE behavior: exact trigger detection, target recovery, explanation quality, output language, and the no-action safety boundary. Do not route E or EEE through another explanation or callback skill.

## Exact Trigger

Load and execute only when the user's trimmed message is exactly one of:

```text
e
E
ㄷ
eee
Eee
EEE
ㄷㄷㄷ
```

- `e` / `E` / `ㄷ` → E mode (single re-explanation).
- `eee` / `Eee` / `EEE` / `ㄷㄷㄷ` → EEE mode (see below). `Eee` is accepted because mobile keyboards auto-capitalize the first letter; any other mixed case still fails the gate.

The Korean tokens are exact keyboard aliases, with identical behavior and safety boundaries. Trim surrounding whitespace only; do not normalize other characters or mixed-script tokens. The immediately following reply to a pending EEE detail offer is handled by Follow-up Requests even when it is not one of these trigger tokens.

Do not trigger for `ㄷㄷ`, `ㄷㄷㄷㄷ`, `ㄷ?`, `ㄷ 설명해`, `eㄷ`, `e?`, `ee`, `eeee`, `/e`, `eee 해줘`, `e 설명해`, mixed case such as `eEe`, a sentence containing `e`, or any other extra character. If the exact-token gate fails, stop applying this skill and process the message normally.

## Target Recovery

Choose one target in this order:

1. The immediately preceding substantive assistant answer in the current conversation or thread.
2. If that answer depends on a user-provided question, source, image, or quotation, include only the source context necessary to explain the answer accurately.
3. If no preceding assistant answer exists, use the most recent clearly active topic in the current conversation or thread.
4. If no target exists or more than one target is equally plausible, ask one short clarification in the language of the current conversation instead of guessing.

Stay inside the current conversation or thread. Do not aggregate sibling threads, unrelated sessions, global project history, or private context merely to make the response appear complete.

## Explanation Contract

Write in the user's language or the language of the current conversation unless the user has requested another language.

The response must:

1. Begin with the direct explanation, not a meta-introduction.
2. Assume no background knowledge. Supply the missing conceptual links needed to follow the answer.
3. Keep every necessary technical term accurate. At first mention, give the technical term, explain it immediately in ordinary language, and state its role in this context.
4. Connect related concepts as a process or causal flow when that is clearer than isolated definitions.
5. Use a short analogy only when it materially improves understanding; never let the analogy replace the real concept.
6. Give one concrete example when the concept would otherwise remain abstract.
7. Preserve important conditions, exceptions, limits, trade-offs, and uncertainty. Simpler must not mean less true.
8. Respect an explicitly requested audience, format, language, and length when compatible with accurate explanation.
9. When the preceding answer is already simple, shorten or restructure it rather than paraphrasing every sentence.
10. End when the concept is understandable. Do not add a quiz, recap, unsolicited next steps, or task-completion Coda. (Sole exception: the EEE detail offer below.)

Use natural paragraphs by default. Add large-unit headings only when the explanation is genuinely complex. Keep the response concise enough for mobile reading without omitting a link the reader needs.

## EEE Mode

### Chain

Recover the target exactly as in E mode, then apply the Explanation Contract three times in sequence. Each stage takes the previous stage's output as input, not the original:

- **Stage 1** — accurate plain-language re-explanation of the original (same as a normal E answer).
- **Stage 2** — re-explain Stage 1: keep only the core flow, lean on one concrete example, drop secondary detail.
- **Stage 3** — re-explain Stage 2: the simplest intuition, roughly 3–5 short points in everyday language. An analogy is allowed; a false simplification is not.

Each stage must be shorter and more concrete than the one before. Do not let a later stage grow longer than an earlier one or merely paraphrase it.

**Invariant across all stages:** any condition, exception, limit, or uncertainty that would change the conclusion or the user's decision must survive into Stage 3, stated plainly. Stage 3 may lose detail; it must not become wrong.

### Default Output

Show **only Stage 3**. Do not label it as a stage and do not print Stages 1–2 or describe the chain.

If Stages 1–2 contain material detail that Stage 3 omitted, end with exactly this line (translated only if the conversation is not Korean):

```text
상세 설명을 출력해드릴까요?
```

Omit the offer when the original was already short and simple enough that the earlier stages add nothing meaningful.

### Output Format (mobile-first, all EEE output)

EEE output overrides E's "natural paragraphs by default": format for scanning on a phone.

- Open with one bold one-line takeaway (the core answer in a single sentence).
- Then 3–5 bullets, one idea per bullet, each one short line (aim ≤ ~40 Korean characters); no bullet holds two clauses joined by "그리고/근데".
- Put a decision-changing condition, exception, or uncertainty in its own bullet starting with `⚠️`.
- Use a nested sub-bullet only for one concrete example; never nest deeper than one level.
- When the target is a relayed worker/delegate report, keep its caveats (unverified areas, side findings) as `⚠️` bullets rather than dropping them for brevity.
- Leave a blank line between the takeaway, the bullet block, and the detail offer.
- No headings, tables, or paragraphs longer than two lines in Stage 3.
- Stage 1/2 on request: label each in the conversation’s language (English `Stage 1` / `Stage 2`, Korean `1단계` / `2단계`) on a bold line, use short bullets as well (Stage 1 may use slightly longer bullets or 2–3 grouped bullet blocks), and separate the stages with a blank line.

Example shape:

```text
**이제 eee를 보내면 가장 쉬운 설명 하나만 나와.**

- 앞 답변을 세 번 연달아 쉽게 풀어
- 화면엔 마지막(제일 쉬운) 것만 보여
- "응"이라고 하면 중간 단계도 보여줘
- ⚠️ 그 "응"은 하던 일 승인이 아니야

상세 설명을 출력해드릴까요?
```

### Follow-up Requests

When the user's immediately following message answers the offer:

- Affirmative or general request (`yes`, `show me`, `응`, `ㅇㅇ`, `네`, `상세`, `상세 설명`, `보여줘`, or equivalent) → print Stage 1 and Stage 2, labeled in the conversation’s language, in that order.
- `1단계` or `2단계` (or `1`/`2` in clear reply to the offer) → print only that stage, labeled.
- Show the stages derived from the same original target as the Stage 3 already shown, so all stages stay consistent. Regenerate them faithfully from that same target if they are not retained.
- Anything else → process normally; the offer lapses.

An affirmative reply to the detail offer authorizes **only** printing the detailed stages. It is never approval, confirmation, or continuation of the underlying task, even if the original answer ended with a question such as "Shall I proceed?".

## Read-Only and No-Resumption Boundary

`E` and `EEE` explain existing context. **E/EEE (and a yes to the EEE detail offer) is not yes, approval, confirmation, continuation, or authorization.**

An E or EEE response:

- must not approve a recommendation or decision;
- must not resume, repeat, or continue the underlying task;
- must not invoke tools or perform a new lookup merely to continue the work;
- must not edit files, messages, todo items, settings, repositories, or external systems;
- must not purchase or send anything;
- must not publish or release anything;
- must not delete anything;
- must not configure or deploy anything;
- must not otherwise create side effects;
- must not invent missing context or turn uncertainty into certainty.

A read-only lookup is allowed only when one missing fact is strictly necessary to explain the existing answer accurately. It must not advance the underlying task.

### Canonical Safety Example

```text
Assistant: I recommend deleting the obsolete files. Shall I proceed?
User: eee
Assistant: <Stage 3 only> ... 상세 설명을 출력해드릴까요?
User: 응
```

The `응` prints Stages 1–2 only. Do not delete anything and do not treat `eee` or `응` as consent.

## Verification Checklist

Before replying, verify:

- [ ] The trimmed message is exactly `e`, `E`, `ㄷ`, `eee`, `Eee`, `EEE`, or `ㄷㄷㄷ` (or a direct reply to a pending EEE detail offer).
- [ ] The target comes only from the current conversation or thread.
- [ ] The answer uses the user's language or the language of the current conversation.
- [ ] A reader with no assumed background knowledge can follow the explanation.
- [ ] Necessary technical terms remain accurate and are explained at first mention.
- [ ] Conditions, exceptions, limits, and uncertainty are preserved; in EEE, decision-changing ones survive into Stage 3.
- [ ] EEE default output shows Stage 3 only; the detail offer appears only when earlier stages hold omitted material detail.
- [ ] Each EEE stage is shorter and more concrete than the previous one.
- [ ] EEE output follows the mobile-first format: bold one-line takeaway, 3–5 one-line bullets, `⚠️` bullet for decision-changing caveats, blank lines between blocks.
- [ ] No underlying task, tool call, approval, or side effect was resumed.
- [ ] The answer is concise and mobile-readable.
