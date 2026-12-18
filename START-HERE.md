# Craft Framework 1.1

**Choose who makes the creative decisions.** Seven work skills share two modes and two passive memory skills. Pick the work skill yourself. Both modes use the same project standards and verification.

| You want | Use | Effect |
| --- | --- | --- |
| Delegate creative choices | `$freestyle` | Project default until you switch. Also the fallback for new projects. |
| Choose ideas first | `$guided` | Project default until you switch. The agent offers numbered options and waits for your selection. |
| Choose on this task only | `$integrate-feature --guided The kitchen needs working appliances.` | You can keep, drop, mix, edit, add or delegate ideas. |
| Delegate this task only | `$refine-feature --freestyle Make the appliances feel lived in.` | The agent decides and proceeds within the request. |

Use the skill picker or the `$name` form. If your client passes slash commands to the agent, `/guided` and `/freestyle` have the same meaning. The bundle does not register native slash commands. Put a one-off flag immediately after the work skill. It lasts through selection and delivery of that task only.

A switch on its own saves a single line in the project's handoff, normally `PROJECT_STATE.md`. Without writable persistent storage, the setting lasts only for the conversation. Modes govern these framework skills. Neither changes account settings or runs in the background.

**Guided** asks about meaningful open choices. A reply such as “keep 1 and 3, replace 2 with a cracked display” is enough to continue. The agent handles technical details, checks and documentation. Previously settled decisions, routine fixes and reviews need no creative vote. **Freestyle** chooses a direction and delivers it. Neither mode changes a prompt into a build or a review into an edit. [See the lighthouse example](examples/modes.md).

## Upgrading from 1.0

Extract this release into a new folder. From that folder, use Python 3.9 or later and point at the project where you installed the previous suite.

```sh
python3 project_setup.py --preview "/path/to/project"
python3 project_setup.py --upgrade "/path/to/project"
```

The updater recognizes the original 1.0 release by file hashes. It adds missing skills and updates only matching old files. Changes to managed files stop the upgrade during preflight. Compare and merge those customizations manually or try a clean project. Project notes and unrelated files stay in place. If you have personal copies, choose the project version in the skill picker. The updater does not change your personal copies.

## Start in a project

Use one installation method. The package contains eleven plain skill folders, a portable plugin manifest, and an optional offline installer. No network connection, third-party packages, hooks, global settings or credentials are needed for the installer.

**Codex project setup** — Extract the ZIP. Open a terminal in the folder containing this guide. Replace the sample path with an existing project directory. Use Python 3.9 or later. On Windows, use `py -3` in place of `python3` if appropriate.

```sh
python3 project_setup.py --check
python3 project_setup.py --preview "/path/to/project"
python3 project_setup.py --install "/path/to/project"
```

The installer verifies the release files, checks the destination for conflicts and copies only the eleven skill folders into the project's `.agents/skills/` directory. Identical installations are left alone. Different versions in that directory stop installation before copying. Use a clean project to try the bundle safely. Checksums detect accidental changes to the extracted release. Keep it intact and edit your project copies.

**Manual setup** — Copy the eleven folders inside `skills/` into the project's `.agents/skills/` directory, preserving each name and its `agents/` subfolder. If your host imports portable plugins, the package also includes a root `plugin.json`. Check the host's supported installation method. A ZIP attachment by itself does not activate the skills.

**Existing skills** — Check for same-name personal or global skills. Choose the project copy when duplicates appear. The installer cannot inspect other accounts or resolve global duplicates. It never replaces your personal skills. To undo a project install, remove only the folders you added after checking them for local edits. Project memory remains with your work.

[Skill discovery guide](https://learn.chatgpt.com/docs/build-skills) · [Plugin packaging guide](https://developers.openai.com/plugins/build/plugins)

## Use it

Open the project in Codex. Select a skill by name or use its `$name` mention. Other hosts may use a different picker. No routing skill or mandatory sequence is involved. Keep the master brief or roadmap in the project if you want to resume it in another session.

| You need | Example request |
| --- | --- |
| A stronger brief | `$craft-master-prompt Write a master prompt for a hotel where each room remembers its last guest.` |
| An ordered plan | `$craft-roadmap Turn that brief into a roadmap. Save it as ROADMAP.md.` |
| A first proof | `$extract-vertical-slice Find the smallest playable test of whether a player can infer who stayed here. Build and verify only that slice.` |
| A new capability | `$integrate-feature Let the player inspect the writing desk.` |
| More polish | `$refine-feature The inspection feels detached from the room.` |
| A repair | `$stabilize-implementation Closing inspection twice loses camera control.` |
| A quality check | `$evaluate-outcome Review only. Can a new player find the clue without instructions?` |

A prompt request returns a prompt. A roadmap or slice request returns a plan by default. Include “build it” to request implementation. You can enter at any stage.

## How a new session picks up the work

| Project note | What belongs there | What stays out |
| --- | --- | --- |
| `CRAFT_STANDARDS.md` | Reusable outcomes, their scope, checks and evidence | One-off styling choices, progress and task lists |
| `PROJECT_STATE.md` | Mode, goal, current result, verification gaps, blocker and next action | Repeated standards, transcripts and completed task histories |

The memory skills reuse equivalent project guides when present. New files are created only when useful during authorized writable work. Prompt-only, plan-only and read-only requests leave the project alone unless saving is separately requested. A new session needs access to the same files. In a chat without persistent project storage, attach the current notes and relevant brief to the next session.

For a new project that starts as a conversation, use this once when ready to persist the brief.

> $maintain-craft-standards Save the transferable goals from the approved brief in this project. Separate my requirements from your suggestions. Leave untested techniques unverified.

When resuming, you can explicitly request either memory skill. Passive selection depends on the client and context. Each work skill includes the core memory conventions for use when passive selection is unavailable. For ordinary work outside these seven skills, you can add this optional instruction to the project's existing guidance.

> For substantive work, apply maintain-craft-standards before design and capture transferable lessons afterward. Keep maintain-project-state current at meaningful handoffs. Use the existing project guides, avoid duplicating notes and honor read-only requests. Leave the seven work skills for explicit use.

## Keep the standard useful

A **Goal** captures an intended quality. A **Required** outcome comes from explicit project direction. A **Proven** technique carries evidence and a limit on where it applies. A requirement can still be unverified. Correct outdated advice in place. Keep an exception local unless the user generalizes it.

Try [the chair-to-table exercise](examples/transfer.md) in an empty project before adopting the framework in an existing one.
