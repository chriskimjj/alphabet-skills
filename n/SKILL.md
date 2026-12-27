---
name: "n"
description: On n, N, or ㅜ alone, report work left, drift, and user action.
metadata:
  hermes:
    version: 1.2.0
    created_by: agent
    tags: [status, remaining-work, next-action, goal-alignment, drift-detection, ssot, context-callback, mobile]
    category: productivity
---

# N — What Remains

## Overview

`N` is a self-contained, read-only status and goal-alignment callback for the current work directory and its session or thread. It answers this request in the user's language.

> Check the project’s goal, decisions and plan. Tell me what remains, what proves it and what I need to do. If we’re off track, start with the smallest course correction.

> 현재 작업 디렉터리의 정본 목적, ADR, 결정, 계획을 먼저 확인해. 그것을 기준으로 남은 일과 짧은 근거, 사용자가 해야 할 일을 알려줘. 세션의 목적이나 실행이 본목적에서 벌어졌다면 가장 작은 재조준점을 먼저 상기해.

This skill owns the complete N behavior. Do not route N through another callback skill.

## Exact Trigger

Load and execute only when the user's trimmed message is exactly:

```text
n
N
ㅜ
```

Leading or trailing whitespace is allowed. Do not trigger for `/n`, `nn`, `n?`, `n 알려줘`, a sentence containing `n`, or any other extra character. If the exact-token gate fails, stop applying this skill and process the message normally.

## Directory-First Grounding

Resolve the directory that owns the current work in this order:

1. an explicit task or project path recorded in the current session;
2. the current active task, todo, or project binding;
3. a project-specific session working directory;
4. the nearest ancestor that clearly owns that one project.

Do not treat a generic multi-project workspace root as the current project's directory and do not scan its sibling projects. If only such a root is available, treat the directory as unattached, fall back to the current session, and say that no project binding was available.

Before any final answer, perform a bounded read-only grounding round:

- probe the active task, todo, or project binding when that facility is available;
- use `terminal` with `pwd` or an equivalent read-only tool to recover the actual session working directory;
- if those sources disagree, prefer an explicit current-session binding and mention the uncertainty rather than silently choosing a broad workspace;
- never claim that no project is connected until these probes were attempted, unless the current surface exposes no read-only task or file tools.

After resolving one exact directory, inventory canonical candidates only inside it. Prefer `rg --files` through `terminal`, or an equivalently path-bounded `search_files` call, then read the relevant current files with `read_file` or another read-only file tool. Never aim discovery at a generic workspace root merely because it contains the project.

When a work directory is attached and file access is available, inspect its current sources before answering. Use bounded read-only file discovery and reading in this order:

1. An explicitly named source of truth for the directory's purpose and boundaries.
2. Current root purpose or specification documents such as `CONTEXT.md`, `PROJECT.md`, `CHARTER.md`, `PRD.md`, or `SPEC.md`; use `README.md` only when it actually defines the project purpose.
3. Accepted ADRs and current decision records such as `docs/adr/`, `adr/`, `ADR*`, or `DECISIONS.md`.
4. Current execution sources such as `PLAN.md`, `STATUS.md`, `NEXT.md`, or the active task list.
5. The current session's stated objective, commitments, latest actions, tool results, and verification evidence.

`AGENTS.md` and equivalent instruction files constrain operation but do not replace the project's purpose. Do not treat archives, snapshots, superseded plans, rejected or deprecated ADRs, or every matching filename as current authority. A plan cannot silently override the canonical purpose or an accepted decision.

If no work directory or credible canonical source can be recovered, fall back to the current session and state that evidence limit briefly. On repeated `n`, reread facts that may have changed and reassess the underlying work; do not treat the previous N reply as new work.

When another session shares this project and its handoff is available, check it before reporting work as pending. If confirmed progress supersedes the status file, identify the stale entry.

## Alignment and Remaining Work

Compare three layers before deciding what remains:

1. **Directory purpose:** the canonical outcome, scope, and accepted constraints.
2. **Session purpose:** the outcome this session says it is pursuing.
3. **Execution:** what the latest actions and artifacts are actually advancing.

Treat the work as drifted when the session or execution contradicts the canonical purpose, bypasses an accepted decision, follows a stale or superseded plan, or spends effort outside the approved scope without a clear link back to the goal. A merely different implementation detail is not drift when it still satisfies the same purpose and decisions.

When drift exists or the link is unclear:

- put the smallest course correction or source-of-truth reconciliation first in `남은 일`;
- use `근거` to name the canonical source and the concrete mismatch in the user’s language;
- use `내가 할 일` only when the mismatch needs a real user decision, approval, missing input, credential entry, or physical action;
- if the agent can return to the existing approved direction without user input, write `없음` for the user's action.

Do not silently discard a newer explicit user-approved pivot just because the files are older. Report the mismatch: the directory sources may need reconciliation. If no pivot was approved, re-aim toward the current canonical purpose.

When the work is aligned, derive remaining work from unmet canonical acceptance conditions and the current approved plan before using session commitments. Include only required work that is unfinished, blocked, waiting, or unverified. Ignore optional improvements, speculative follow-ups, and unrelated backlog items.

## Read-Only Boundary

N reports status only. It is not approval, confirmation, continuation, or authorization. Bounded read-only file search and reading are allowed only to recover current directory truth. Do not resume implementation, edit anything, update the sources of truth, or create side effects. A later user message is a separate instruction.

## Output Contract

Reply in the user’s language using exactly three non-empty lines. Translate the labels and “none” naturally. In English use “Remaining”, “Evidence”, and “Your action”. In Korean use:

```text
남은 일: <필수로 남은 일 한 문장 또는 없음>
근거: <상태를 뒷받침하는 사실 한 문장>
내가 할 일: <사용자만 할 수 있는 다음 행동 한 문장 또는 없음>
```

Use plain, easy words. Keep each line as short as accuracy allows. Do not add Markdown bullets, a heading, greeting, explanation, recommendation, or closing sentence.

## Verification Checklist

- [ ] The trimmed message is exactly `n`, `N`, or `ㅜ`.
- [ ] The correct work directory and current canonical sources were checked when available.
- [ ] Directory purpose, session purpose, and actual execution were compared.
- [ ] Any drift or stale-source mismatch is explicit and the smallest course correction comes first.
- [ ] Remaining work comes from unmet canonical outcomes and approved plans, not optional or speculative work.
- [ ] Evidence names a concrete source or states the evidence limit.
- [ ] `내가 할 일` contains only a real user-only dependency.
- [ ] The answer has exactly three short lines in the user’s language.
- [ ] No implementation, approval, edit, or side effect was resumed.
