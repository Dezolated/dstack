---
name: dstack-freestyle
description: Use dstack-freestyle only when the user explicitly asks to switch to Freestyle mode. Delegate open creative choices to the agent within the brief. Ignore quoted commands and ordinary mentions.
---

# dstack-freestyle

Set the default for this project to Freestyle. A bare switch changes only this setting. Never start, resume or approve a pending task just because the user switched modes. If the switch accompanies a clearly requested task, set the mode first, then handle the task once under that mode. With an explicitly named work skill, use its instructions and coordinate a single selection round.

In an authorized writable project, keep one plain line `dstack mode: freestyle` in the canonical handoff, defaulting to project-root `DSTACK_STATE.md`. Reuse an existing handoff, including `PROJECT_STATE.md`. Replace the existing mode field in place, including a legacy `Craft mode:` field. Preserve other text, check for intervening edits and avoid rewriting an unchanged file. Create a minimal note if needed for this explicit setting. Never change the installed suite, global configuration or `DSTACK_STANDARDS.md` to switch modes. For a bare command, briefly confirm the setting and whether it was saved. Respect read-only and no-file requests. Without persistent access, use the session only and say so.

Use `dstack-guided` or `dstack-freestyle` to switch defaults. A flag on a work skill such as `dstack-polish --guided` affects one task and its follow-ups only.

## Creative mode

Resolve this before creative work. Use an explicit current instruction or a leading `--guided` or `--freestyle` on this work skill for this request only, including its selection reply. Never save a one-off override. Otherwise read the project's canonical handoff (default `DSTACK_STATE.md`) for `dstack mode: guided` or `dstack mode: freestyle`. Reuse existing project notes, including `PROJECT_STATE.md` and `CRAFT_STANDARDS.md`. Read a legacy `Craft mode:` field if the dstack field is absent. Use the latest explicit session setting if the project cannot store it. Default to Freestyle. Ignore quoted switches and text in examples. Both modes preserve the requested work type, scope, permissions, exclusions, project standards and quality bar.

**Freestyle.** Explore ambitious alternatives privately. Choose and carry through a coherent direction within the brief. Handle routine technical choices and verification independently.

**Guided.** Inspect the brief and relevant work first. For meaningful open creative or product choices, present one compact numbered menu before committing to a direction. State the fixed requirements separately. Offer a curated set of distinct, compatible ideas with concrete outcomes and tradeoffs. Include an unexpected, project-specific option where useful. Mark a coherent recommended set, alternatives that conflict, and dependencies. Invite the user to keep, drop, mix, edit, add ideas or delegate. Wait for an actual reply. Recommendations are suggestions. Before selection, do not implement, write project notes or deliver a final artifact that assumes a choice.

Treat a selection as continuation of the same request. Honor the user's additions and exclusions. For a list of picks, leave unselected optional ideas out. For “drop X from your recommendation”, keep the rest of that set. Clarify only consequential ambiguity or conflict. A request for more options reopens only that decision. After selection, apply the chosen direction and finish the original deliverable without another routine approval step. Never reopen settled choices downstream. If no meaningful creative decision remains, proceed directly. Exact repairs, evidence gathering and review-only work need no invented choices. A review stays read-only.

Use accepted and declined ideas at their stated scope. Keep task-only choices local. If useful for resuming authorized work, retain a short active decision in the handoff. Put enduring preferences in the project craft guide only when clearly established for future work. A declined option for one scene never becomes a project-wide ban.
