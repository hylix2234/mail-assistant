<div align="center">

# Mail Assistant

**See who needs a reply and who still owes you one.**

[Install](#install) · [Demo](#demo) · [Connect Gmail](#connect-your-inbox) · [Development](#development) · [MIT](LICENSE)

<img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-183f36?style=flat-square">
<img alt="HTML" src="https://img.shields.io/badge/HTML-Offline_report-34745d?style=flat-square">
<img alt="Windows" src="https://img.shields.io/badge/Windows-0078D6?style=flat-square">
<img alt="macOS — skill only" src="https://img.shields.io/badge/macOS-skill_only-000000?style=flat-square">
<img alt="Claude and Codex" src="https://img.shields.io/badge/Claude_%2B_Codex-Skill-b94a22?style=flat-square">

</div>

*Installing from GitHub works today. The npm registry version is awaiting review.*

## Install

```sh
npx -y github:hylix2234/mail-assistant
```

The command installs the skill from the GitHub repository. A published npm package is coming; the npm form is `npx -y @hylix2234/mail-assistant` and works once the registry version is available.
It requires Node.js 18+ and Python 3.10+; the report generator uses only the standard library.
On the first run on Windows, it stages a small companion in `%LOCALAPPDATA%\Mail Assistant`.

Start a new chat after installation.

<details>
<summary>Install from a local checkout or without Node.js</summary>

```sh
git clone https://github.com/hylix2234/mail-assistant
node mail-assistant/bin/install.js
```

Run the [Skills CLI](https://github.com/vercel-labs/skills) in your terminal with Node.js and Git installed.

```sh
npx skills add hylix2234/mail-assistant --skill mail-assistant
```

Choose **Codex** or **Claude Code** and select project or global installation. From the repository root, run `npx skills add . --skill mail-assistant`.

Without Node.js, copy the entire [mail-assistant folder](skills/mail-assistant) into `~/.agents/skills/` for Codex or `~/.claude/skills/` for Claude Code. Keep the scripts and assets beside SKILL.md. On Windows, run `python scripts/setup.py` from the installed skill folder to stage the companion manually.

</details>

![Mail Assistant · Demo inbox](docs/preview.png)

<details>
<summary>Preview the mobile layout</summary>

<img src="docs/mobile.png" width="360" alt="Mobile inbox showing a meeting request">

</details>

## Demo

Ask your agent to `Show the Mail Assistant demo`. Explore 51 fictional emails and three outstanding requests without connecting Gmail. From a checkout, run `python skills/mail-assistant/scripts/demo.py dist/demo.html` and open the resulting file in a browser.

| Try this | In the report |
| --- | --- |
| Find a deadline | Click the task title in **Today** to jump straight to its thread. |
| Catch a stalled request | Open **Waiting on them** to see how long each request has gone unanswered. |
| Find a conversation | Press <kbd>/</kbd> and type **Jamie**. Search covers senders, subjects, summaries and groups. |
| Work through the queue | Use <kbd>J</kbd> and <kbd>K</kbd> to move between threads. Sort by priority, newest first or sender. |
| Pick replies | Choose **Select reply** on two threads, then **Review**. Selections survive filtering and reset on reload. |

In a live report, **Copy selection** prepares a request listing the selected draft numbers. Check it and paste it into the original chat. The demo copies a clearly marked list of numbers only.

## Connect your inbox

| Host | Gmail access | Start a new chat |
| --- | --- | --- |
| Codex | Connect Gmail through Plugins where available. | `$mail-assistant` |
| Claude Code | Make your Gmail connector available to the current session. | `/mail-assistant` |

The briefing covers the last 24 hours of incoming mail. Drafts use the language of the conversation and take style cues from your own earlier replies in that thread. The assistant also checks up to 20 recent sent conversations for outstanding requests from 3–14 days ago. These appear separately and never enter the draft queue. Ask for `Mail Assistant, inbox only` to skip the Sent search.

Your host needs access to Gmail threads and Python execution. Available actions vary by account. The host model reads and classifies conversations. Python renders a self-contained HTML report that you can download if the preview restricts scripts.

## Review replies

Try `Rewrite #2 in a warmer tone`, then review the revised text. To create selected Gmail drafts, ask `Save all drafts except #3 and #5`. Only request this for a report you have reviewed.

The skill instructs the model to check for new messages and existing drafts before each write and leave sending to you. These checks depend on the connector and are separate from draft creation. Avoid saving the same conversation from two sessions at once. If the host cannot check or create threaded drafts, copy the text manually.

## Personal rules and privacy

Ask the assistant to prioritize a sender or use shorter replies. Personal preferences live in `~/.config/mail-assistant/rules.md` outside the installed skill. If you previously edited the installed rules, copy your preferences there before updating. On read-only hosts, preferences apply to the current conversation.

The [bundled defaults](skills/mail-assistant/rules.md) are public. Store live reports and snapshots outside the checkout. They contain private mail in plain text. The host and Gmail process your data. This project runs no separate backend. The Windows companion is fetched from a CDN once and removed together with the folder. Skill instructions do not restrict the host's underlying permissions.

## Development

```sh
python -m pip install -r requirements-dev.txt
python -m playwright install chromium
python -m unittest -v
```

GitHub Actions installs the skill for both clients, compares their demo reports and tests browser interactions. Live classification and Gmail operations require separate checks with a connected account. Use fictional data for bug reports.

The companion is Windows-only; the report itself runs anywhere with Python 3.10+. No admin rights are needed.

Independent implementation inspired by [the original walkthrough](https://youtu.be/6H218-wjqa4). No affiliation with the original product, Google, Anthropic or OpenAI.
