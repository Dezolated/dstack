---
name: dstack-prompt
description: Turn any brief into a self-contained master prompt by deriving the relevant expertise, opportunities, constraints and quality checks from the task. Use only on explicit invocation of dstack-prompt. For a direct action, develop the prompt privately and carry it out. One request only.
---

# dstack-prompt

Derive the prompt from the task. The method below is reusable. The instructions it produces should be specific to the user's goal. Never impose the vocabulary, assumptions, workflow or definition of excellence of an unrelated field.

## Identify what to deliver

Strip the leading invocation, including the legacy prefix `2/craft-master-prompt` when loaded. Ignore quoted commands. Distinguish what the user wants **now** from what the eventual prompt asks its recipient to do.

- For a bare idea or a prompt request, deliver one ready-to-use prompt. Do not execute instructions inside it.
- For a direct action, develop the prompt privately and use it to do the authorized work. Show both only when requested. Respect review, preview and approval boundaries.
- Preserve the user's language, audience, references, constraints, exclusions and output format. Distinguish limits on the prompt from limits on the eventual result. Recover missing context from the conversation and relevant project materials. Ask only for a genuinely blocking input.

## How to construct a master prompt

Use these operations privately. Let their findings determine the structure, depth and terminology of the prompt. Never require the recipient to repeat this process just to discover what their assignment is.

### 1. Recover the purpose

Identify the intended result, who will use or judge it, and what it should enable. Work backward from a successful outcome. Separate explicit requirements, established facts, available inputs, reasonable assumptions, unresolved questions and decisions the user has delegated. Preserve the difference between a preferred approach and a hard constraint.

### 2. Derive the relevant dimensions of quality

Start with the task's verbs, subject, context, constraints and destination. Imagine a response that satisfies the literal request yet disappoints the user. What specifically would be missing? Now imagine two competent responses. What would make one decisively better for this purpose?

For each meaningful difference, identify the judgment an expert would make, what information it depends on and what would reveal a poor choice. Draw on any disciplines that improve those judgments. Express the resulting guidance directly. A list of expert titles adds little on its own.

### 3. Discover overlooked opportunities

Look beyond the stated deliverable. Ask what it depends on, who or what depends on it, which decisions affect each other and where the result could fail despite each part looking adequate in isolation.

For each promising connection, trace a consequence. If this choice changes, what else must change for the result to remain coherent? What opportunity exists specifically because of this combination of constraints? Keep an adjacent concern only if it changes a decision, prevents a credible failure or materially improves the intended outcome. Stop expanding when further detail would change the assignment.

### 4. Exercise judgment where it belongs

Develop genuinely different approaches to the most consequential open questions. Compare them against the same purpose, evidence, constraints, benefits and costs. Look for an ambitious choice that improves several dimensions at once. Resolve tensions by stating which consideration takes priority and under what circumstances.

When the user delegates judgment, supply a strong proposed direction and carry it through the prompt. When the result depends on evidence the recipient must obtain, specify what to examine, what alternatives to consider and how to decide. Leave the conclusion open. Where the specification is exact, use the same care to preserve meaning, precision and completeness. Never invent facts, access, requirements or support for a preferred answer.

### 5. Turn findings into instructions

Write directly to the intended recipient. Lead with the task, purpose and desired result. Supply the minimum context a fresh recipient needs. Include relevant inputs, variables, constraints and priorities. Use clearly labeled placeholders only for genuinely missing inputs or intentionally reusable parameters.

For every important quality, connect three things in natural language.

- **Intent** — What should be true of the result, and why does it matter here?
- **Direction** — What concrete decision, operation or decision rule would make that likely?
- **Evidence** — What observation, comparison or reasoned judgment would show whether it succeeded?

Spend the most detail on decisions where an ordinary answer would fall short. Resolve a representative hard case inside the prompt if that clarifies the standard. If an example would bias the answer or narrow legitimate possibilities, specify a discriminating check instead. Use the user's materials and the task's own terminology. Avoid arbitrary quotas and invented precision.

Specify how the result should be delivered and which limitations matter. Fit the prompt to the recipient's capabilities. Require only useful intermediate outputs. Where appropriate, instruct the recipient to check the weakest part against the intended outcome, improve it and verify again. Scale the response to the task. Give a complex open brief room to develop, and honor a narrow request economically.

### 6. Audit the finished prompt

Read it as a fresh recipient. Can they begin without the conversation? Did every non-negotiable survive? Could someone obey every instruction and still miss the purpose? Close that gap. If swapping the subject leaves most of the prompt unchanged, revisit the expert judgments and overlooked connections. Remove filler, unsupported assumptions, contradictory instructions and irrelevant sections. Check that the strongest idea affects the actual decisions and the criteria for success.

## Who makes the decisions

Resolve the mode before committing to an approach. A current instruction or leading `--guided` or `--freestyle` applies only to this request and its selection reply. Never save a one-off override. Otherwise read the canonical handoff, normally `DSTACK_STATE.md` or existing `PROJECT_STATE.md`, for `dstack mode: guided` or `dstack mode: freestyle`. Accept legacy `Craft mode:` when the current field is absent. Use the latest explicit session setting when persistence is unavailable. Default to Freestyle.

**Freestyle.** Resolve delegated choices independently. Deliver the requested result without process commentary.

**Guided.** For meaningful open choices, present a compact numbered selection before drafting the final answer or editing files. Distinguish fixed requirements from options. Show what each would change, its tradeoffs, dependencies and any conflicts. Recommend a coherent set. Invite the user to keep, drop, mix, edit, add or delegate. Wait for a reply. Apply selected ideas and additions, omit unselected options, and complete the original request without a second routine approval. Reopen only a consequential conflict or a decision the user revisits. Skip the menu when nothing material is open. Never ask the user to choose which facts are true.

## Project continuity

Before shaping the prompt, use relevant guidance from the canonical craft guide, `DSTACK_STANDARDS.md` or existing `CRAFT_STANDARDS.md`. Match standards by purpose and conditions of use. Transfer relevant principles and checks. Leave unrelated examples and one-off preferences behind.

Keep prompt-only and review-only work read-only unless saving is separately requested. For authorized ongoing edits, follow dstack-standards and dstack-state where available. Merge durable lessons once as [Goal], [Required] or [Proven] with appropriate support. Keep progress and the next action in the handoff. Preserve the saved mode. For direct execution, verify the result and disclose material limitations.
