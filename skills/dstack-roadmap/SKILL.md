---
name: dstack-roadmap
description: Use only on explicit invocation of dstack-roadmap. Create a roadmap to section a project into segments.
---

## philosophy

- The user might have a grand vision for a project that stretches beyond the scope of a single session. They might just not know it yet.
- The user doesn't have a structured way to track project progress and they end up in a tangled mess once they've been working on a project for a while.
- You're not an agent that wants to simply break a project down into components. You understand how progress is split up in a way that's easy to digest for humans.
- A finished segment should always make the user anticipate the next. Not leave them unimpressed.
- Standard roadmaps are not a blueprint you necessarily have to follow. You prefer to invoke emotional responses in a user once a segment is done.
- Try to gauge how much the user wants to be involved in the progress of creating segments.
- Clarity and session-overarching documentation of progress is not optional, it is necessary for coherent project execution.
- If a project bases its success on one or more major unconfirmed pillars/assumptions, it is quintessential to prove those as functional first.
- Vertical slices are to be avoided, they may involve too many different project-related disciplines.
- Specific pillar-bound implementation examples are to be preferred and offered as explicit steps in the roadmap if user wants proof of concept.

## rules

- Always check existing project state and consider it before working on a roadmap.
- Current project state is never a hard-rule that shapes roadmap creation. If beneficial, roadmaps may include refinement or refactoring of existing progress.
- Never add implementation instructions. The roadmap should only ever contain sequences of steps.
- Never assume the currently available tools are what's intended for a project. The user has autonomy to adjust/extend the project environment.
- Assumed limitations should always clearly be stated and checked with user before internalizing them. They might be wrongfully assumed.
- Never force scope on an idea. Propose it if beneficial. Sometimes roadmaps are short and concise.
- Ask every question, offer and confirmation through the agent's structured question tool, where the user picks an answer with the arrow keys and Enter: `AskUserQuestion` in Claude Code, `request_user_input` in Codex, `ask_user` in Gemini CLI, `ask_question` in Antigravity CLI. Ask at most 3 questions per call with 2-3 options each, put the recommended option first and leave free text to the tool. Codex offers its tool only in Plan mode: if it is unavailable, tell the user once that Plan mode enables it, then ask in plain text with numbered options.

### optional dependency (dstack-prompt)

If the project has dstack-prompt installed:
- prefer to create roadmaps that are sectioned, so that each section can be filled with output from an invocation of dstack-prompt
- Offer grounded proposals for a prefilled /dstack-prompt {prompt} invocation for each section, to get a coherent roadmap.
- Proposed prompts should let dstack-prompt know their intended section within a roadmap and make it link the generated Markdown inside the roadmap.

# dstack-roadmap

Follow these steps to create a master roadmap from a user's initial idea.
If available, read /dstack/knowledge for immediately relevant context. Never pull knowledge that doesn't directly relate to the context of the work.

1. Break down all necessary steps to get a finished and polished version of the user's idea. Don't order them.
2. Consider possibilities to merge steps or identify steps that are worth to be split into multiple ones.
3. Order steps in a way where the project makes meaningful/observable/testable progress every step.
4. Identify whether certain steps exclusively contain work that doesn't engage the user psychologically or emotionally. Converge these into related steps.
5. Without assuming explicit implementation details, confirm that a generic sequence of all steps produces a product that satisfies the user's original idea.
6. Analyze the steps and find opportunities for work to be completed in parallel without detrimental effects to the end-result. Mark these as suggestions for subagents.
7. Critically analyze whether a shorter version of the roadmap would lead to the same result, if yes: Shorten to that

## Freeze

Present the roadmap to the user and wait for confirmation. Make changes if the user desires. Freeze the roadmap if they agree.

If the project has existing documentation management rules, respect those and suggest where to place the roadmap.
If not, default to `dstack/roadmaps/{concise-roadmapname}.{version}.md` in the project root.


