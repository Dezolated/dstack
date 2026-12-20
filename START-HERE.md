# dstack

dstack has three skills. Use `dstack-prompt` to turn an idea into a brief or carry it out, `dstack-fix` to investigate a defect, and `dstack-standards` to carry useful project decisions into related work.

## Install in a project

Run this in the project where you want to use dstack. Keep the agent names you use.

```sh
npx skills add Dezolated/dstack --agent claude-code codex gemini-cli --skill '*' --copy --project
```

For another agent, run `npx skills add Dezolated/dstack` and choose it from the list. You can also copy the folders under `skills/` into your agent's skill directory. Each folder contains a standalone `SKILL.md` and optional Codex metadata.

## Try a skill

Open a new session in your project. These examples use Codex syntax.

| Request | Expected result |
| --- | --- |
| `$dstack-prompt A hotel where each room remembers its last guest.` | A verified Markdown file containing the finished prompt and a link to it in chat. |
| `$dstack-prompt Implement a room counter in counter.py here and test it.` | The implementation and a summary of changed files and test results. No separate prompt file. |
| `$dstack-prompt Save the prompt and build the room counter here.` | Both the Markdown prompt and the implementation. |
| `$dstack-fix Diagnose only. Closing inspection twice loses camera control.` | An explanation grounded in the code and available evidence. No edits. |
| `$dstack-fix Repair the double-close bug and check that I can reopen inspection.` | A targeted repair and regression checks. |
| `$dstack-standards Save the transferable goals from the approved brief. Separate my requirements from suggestions.` | An update to the existing craft guide or a new `DSTACK_STANDARDS.md` when needed. |

A bare idea or a quoted instruction defaults to prompt generation. Ask explicitly to run the task here if you want implementation. For a prompt without a file, request chat-only delivery. Guided and Freestyle choices apply to repairs with open design decisions. See [the prompt and repair exercises](examples/modes.md).

| Agent | Example |
| --- | --- |
| Codex, project skills | `$dstack-fix Diagnose the failing test.` |
| Codex, plugin | `$dstack:dstack-fix Diagnose the failing test.` |
| Claude Code, project skills | `/dstack-fix Diagnose the failing test.` |
| Claude Code, plugin | `/dstack:dstack-fix Diagnose the failing test.` |
| Gemini CLI | `Use dstack-fix to diagnose the failing test.` |

In Gemini CLI, check discovery with `/skills list`. In other agents, use the skill picker or request the skill by name.

[Codex skills](https://learn.chatgpt.com/docs/build-skills) · [Claude Code skills](https://code.claude.com/docs/en/skills) · [Gemini CLI skills](https://geminicli.com/docs/cli/skills/)

## Reuse project standards

In Codex, prompt and fix require explicit invocation. Standards can apply automatically. If your client does not select it, ask for `dstack-standards` by name.

Automatic selection lets the agent consult project guidance. Updating a guide or handoff requires authorization in your request or standing instructions. The agent reports which files it changed, what it changed and how it checked the result.

- **Goal** captures an intended quality. **Required** records an explicit project rule. **Proven** identifies a tested technique, the evidence and its limits.
- Keep reusable outcomes in the project's craft guide. Keep progress and next steps in the existing handoff or `DSTACK_STATE.md`. A prompt request saves the prompt and leaves these notes alone unless you also ask to update them.
- To try this across sessions, use [the chair-to-table exercise](examples/transfer.md) in a scratch project.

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

The updater migrates only the three matching, unmodified Craft skills. It leaves other skills in place. Review customizations before upgrading. Existing projects can keep using `PROJECT_STATE.md`, `CRAFT_STANDARDS.md` and the saved `Craft mode:` setting.

If you installed an earlier dstack version, compare local edits before replacing its folders. The offline installer stops on conflicting files and leaves previously installed skills outside this set in place.

For a plugin installation, disable the old `craft-framework@dstack` plugin, refresh the dstack marketplace in your agent, and install `dstack@dstack`.
