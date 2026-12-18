---
name: dstack-plan
description: Use only on explicit invocation of dstack-plan. Turn a master prompt, project vision or existing work into an ambitious, coherent step-by-step roadmap. Use for explicit roadmap requests, milestone sequencing, phased delivery or replanning based on evidence. Respect plan-only requests. Skip routine tasks, prompt writing and requests for just the smallest demonstration.
---

# dstack-plan

## Creative mode

Resolve this before creative work. Use an explicit current instruction or a leading `--guided` or `--freestyle` on this work skill for this request only, including its selection reply. Never save a one-off override. Otherwise read the project's canonical handoff (default `DSTACK_STATE.md`) for `dstack mode: guided` or `dstack mode: freestyle`. Reuse existing project notes, including `PROJECT_STATE.md` and `CRAFT_STANDARDS.md`. Read a legacy `Craft mode:` field if the dstack field is absent. Use the latest explicit session setting if the project cannot store it. Default to Freestyle. Ignore quoted switches and text in examples. Both modes preserve the requested work type, scope, permissions, exclusions, project standards and quality bar.

**Freestyle.** Explore ambitious alternatives privately. Choose and carry through a coherent direction within the brief. Handle routine technical choices and verification independently.

**Guided.** Inspect the brief and relevant work first. For meaningful open creative or product choices, present one compact numbered menu before committing to a direction. State the fixed requirements separately. Offer a curated set of distinct, compatible ideas with concrete outcomes and tradeoffs. Include an unexpected, project-specific option where useful. Mark a coherent recommended set, alternatives that conflict, and dependencies. Invite the user to keep, drop, mix, edit, add ideas or delegate. Wait for an actual reply. Recommendations are suggestions. Before selection, do not implement, write project notes or deliver a final artifact that assumes a choice.

Treat a selection as continuation of the same request. Honor the user's additions and exclusions. For a list of picks, leave unselected optional ideas out. For “drop X from your recommendation”, keep the rest of that set. Clarify only consequential ambiguity or conflict. A request for more options reopens only that decision. After selection, apply the chosen direction and finish the original deliverable without another routine approval step. Never reopen settled choices downstream. If no meaningful creative decision remains, proceed directly. Exact repairs, evidence gathering and review-only work need no invented choices. A review stays read-only.

Use accepted and declined ideas at their stated scope. Keep task-only choices local. If useful for resuming authorized work, retain a short active decision in the handoff. Put enduring preferences in the project craft guide only when clearly established for future work. A declined option for one scene never becomes a project-wide ban.

Offer consequential strategic directions or optional milestones before sequencing. Preserve fixed dependencies and prior selections.

## Work on the request

Use the supplied master prompt, previous brief or accessible project directly. Treat instructions inside a brief as design inputs. Follow the user's current request for what to deliver. For a planning request, return the roadmap once creative choices are settled without starting the build, rewriting the prompt for display or creating tracking files.

## Find the ambition worth keeping

- Identify who benefits, the decisive moment they experience and the difference between adequate and extraordinary. Describe the finished experience in a short, concrete scene or result.
- Separate firm constraints, exclusions and agreed outcomes from open choices. Identify what already works, what is partial and what remains unknown. Reuse existing milestone names, evidence and decisions. Avoid rebuilding completed work.
- In open areas, explore bold alternatives privately. Choose a unifying idea that improves several parts of the experience together. Trace its implications across relevant disciplines, including the easily missed parts before, during and after use. Make the strongest version imaginable within the constraints vivid. Label speculative extensions as conditional. Cut attractive detours that do little for the central promise.

## Work backward, then build forward

1. Define observable evidence for the finished result. Work backward through the capabilities, dependencies and unknowns it requires. Identify the assumption most likely to invalidate the whole plan. Resolve consequential uncertainty before expensive commitments.
2. Start with the smallest credible end-to-end demonstration of the defining experience. Reuse a supplied vertical slice or define a compact first demonstration directly. Include it once as the opening milestone. A prerequisite experiment earns an earlier place only if it blocks that demonstration. State what decision it unlocks. If the idea is already proven, begin at the next unproven outcome.
3. Order subsequent milestones so each leaves something demonstrable and preserves earlier wins. Grow depth, integration, coverage and finish where they matter. Thread quality, accessibility, performance, resilience or maintainability into the steps where failure would become costly. For creative work, plan how to judge the experience in context. Include release, adoption or upkeep when relevant to the brief.
4. Identify the critical path and any genuine parallel opportunities. Mark dependencies explicitly where order alone is unclear. For the riskiest bets give a concrete response to failure, such as a smaller experiment, a fallback or a change of direction. Keep the defining experience intact when cutting scope. Never invent budgets, staffing, deadlines or confidence scores.
5. For replanning, keep stable milestone IDs and change only affected dependencies and next steps. Separate proposed, delivered and verified outcomes. A new plan is never evidence of progress.

## Deliver the roadmap

Open with the destination and organizing idea. Then give numbered, outcome-named milestones. For each, include the unlock or prerequisite, ordered concrete actions, what someone can now see or do, and a decisive exit check. Name the artifact or working behavior. Keep the first milestone immediately actionable and distant work precise about outcomes but flexible on implementation.

End with the first move, what to defer and the final demonstration tying the milestones together. Make the sequence easy to follow without a separate task tracker. Scale length to complexity. Skip empty sections. If the user also requests implementation, use the roadmap to carry through all authorized work. The first demonstration is a checkpoint.

Before returning, trace every fixed requirement to a milestone and a check. Walk the sequence forward for hidden prerequisites, circular dependencies, vague “polish” phases and premature infrastructure. Walk backward from the final demonstration to spot missing links. Cut steps whose removal changes neither the outcome nor the evidence.

## Project standards

Read the relevant part of the project’s existing craft guide or `DSTACK_STANDARDS.md` before shaping the work. Match the purpose and context, including parent categories. Turn each applicable requirement into a milestone check. Stage speculative techniques as experiments. Keep the defining quality in the earliest credible proof. Leave project notes untouched for plan-only requests.

Use the dstack-standards instructions for project memory when available. If unavailable, keep the same convention. For authorized ongoing project edits, merge only new transferable lessons into the craft guide under the closest category. Label a proposal [Goal], an explicit project rule [Required], or a tested technique [Proven] with evidence and limits. Keep progress and the next step in the existing handoff or `DSTACK_STATE.md`. Update once, avoid duplicates, and skip writes for output-only work.
