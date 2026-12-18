# dstack

Pick a skill for the task at hand. Guided mode lets you choose between creative options. Freestyle lets the agent decide. Both modes use the same project standards and verification.

## Install in a project

Run this in the project where you want to use dstack. Keep the agent names you use.

```sh
npx skills add Dezolated/dstack --agent claude-code codex gemini-cli --skill '*' --copy --project
```

For another agent, run `npx skills add Dezolated/dstack` and choose it from the list. You can also copy the folders under `skills/` into your agent's skill directory. Each folder contains a standalone `SKILL.md` and optional Codex metadata.

## Invoke a skill

Open a new session in your project. The examples below use Codex syntax. Adapt the first word for your agent and keep any mode flag immediately after the skill name.

| Agent | Example |
| --- | --- |
| Codex | `$dstack-build --guided Add a searchable inventory.` |
| Claude Code, project skills | `/dstack-build --guided Add a searchable inventory.` |
| Claude Code, plugin | `/dstack:dstack-build --guided Add a searchable inventory.` |
| Gemini CLI | `Use dstack-build --guided to add a searchable inventory.` |

In Gemini CLI, check discovery with `/skills list`. In other agents, use the skill picker or request the skill by name.

[Codex skills](https://learn.chatgpt.com/docs/build-skills) · [Claude Code skills](https://code.claude.com/docs/en/skills) · [Gemini CLI skills](https://geminicli.com/docs/cli/skills/)

## Choose a mode

| You want | Use | Effect |
| --- | --- | --- |
| Delegate creative choices | `$dstack-freestyle` | Project default until you switch. Also the fallback for new projects. |
| Choose ideas first | `$dstack-guided` | Project default until you switch. The agent offers numbered options and waits for your selection. |
| Choose on this task only | `$dstack-build --guided The kitchen needs working appliances.` | You can keep, drop, mix, edit, add or delegate ideas. |
| Delegate this task only | `$dstack-polish --freestyle Make the appliances feel lived in.` | The agent decides and proceeds within the request. |

A one-off flag lasts through selection and delivery of that task only.

A switch on its own saves a single line in the project's handoff, normally `DSTACK_STATE.md`. Without writable persistent storage, the setting lasts only for the conversation. Modes govern these framework skills. Neither changes account settings or runs in the background.

**Guided** asks about meaningful open choices. A reply such as “keep 1 and 3, replace 2 with a cracked display” is enough to continue. The agent handles technical details, checks and documentation. Previously settled decisions, routine fixes and reviews need no creative vote. **Freestyle** chooses a direction and delivers it. Neither mode changes a prompt into a build or a review into an edit. [See the lighthouse example](examples/modes.md).

## Choose a work skill

| You need | Example request |
| --- | --- |
| A stronger brief | `$dstack-prompt Write a master prompt for a hotel where each room remembers its last guest.` |
| An ordered plan | `$dstack-plan Turn that brief into a roadmap. Save it as ROADMAP.md.` |
| A first proof | `$dstack-slice Find the smallest playable test of whether a player can infer who stayed here. Build and verify only that slice.` |
| A new capability | `$dstack-build Let the player inspect the writing desk.` |
| More polish | `$dstack-polish The inspection feels detached from the room.` |
| A repair | `$dstack-fix Closing inspection twice loses camera control.` |
| A quality check | `$dstack-review Review only. Can a new player find the clue without instructions?` |

A prompt request returns a prompt. A roadmap or slice request returns a plan by default. Include “build it” to request implementation. You can enter at any stage.

## How a new session picks up the work

| Project note | What belongs there | What stays out |
| --- | --- | --- |
| `DSTACK_STANDARDS.md` | Reusable outcomes, their scope, checks and evidence | One-off styling choices, progress and task lists |
| `DSTACK_STATE.md` | Mode, goal, current result, verification gaps, blocker and next action | Repeated standards, transcripts and completed task histories |

The memory skills reuse equivalent project guides when present. New files are created only when useful during authorized writable work. Prompt-only, plan-only and read-only requests leave the project alone unless saving is separately requested. A new session needs access to the same files. In a chat without persistent project storage, attach the current notes and relevant brief to the next session.

For a new project that starts as a conversation, use this once when ready to persist the brief.

> $dstack-standards Save the transferable goals from the approved brief in this project. Separate my requirements from your suggestions. Leave untested techniques unverified.

When resuming, you can explicitly request either memory skill. Passive selection depends on the client and context. Each work skill includes the core memory conventions for use when passive selection is unavailable. For ordinary work outside these seven skills, you can add this optional instruction to the project's existing guidance.

> For substantive work, apply dstack-standards before design and capture transferable lessons afterward. Keep dstack-state current at meaningful handoffs. Use the existing project guides, avoid duplicating notes and honor read-only requests. Leave the seven work skills for explicit use.

## Keep the standard useful

A **Goal** captures an intended quality. A **Required** outcome comes from explicit project direction. A **Proven** technique carries evidence and a limit on where it applies. A requirement can still be unverified. Correct outdated advice in place. Keep an exception local unless the user generalizes it.

Try [the chair-to-table exercise](examples/transfer.md) in an empty project before adopting the framework in an existing one.

## Other ways to install

Choose one method per agent to avoid duplicate skills.

### Codex plugin

```sh
codex plugin marketplace add Dezolated/dstack
codex plugin add dstack@dstack
```

### Claude Code plugin

```sh
claude plugin marketplace add Dezolated/dstack
claude plugin install dstack@dstack
```

### Gemini CLI extension

```sh
gemini extensions install https://github.com/Dezolated/dstack
```

### Offline project setup

From a clone or an extracted copy of this repository, use Python 3.9 or later. On Windows, you can use `py -3` in place of `python3`. Replace the sample path with an existing project directory.

```sh
python3 project_setup.py --check
python3 project_setup.py --preview "/path/to/project"
python3 project_setup.py --install "/path/to/project"
```

Codex and Gemini CLI share the default `.agents/skills/` installation. For Claude Code, add `--agent claude-code` to the preview and install commands to target `.claude/skills/`. The installer verifies file hashes and checks for conflicts before copying. You can edit the installed copies.

### Upgrade from Craft Framework 1.0 or 1.1

For an offline project installation, run these from the new dstack folder.

```sh
python3 project_setup.py --preview "/path/to/project"
python3 project_setup.py --upgrade "/path/to/project"
```

The updater renames recognized, unmodified skill folders and adds missing skills. Review local customizations before upgrading. Existing projects can keep using `PROJECT_STATE.md`, `CRAFT_STANDARDS.md` and the saved `Craft mode:` setting. An explicit mode switch updates the field in place.

For a plugin installation, disable the old `craft-framework@dstack` plugin, refresh the dstack marketplace in your agent, and install `dstack@dstack`.
