[Alphabet Skills](README.md) / Agent setup &nbsp; · &nbsp; [한국어](INSTALL.ko.md)

# Install in one project

Use [the chat guide](CHAT.md) for ChatGPT or Claude chat. For a file-based agent, let it [follow the setup steps](AGENTS.md) or run the commands below.

## 1. Get the files

Download [Alphabet-Skills.zip](https://github.com/chriskimjj/alphabet-skills/releases/latest/download/Alphabet-Skills.zip) and unzip it **outside your target project**. A checkout of this repository works too. In a terminal, enter the folder containing `install.py`. The installer uses the Python 3.8+ standard library and runs offline. On Windows, substitute `py -3` for `python3` if needed.

## 2. Choose the agent that runs the project

For **Codex**, replace the example path with the existing project directory. Keep the quotes.

```sh
python3 install.py codex --workspace "/path/to/project"
python3 install.py codex --workspace "/path/to/project" --check
```

For a different host, change the arguments in both commands. Add `--check` to the second command to verify without writing to the project.

| Host | Arguments after `python3 install.py` | Skills and routing file |
| --- | --- | --- |
| Claude Code | `claude --workspace "/path/to/project"` | `.claude/skills/` + `CLAUDE.md` |
| Codex | `codex --workspace "/path/to/project"` | `.agents/skills/` + `AGENTS.md` |
| Hermes | `hermes --profile-dir "/path/to/profile" --workspace "/path/to/workspace"` | `<profile>/skills/` + `<workspace>/HERMES.md` |
| OpenClaw | `openclaw --workspace "/path/to/workspace"` | `skills/` + `AGENTS.md` |
| Aside | `aside --workspace "/path/to/project"` | `.alphabet-skills/` + `AGENTS.md` |

- **User scope** · Omit `--workspace` only for `codex` or `claude` to install for the current user. The installer respects `CODEX_HOME` and `CLAUDE_CONFIG_DIR` for their respective settings. Codex user skills go in `~/.agents/skills/`.
- **Hermes / OpenClaw** · Use the active profile and workspace. Hermes reuses an existing unique category for a letter or places it under `skills/alphabet/`. Set up each workspace that needs the commands.
- **Other agents** · Supply a folder the agent can read and the file it actually loads as instructions. This also works if your host has no native skill menu.

```sh
python3 install.py custom --skills-dir "/path/to/skills" --rules-file "/path/to/instructions.md"
```

## 3. Check the conversation

A clean `--check` reports `changed 0 files`. This checks the files and the routing block. Now open a **fresh session in the target project** and send each line as a separate message.

| Message | Expected behavior |
| --- | --- |
| `Suggest a name for my project r` | The agent restates the request and stops before naming anything. |
| `Improve the title Lclarity 8.5` | It asks for the total time limit before working. |

If the first test fails, confirm this workspace loads the routing file above. Look for another skill with the same letter or instructions that take precedence. Retry in a fresh session. Keep normal permission controls enabled. D and G need write access for saved documents. L requires a clock and independent reviewers.

## What changes on disk?

The installer copies six skill folders, records file hashes in `.alphabet-installed.json` and adds one marked block to the routing file. Other instructions stay in place. Review the [routing table](ROUTING.md) and [installer](install.py) before using them in a shared project.

**Update** · Run the same commands from a newer release. If the installer reports a local change or an unrelated skill, it keeps that file. Compare the versions before deciding what to keep.

**Remove** · Delete only this host’s `alphabet-skills` block between the matching begin and end markers. Check the receipt and keep any local edits or files used by another workspace. Remove the listed skill files and receipt only when no other project depends on them. Open a new session.

## Build locally

From the repository root, run `python3 -m unittest discover -s tests`. Then run `python3 package.py Alphabet-Skills.zip`. The ZIP includes the chat TXT, the upload ZIP, `portable/SKILL.md` and everything needed to run the installer or rebuild the archive.

[Claude Code](https://code.claude.com/docs/en/skills) · [Codex](https://developers.openai.com/codex/skills) · [Hermes](https://hermesagent.com/docs/user-guide/features/skills) · [OpenClaw](https://docs.openclaw.ai/tools/skills) · [Aside](https://docs.aside.com/help/tasks)
