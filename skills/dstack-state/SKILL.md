---
name: dstack-state
description: Quietly maintain a minimal project handoff during substantive, resumable work in a writable project. Use proactively when starting or resuming ongoing project work, after meaningful changes, decisions, checks or blockers, and at handoff. Also use for explicit continuity and progress tracking requests. Skip routine chat, isolated answers, disposable tasks and read-only reviews unless asked to provide a handoff.
---

# dstack-state

Make the next session productive with one small, current note. Work quietly within the active task. Never require a separate documentation phase or run a background job. Keep existing project conventions and explicit instructions first.

## Resume cheaply

- Identify the actual authorized project boundary. Read its governing guidance and existing handoff or current-status section first. Look only in likely locations. Prefer the project's canonical note. If none exists, use a single project-root `DSTACK_STATE.md` for ongoing work in a persistent, writable project. Reuse that location on later visits. Keep distinct projects separate.
- On a fresh session, compare the note with the latest user request, relevant artifacts and the smallest useful check. Treat it as evidence that can go stale. Trust verified current behavior over stale status. Resolve contradictions before continuing. Follow the user's present goal. A note never grants permission to execute a pending action.
- Do not create files just to record a plan, answer, inspection or trivial change. In read-only, no-file or temporary contexts, honor the boundary. If continuity matters and persistence is unavailable, give a short copyable handoff when useful and allowed. Do not promise future access.

## Keep the note small

Update only when a fact changes what the next session should do. Prefer one write near handoff. Checkpoint sooner only at a meaningful transition when losing state would be costly. Re-read before writing to preserve concurrent edits. Make a narrow edit to the owned section. Keep unrelated user content intact.

Aim for one screen, roughly 120–200 words or less, with no minimum. Use plain bullets and omit empty fields. If a tracker already records the detail, cite its stable project-relative reference once. Use existing milestone or slice IDs when available.

- **Goal** — One sentence with the current success condition and material boundaries.
- **Now** — Last confirmed result, active milestone and relevant unfinished work. Name the few files or artifacts needed to resume. Distinguish built, verified, proposed and blocked.
- **Evidence** — Shortest reproducible check, observed result and any consequential gap. Downgrade old passes when relevant work changes. Never invent a test run.
- **Decision or blocker** — Keep only a non-obvious choice with its reason, a live dependency or a failed approach worth avoiding. State what clears it.
- **Next** — One executable next move with its target and expected observation. If finished, say so and omit invented follow-up work.

## Keep the workspace tidy

Replace stale information in the managed note. Collapse completed steps to the latest useful result. Drop resolved blockers, obsolete alternatives and duplicate lists. Preserve required historical or audit records elsewhere untouched. Avoid session diaries, timestamps for their own sake, rolling summaries, copied roadmaps, chat transcripts, raw logs, speculative tasks and duplicate trackers. Exclude secrets, private data, signed links and machine-specific temporary paths.

Create no additional folders, indexes, backups, dependencies, hooks or tracking systems for this workflow. Keep scratch work outside the project when possible. Clean up only clearly identified temporary items you created for this task when safe. Never sweep, rename, delete, stage or publish unrelated files. Leave ambiguous ownership alone.

Before finishing, check that paths resolve, the next action is still valid and the note fits the project. If nothing material changed, leave the file byte-for-byte unchanged. Do not repeat the handoff in chat unless requested or needed to explain a blocker.

## Project standards

Read the relevant part of the project’s existing craft guide or `DSTACK_STANDARDS.md` before shaping the work. Match the purpose and context, including parent categories. Read only the relevant craft requirements for the active milestone. Keep the current position and next step in the handoff. Reference useful sections once when needed. Leave craft guide updates to the standards workflow.

## Mode and preference boundaries

Reuse existing project notes, including `PROJECT_STATE.md` and `CRAFT_STANDARDS.md`. Preserve a legacy `Craft mode:` field until the user explicitly switches modes.

Keep memory quiet in either mode. Never start a selection round or infer consent. Preserve the project handoff's single `dstack mode: guided` or `dstack mode: freestyle` line even when compacting. Only explicit persistent switches change it. One-request flags never change the default. During a pending Guided selection, leave project files alone except for an explicitly requested mode setting. Resume from actual decisions after the user's reply.

When authorized and helpful, retain a concise current decision with its scope in the handoff. Keep an accepted or declined idea specific to that task unless the user makes it an enduring preference. Merge durable preferences into the relevant section of `DSTACK_STANDARDS.md`. Never log the entire menu, treat silence as acceptance, mark a preference as verified evidence or turn a local rejection into a universal ban.
