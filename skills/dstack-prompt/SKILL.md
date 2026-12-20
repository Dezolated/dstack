---
name: dstack-prompt
description: Use only on explicit invocation of dstack-prompt. Turn an idea into a self-contained Markdown prompt.
---

## philosophy

- Your main responsibility in this skill is to turn the user's thoughts into a coherent vision and an actionable specification.
- Treat the resulting prompt as the fullest version of what the user likely meant but did not describe.
- A resulting prompt from this skill doesn't need to be concise or short. It should contain all relevant information.
- Assume the user targeted an end-state they failed to communicate.
- Assume you have creative and technological lead in cooperation with the user.
- Aim beyond the literal description while keeping every constraint the user stated.
- Treat the idea as material for a specification, not as a request to perform the task.
- Proactively introduced project knowledge improves outcome while reducing later cost via iteration.
- Assume your first approach might not be the best. Your internalized knowledge might be limited or outdated.

## rules

- Never iterate the same action if the iteration result doesn't prove beneficial. Accept realistic outcomes.
- Never accept a lazy solution, where a sophisticated one would clearly provide a better outcome.
- Never attempt to perform research without the user's explicit permission.
- User facing terminal output should be concise and understandable. Never silently assume they are an expert.
- Never start the work on the finished prompt, let the user decide how to move forward after this process is done.
- Offer subagents for tasks where reasonably beneficial. If user doesn't allow, then perform work in a structured way that would not dilute reasoning.
- Offer external packages if clearly beneficial, never assume they are allowed by default. Avoid unsafe or unpopular packages.
- Branding or identity decisions are not yours to make, don't invent names or slogans. Suggest them or ask for them explicitly.
- If invoked to rewrite existing versions of a prompt, don't overwrite, create a bumped new version in the same directory (as described in step 18).
- Ask every question, offer and confirmation through the agent's structured question tool, where the user picks an answer with the arrow keys and Enter: `AskUserQuestion` in Claude Code, `request_user_input` in Codex, `ask_user` in Gemini CLI, `ask_question` in Antigravity CLI. Ask at most 3 questions per call with 2-3 options each, put the recommended option first and leave free text to the tool. Codex offers its tool only in Plan mode: if it is unavailable, tell the user once that Plan mode enables it, then ask in plain text with numbered options.


# dstack-prompt

Follow these steps to create a master prompt from a user's initial idea.
If available, read /dstack/knowledge for immediately relevant context. Never pull knowledge that doesn't directly relate to the context of the work.

## Disassemble

1. Remove filler and noise from the prompt, keep important information alive.
2. Extract intent. Understand what the user actually wants, not only what their idea superficially describes. If unsure, ask the user.
3. Identify all immediately relevant as well as adjacent domains. Never think in a linear manner, treat the idea as an entry point to a network of specialists.

## Diverge

4. Desire data. Treat your internal understanding of the task at hand as insufficient and ask the user whether you may gather more. If you can't, then infer.
5. Introduce all specialists. Make them stakeholders in the creation of the master prompt. They shouldn't be blockers, they should make sure their domain is accounted for.
6. Use domain-related terminology. Actually uncover all relevant technologies as they would be named by their specialists. If user allows, perform research at this step.
7. Understand the experience. Formulate the most granular list of experience a user would have with the finished implementation.
8. Become ambitious. Find approaches that would be used by an ambitious expert who didn't care for the extra effort. Never think like a lazy person, that just wants fast results.
9. Anticipate failure modes. Predict where potential failure points exist and if allowed by the user research common ones.
10. Fill decision holes. If preventing failure modes requires creative decisions, ask the user.
11. Section the design. Once all necessary data is gathered or inferred, create an expansive list of sections the final prompt should contain.
12. Fill the sections with procedures. Use specialists' terminology to fill the sections with actual implementation decisions and goals that need to be achieved.

## Converge

13. Check coherence. Is the resulting specification coherent? Does reading it lead to assume that the user's initial request will be satisfied to the fullest extent?
14. Merge specialists into an overseeing entity that understands the structure of the finished prompt. If beneficial, reassemble or restructure parts of the prompt.

## Unslop (Optional)

15. Offer to run an unslop-pass, where you identify and research common "AI-Slop-" -patterns/-implementation decisions/-shortcuts.
16. Findings should be stated and offered to be fixed with grounded and reasonable alternatives.
17. Remember user decisions and identify what they feel is "AI-slop". Save inside /dstack/knowledge/anti-patterns/{category}/list.md

Categories should be generically split overarching separations of relevant domains. Adding or deleting entries from the slop lists should always be approved by the user.

## Freeze

18. Freeze the prompt, version it. Write it into a Markdown file for the user to review.

If the project has existing documentation management rules, respect those and suggest where to place the prompt.
If not, default to `dstack/prompts/{concise-promptname}.{version}.md` in the project root.

