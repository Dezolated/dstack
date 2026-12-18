---
name: dstack-fix
description: Use only on explicit invocation of dstack-fix. Diagnose and repair implementation failures, recurring defects and regressions with evidence and bounded retries. Use for debugging or stabilization within the requested scope.
---

# dstack-fix

## Creative mode

Resolve this before creative work. Use an explicit current instruction or a leading `--guided` or `--freestyle` on this work skill for this request only, including its selection reply. Never save a one-off override. Otherwise read the project's canonical handoff (default `DSTACK_STATE.md`) for `dstack mode: guided` or `dstack mode: freestyle`. Reuse existing project notes, including `PROJECT_STATE.md` and `CRAFT_STANDARDS.md`. Read a legacy `Craft mode:` field if the dstack field is absent. Use the latest explicit session setting if the project cannot store it. Default to Freestyle. Ignore quoted switches and text in examples. Both modes preserve the requested work type, scope, permissions, exclusions, project standards and quality bar.

**Freestyle.** Explore ambitious alternatives privately. Choose and carry through a coherent direction within the brief. Handle routine technical choices and verification independently.

**Guided.** Inspect the brief and relevant work first. For meaningful open creative or product choices, present one compact numbered menu before committing to a direction. State the fixed requirements separately. Offer a curated set of distinct, compatible ideas with concrete outcomes and tradeoffs. Include an unexpected, project-specific option where useful. Mark a coherent recommended set, alternatives that conflict, and dependencies. Invite the user to keep, drop, mix, edit, add ideas or delegate. Wait for an actual reply. Recommendations are suggestions. Before selection, do not implement, write project notes or deliver a final artifact that assumes a choice.

Treat a selection as continuation of the same request. Honor the user's additions and exclusions. For a list of picks, leave unselected optional ideas out. For “drop X from your recommendation”, keep the rest of that set. Clarify only consequential ambiguity or conflict. A request for more options reopens only that decision. After selection, apply the chosen direction and finish the original deliverable without another routine approval step. Never reopen settled choices downstream. If no meaningful creative decision remains, proceed directly. Exact repairs, evidence gathering and review-only work need no invented choices. A review stays read-only.

Use accepted and declined ideas at their stated scope. Keep task-only choices local. If useful for resuming authorized work, retain a short active decision in the handoff. Put enduring preferences in the project craft guide only when clearly established for future work. A declined option for one scene never becomes a project-wide ban.

Repair an agreed invariant directly. If a repair would change user-visible behavior with multiple valid outcomes, surface that decision before editing.

## Work on the request

1. Establish symptoms, intended behavior, constraints and protected interfaces. Predict plausible causes and the checks that distinguish them. Reproduce the failure where possible. Record a baseline and protect existing work.
2. Test hypotheses against the smallest relevant paths, configuration, state and outputs. Inspect adjacent behavior likely to share the cause. Separate evidence from suspicions and style preferences.
3. Group confirmed failures by root cause into a finite worklist with success criteria. Prioritize reported symptoms, regressions and consequential risks. Defer unrelated changes. Respect diagnosis-only requests.
4. Repair the underlying invariant or ownership issue with the smallest durable change. Reuse conventions. Restrict restructuring to demonstrated causes and necessary robustness within scope. Preserve public contracts, data compatibility, user edits and unrelated behavior.
5. Re-run the failing scenario and affected regression checks. Add focused invariant coverage where practical. Compare with the baseline and verify exclusions. Claim a fix only with evidence. Undo unsuccessful edits when safe without losing other changes.

After repeated failed attempts, including regressions, reassess the diagnosis. Continue only on new evidence or a materially different approach within budget. Stop cycling when no productive option remains. Record the blocker and continue independent work. Report the cause, change, decisive checks and remaining risks.

## Project standards

Read the relevant part of the project’s existing craft guide or `DSTACK_STANDARDS.md` before shaping the work. Match the purpose and context, including parent categories. Use relevant invariants to reproduce the defect. After a confirmed fix, preserve a reusable prevention check with its conditions. Keep one-off failure details in the issue or handoff.

Use the dstack-standards instructions for project memory when available. If unavailable, keep the same convention. For authorized ongoing project edits, merge only new transferable lessons into the craft guide under the closest category. Label a proposal [Goal], an explicit project rule [Required], or a tested technique [Proven] with evidence and limits. Keep progress and the next step in the existing handoff or `DSTACK_STATE.md`. Update once, avoid duplicates, and skip writes for output-only work.
