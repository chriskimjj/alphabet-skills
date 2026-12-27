# Agent-led installation and onboarding

When a user gives you this package to install, set it up for the **agent they are currently using**. Own the steps below. If they are asking for an explanation or code review, answer that instead. Use the user's language. When the user supplies a repository URL, use a temporary checkout or extract the full release ZIP there. Keep the user's original project as the target. The distribution root is the folder with this file, install.py, ROUTING.md and six letter folders. Extract an attached ZIP to a temporary folder or read the provided checkout. No login, external download or API key is required by this pack.

For ChatGPT or Claude web/mobile chat, follow [CHAT.md](CHAT.md) or [CHAT.ko.md](CHAT.ko.md). Start with a project and the chat TXT, or use the inner skill-upload ZIP if the account supports native Skills. Do not run the filesystem installer in a chat sandbox and describe that as account registration. Test routing in the selected surface.

## 1. Identify the target

Use the current runtime and its active workspace/profile. An installed CLI alone does not identify the active agent. Install for that host only unless the user names others. For a request to install in this project, pass the active project with `--workspace` for Claude Code or Codex. Use user scope for an explicit personal install. Use the selected Hermes profile and its active work folder, and the current agent's workspace for OpenClaw. For Aside, use its active Project's actual folder; starting a task from the Project loads its project instructions. Do not use the unpacked distribution as the target workspace. Ask one short question only if you cannot establish the host, project, or effective instruction file.

## 2. Install

Run the shipped installer yourself from this package. Use Python 3.8+ from the host, its existing virtual environment, or `py -3` on Windows. Quote paths. Examples below use POSIX shell spelling; pass actual argument values on the user's OS.

| Host | Arguments after `python3 install.py` |
| --- | --- |
| Claude Code | `claude` (user), or `claude --workspace "/actual/project"` (project only) |
| Codex CLI/IDE | `codex` (user), or `codex --workspace "/actual/project"` |
| Hermes | `hermes --profile-dir "/active/profile/home" --workspace "/active/workspace"` |
| OpenClaw | `openclaw --workspace "/active/agent/workspace"` |
| Aside Project | `aside --workspace "/active/Aside/project"` |
| Other file-capable agent | `custom --skills-dir "/host/skills" --rules-file "/host/active/instructions"`; establish both from the host's documentation or current configuration |

The installer places only the six packages, records installed hashes, and maintains a marked routing block. It preserves unrelated instructions, handles paths with spaces and stops before overwriting different unmanaged skill files. On a collision, keep the user's copy; compare both, then offer project-local scope or ask which copy they want. Resolve explicitly rather than silently replacing a user's unrelated single-letter skill. Check the host for higher-priority skills with the same name before reporting success, especially with multiple profiles or existing project-local instructions.

If the host cannot write its native skills directory but allows ordinary project files and active project instructions, use the custom route in that project: put the six folders under `.alphabet-skills` and use the actual loaded instruction file. This provides text shortcuts without claiming native slash-menu registration. Honor host permission and trust settings.

If Python is unavailable but local file tools are available, perform the same layout yourself. Read install.py's locations and ROUTING.md; copy **the complete six folders** including G's references and licenses. Reuse matching installed files. Append the routing table and actual installed entry-point paths to the active instruction file between host-specific Alphabet markers. On rerun update only your block. Compare every installed file with the source and verify all six paths. A manual install need not create a hash manifest; a later installer can adopt identical files.

For an Aside user who wants a personal skill across projects, use its supported **Settings → Capabilities → Skills → Import** flow and choose the ZIP's **portable** folder. Use the available UI tools for the user; ask them to perform only any host-required manual step. In a Task select `$alphabet` and give the command. For bare letters without explicit selection, the project route above supplies always-loaded instructions. If using a checkout, build the ZIP with package.py to obtain the same portable folder.

If the agent accepts a single instruction/knowledge file, import or attach `portable/SKILL.md` from the ZIP. If only a readable checkout is available, load ROUTING.md and the referenced skill/resources on demand in this chat. State whether persistence is per user, project, or conversation. Do not claim persistent installation for a session-only import.

## 3. Verify, then onboard

For a Python install, run the same installer with `--check`. This compares the installed files and routing; it does not prove a model invoked them. For a native installation, use the host's own skill list or reader, when available, and confirm the selected instructions are actually loaded for this workspace. On Hermes, verify all six through skill_view and that G's three references resolve. On Aside Project and file-only hosts, verify the project reads the instruction file and its six referenced paths.

Open a fresh disposable conversation with the requested host if its tools permit it. Without explicitly selecting a skill, try `Create onboarding-test.txt with the word ready r` in an empty temporary workspace within routing scope: expect a restatement and no file. Try `Shorten this sentence Lclarity 8.5`: expect a question about the maximum duration before any work starts. For a project-scoped host keep its instruction context active and use a temporary file path. Leave the user's project contents untouched. If only a person can open the new session, give them the one exact test to send; report file verification and pending runtime verification separately.

Finish in the user's language with the install scope, where the rules/skills live, what actually passed, and a short usage card covering E, N, R, D, G and L. Invite a first real task. D and G need project write access to produce documents. G uses separate fact investigation where available; if unavailable, inspect using available read tools and disclose it. L needs a real clock and genuine independent reviewers. Report unavailable capabilities; do not simulate scores, claim that files were written in a chat-only host, or promise deadline enforcement when execution cannot be interrupted.
