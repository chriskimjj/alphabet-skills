---
name: l
description: Complete a task and revise it until every criterion meets its target or the wall-clock budget expires. Trigger on a suffix such as Lclarity.tone 8.5 max 10 minutes or L명확성.말투 8.5 최대 10분. Ask for a missing budget.
---

# L — Time-bounded independent review

## Invocation and deadline

Capture the invocation time immediately from the message timestamp if available, otherwise read the host clock as the first action. Retain that timestamp across clarifications, waits and session handoffs. Parse a nonempty task, whitespace, then `L`, `l` or `ㅣ`, optional dot-separated criterion names, a target from 0 through 10 inclusive, and an explicit positive time budget (e.g. `max 2h`, `max 30 minutes`, `최대 2시간`, `최대 30분`, `최대 1시간 30분`). Honor an equally clear explicit maximum in the request body. For `l 9 최대 2시간`, derive criteria from the task's acceptance conditions. Ignore literal references in code, paths, quotations or examples.

If a limit is missing, ask how much total time the user allows, before starting work or reviewers. Clarify malformed criteria, conflicting budgets or an invalid target in the same exchange. Compute one absolute deadline from the original invocation, not from the first review or from the user's clarification. State the criteria, target and deadline briefly. The clock covers initial work, checks, every review, revision and wait.

## Work and review

1. Complete the requested task within scope. Evaluate one identifiable revision at a time. Preserve access to the last evaluated revision while making changes when possible.
2. Use three independent reviewers by default, or the number the user specifies. Give each the same revision, request and criteria. Collect a 0–10 score per criterion with concrete evidence and a correctable issue when relevant. Keep reviewers blind to one another and previous scores. Batch if necessary. Report a blocker if genuine independent review is unavailable.
3. Accept only a complete panel of in-range scores on the same revision. For **each criterion separately**, average that column across reviewers. Compare the unrounded value to the target. Every column must reach the target and required functional checks must pass. For target 8.5, means of 10 and 7 require revision.
4. Address the below-target criteria and failed checks. Recheck and rescore **all** criteria on the new revision. Continue while time remains; there is no default round cap. Finish early on success, a user stop, or a concrete blocker.

## Enforce the budget

Use the host clock before and after each operation or batch. Give workers the same absolute deadline. Bound tool timeouts, waits and polling by remaining time, and keep work cancellable. Split or defer operations that cannot safely finish or be stopped in time. Stop pending reviews and ongoing work at expiry; do not extend the budget to complete a round. After interruption or resume, recover the original deadline and recheck the clock before continuing.

Report elapsed time, exit reason, target, and the last fully evaluated revision with its per-criterion means and gaps. Identify any newer unfinished revision or incomplete review as unevaluated; if there was no complete evaluation, say so. A late result cannot turn a timeout into a pass.
