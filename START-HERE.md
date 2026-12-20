# dstack

dstack provides one skill, `dstack-prompt`. It turns a rough idea into a self-contained master prompt: it extracts the intent, brings in the relevant domains, asks you to fill decisions only you can make and writes the finished prompt to a versioned Markdown file for review. It does not start the work described in the prompt; you decide what happens next.

## Install in a project

Run this in the project where you want to use dstack. Keep the agent names you use.

```sh
npx skills add Dezolated/dstack --agent claude-code codex gemini-cli --skill dstack-prompt --copy --project
```

For another agent, run `npx skills add Dezolated/dstack` and choose it from the list. You can also copy `skills/dstack-prompt/` into your agent's skill directory. It contains a standalone `SKILL.md` and optional Codex metadata.

## Use the skill

Open a new session in your project and invoke the skill explicitly. It does not run on its own.

| Agent | Example |
| --- | --- |
| Codex, project skills | `$dstack-prompt A hotel where each room remembers its last guest.` |
| Codex, plugin | `$dstack:dstack-prompt A hotel where each room remembers its last guest.` |
| Claude Code, project skills | `/dstack-prompt A hotel where each room remembers its last guest.` |
| Claude Code, plugin | `/dstack:dstack-prompt A hotel where each room remembers its last guest.` |
| Gemini CLI | `Use dstack-prompt to turn this idea into a master prompt: a hotel where each room remembers its last guest.` |

Expect questions about your intent and open design decisions, and a request before any research. The result is a Markdown file containing the prompt.

In Gemini CLI, check discovery with `/skills list`. In other agents, use the skill picker or request the skill by name.

[Codex skills](https://learn.chatgpt.com/docs/build-skills) · [Claude Code skills](https://code.claude.com/docs/en/skills) · [Gemini CLI skills](https://geminicli.com/docs/cli/skills/)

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

Codex and Gemini CLI share the default `.agents/skills/` installation. For Claude Code, add `--agent claude-code` to the preview and install commands to target `.claude/skills/`. The installer verifies file hashes and checks for conflicts before copying. You can edit the installed copy.

### Upgrade from an earlier dstack version

The offline installer stops when an installed `dstack-prompt` differs from this version. Compare your local edits, then replace the folder by hand. Folders from earlier versions that this package no longer ships stay in place until you remove them.

For a plugin installation, refresh the dstack marketplace in your agent and update `dstack@dstack`.
