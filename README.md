[![Alphabet Skills — Six keys for your AI.](docs/assets/cover.webp)](https://chriskimjj.github.io/alphabet-skills/)

<p align="center">
  <a href="README.ko.md">한국어</a> ·
  <a href="https://chriskimjj.github.io/alphabet-skills/"><strong>Demo ↗</strong></a> ·
  <a href="#get-started">Get started</a> ·
  <a href="https://github.com/chriskimjj/alphabet-skills/releases/latest">Downloads</a>
</p>

# “Say it back to me.”

Add a space and <kbd>r</kbd> to the end of a request.

> **You** &nbsp; Turn my notes into a launch email. Leave out the date. **`r`**
>
> **AI** &nbsp; You want a launch email based on your notes, with no mention of the release date.

It stops there, before opening your notes. You can catch a misunderstanding before you have a draft to fix.

**Alphabet Skills** gives you six one-letter shortcuts for AI chats and coding agents. Type them in English or Korean, right in the conversation.

## Get started

### ChatGPT or Claude

[**Download the chat file ↓**](https://github.com/chriskimjj/alphabet-skills/releases/latest/download/Alphabet-Skills-Chat.txt) · [Keep it in a project](CHAT.md)

Attach the TXT to your chat and send this with it.

```text
Use the attached Alphabet Skills.
Show me one example with r.
```

### Coding agents

Open your project in Claude Code, Codex, Hermes, OpenClaw or Aside. Paste this into your agent.

```text
Install in this project from GitHub
chriskimjj/alphabet-skills
Follow AGENTS.md. Test all six keys.
```

[Install manually](INSTALL.md) · [Download the full ZIP](https://github.com/chriskimjj/alphabet-skills/releases/latest/download/Alphabet-Skills.zip) · [Upload as one skill](CHAT.md#upload-one-skill)

**First test** &nbsp; Send `Name my newsletter r`. A working shortcut gives you back the request and stops before suggesting names. Test on something harmless first. These are instructions a model follows, so results depend on what your app loads.

## Six moments, six keys

| Try | What you’d usually type |
| --- | --- |
| [`… r`](https://chriskimjj.github.io/alphabet-skills/?key=r) | **Restate** · “Tell me what you understood. Wait before you start.” |
| [`e`](https://chriskimjj.github.io/alphabet-skills/?key=e) | **Explain** · “Say that last part in plain language.” |
| [`n`](https://chriskimjj.github.io/alphabet-skills/?key=n) | **Next** · “Three lines, please. What’s left? How do you know? What’s on me?” |
| [`… d`](https://chriskimjj.github.io/alphabet-skills/?key=d) | **Directory** · “Set up the folders, fill in the first docs and show me the tree.” |
| [`… g`](https://chriskimjj.github.io/alphabet-skills/?key=g) | **Grill** · “Challenge the plan. Recommend answers. Write down what we decide.” |
| [`… L 9`](https://chriskimjj.github.io/alphabet-skills/?key=l) | **Loop** · “Review and revise until each part scores at least 9 or time runs out.” |

**Send `e` or `n` on its own.** Try `eee` for three rounds of simplification and just the clearest result. Use `d` or `g` alone for the current task, or add one to a new request. Always leave a space before a final command.

**Give L a score and a time limit.**

```text
Edit this Lclarity.tone 8.5 max 10m
```

Clarity and tone each need 8.5 out of 10. A 10 for one can’t cover a 7 for the other. Leave out the time limit and your agent asks first. The clock includes writing, reviews and revisions.

<details>
<summary><strong>Keyboard aliases and limits</strong></summary>

Uppercase works. On a Korean keyboard, use `ㄱ` (R), `ㄷ` (E), `ㅜ` (N), `ㅇ` (D), `ㅎ` (G) or `ㅣ` (L). For triple E, use `eee`, `Eee`, `EEE` or `ㄷㄷㄷ`. Quoted examples, code and paths are ordinary text.

D and G need write access to save files. In plain chat, they can sketch the structure or record decisions in the conversation. L needs a real clock and independent reviewers, three by default. If the host lacks them, the agent should say so and leave the work unscored.

[Exact rules](ROUTING.md) · [Chat setup](CHAT.md) · [Agent setup and verification](INSTALL.md)

</details>

---

G builds on [Matt Pocock’s interview and documentation skills](g/SKILL.md). The demo uses [Geist](docs/assets/geist-LICENSE.txt).

**Which key did you reach for twice?** [Tell us how you used it](https://github.com/chriskimjj/alphabet-skills/issues/new) or star the repo to find it again.
