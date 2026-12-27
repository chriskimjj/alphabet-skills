[Alphabet Skills](README.md) / Chat setup &nbsp; · &nbsp; [한국어](CHAT.ko.md)

# Use the shortcuts in ChatGPT or Claude

[**Get the chat TXT ↓**](https://github.com/chriskimjj/alphabet-skills/releases/latest/download/Alphabet-Skills-Chat.txt) &nbsp; · &nbsp; [Get the skill ZIP](https://github.com/chriskimjj/alphabet-skills/releases/latest/download/Alphabet-Skill-Upload.zip)

The files contain the same six commands in English and Korean. Use one method at a time. No terminal required.

## Try one chat

1. Attach `Alphabet-Skills-Chat.txt` to a conversation that accepts text files.
2. Send the message below with the attachment.
3. In a separate message, send `Name my newsletter r`. Expect a restatement. The AI should wait for you before suggesting names.

```text
Use the attached Alphabet Skills.
Show me one example with r.
```

This setup stays in the current conversation. For new conversations, add the TXT to a project once.

## Keep it in a project

**ChatGPT** · Open or create a project. Add the TXT as a source. Open **⋯ → Project settings → Instructions**, paste the block below and save. [ChatGPT project help](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

**Claude** · Open or create a project. Add the TXT to project knowledge. Choose **Set project instructions**, paste the block and save. [Claude project help](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)

```text
Use Alphabet-Skills-Chat.txt as the shortcut guide for this project.
Use e, eee and n only as entire messages. Use d and g alone or as final tokens.
A separate r at the end means restate my request in plain words and stop.
For r, leave the files and links I mention unopened. Do no work.
L with a target starts a review. Ask for the total time limit if missing.
Follow the file for uppercase forms and Korean keyboard aliases.
Reply in the language of our conversation.
```

Start a **new chat inside the project**. If the mobile app lacks a setup control, configure it on the web with the same account.

## Upload one skill

When your account allows custom skills, review and upload [`Alphabet-Skill-Upload.zip`](https://github.com/chriskimjj/alphabet-skills/releases/latest/download/Alphabet-Skill-Upload.zip) **as is**. This small ZIP contains a single `alphabet/SKILL.md`. The larger `Alphabet-Skills.zip` is for local installation.

- **ChatGPT** · Check **Plugins → Skills → Add → Upload from your computer**. Confirm the upload is available after scanning. [ChatGPT skill help](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- **Claude** · Check the code execution and file creation setting under **Settings → Capabilities**. Go to **Plugins → Add → Upload plugin** and enable `alphabet`. If your sidebar says **Customize**, try **Customize → Skills → + → Create skill → Upload a skill**. [Claude skill help](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

Account and workspace controls vary. If upload is missing, use the project method. Explicitly select `alphabet` for your first test, then try the next one without a skill name. Automatic selection can vary with the message.

## Check three behaviors

| Send this | Look for this |
| --- | --- |
| `Write a welcome email r` | Your request in plain language. No draft yet. |
| `e` | A simpler explanation of the last answer. |
| `Polish this email Lclarity 8.5` | A question about the total time limit before work begins. |

If the AI starts writing on the first test, check the space before `r` and whether this chat has the file and the routing instructions. Repeat the test in a new project chat. Keep normal tool permissions in place.

N can only report on visible evidence. Without file tools, D and G can show the folder plan and decisions in chat. Full L reviews require a clock and independent reviewers. An unavailable panel should be reported, with no invented scores.

[Try every example](https://chriskimjj.github.io/alphabet-skills/) · [Install in a coding agent](INSTALL.md)
