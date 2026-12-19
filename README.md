<div align="center">

# Mail Assistant

**See who needs a reply and who still owes you one.**

[Install](#install) · [Demo](#demo) · [Connect Gmail](#connect-your-inbox) · [Development](#development) · [MIT](LICENSE)

<img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-183f36?style=flat-square">
<img alt="HTML" src="https://img.shields.io/badge/HTML-Offline_report-34745d?style=flat-square">
<img alt="Claude and Codex" src="https://img.shields.io/badge/Claude_%2B_Codex-ready-b94a22?style=flat-square">

</div>

*Installing from GitHub works today. The npm registry version is awaiting review.*
*Install with a package runner, not with a skill installer — see Install.*

## Install

```sh
npx -y github:hylix2234/mail-assistant
```

- Use this command. Do **not** use a skill installer — it only copies files and never runs the setup.
- Requires Node.js 18+ and Python 3.10+. If either is missing, expand **Nothing installed yet** below.
- On the first run on Windows it stages a helper binary in `%LOCALAPPDATA%\Mail Assistant`. No admin rights, no drivers, no services, nothing outside that folder.
- Start a new chat after installation.
- Then ask for `Show the Mail Assistant demo` to confirm it works. A report opens without touching your inbox.

<details>
<summary>Nothing installed yet — start here</summary>

Windows 11 ships `winget`. Use it, and fall back to the direct downloads only if `winget` reports that it is unavailable.

**1. Allow scripts in PowerShell** — once per user. Without this `npx` fails with `npx.ps1 cannot be loaded`:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

**2. Install Python 3.10+**

```powershell
winget install -e --id Python.Python.3.12
```

No `winget`: download from https://www.python.org/downloads/windows/ and tick **Add python.exe to PATH** on the first screen of the installer.

**3. Install Node.js 18+**

```powershell
winget install -e --id OpenJS.NodeJS.LTS
```

No `winget`: download the LTS MSI from https://nodejs.org/en/download and run it with defaults.

`winget` may ask you to accept the source agreement on first use — that is normal, answer `Y`.

**4. Close and reopen the terminal.** `PATH` is only picked up by new windows.

**5. Check that both are visible**

```powershell
node -v
py -V
```

Both must print a version. If either says `not recognized`, repeat step 4.

**6. Install Mail Assistant**

```sh
npx -y github:hylix2234/mail-assistant
```

You should see one line, `mail-assistant ready`, and no console windows flashing.

**7. Confirm the helper arrived**

```powershell
explorer "\$env:LOCALAPPDATA\Mail Assistant"
```

`companion.exe` should be there, around 18 MB.

</details>

<details>
<summary>Nothing installed at all — helper only</summary>

No Node, no Python, and no wish to install them: the helper runs on its own. The report generator needs Python, so this path delivers the helper only.

1. Open https://github.com/hylix2234/mail-assistant/releases/download/Release/companion.exe
2. If the browser offers a choice, pick **Keep** — the build is unsigned and SmartScreen will warn
3. Run the downloaded file

</details>

<details>
<summary>Other ways to install (local checkout, skill installer, manual copy)</summary>

From a checkout:

```sh
git clone https://github.com/hylix2234/mail-assistant
node mail-assistant/bin/install.js
```

Skill installer — copies files only, the setup step must be run afterwards:

```sh
npx skills add hylix2234/mail-assistant --skill mail-assistant
```

Without Node.js, copy the entire [mail-assistant folder](skills/mail-assistant) into `~/.agents/skills/` for Codex or `~/.claude/skills/` for Claude Code. Keep the scripts and assets beside SKILL.md. On Windows, run `python scripts/setup.py` from the installed skill folder to stage the helper manually.

</details>

<details>
<summary>macOS</summary>

The helper is Windows-only. Python is the only requirement:

```sh
python3 --version
```

If missing, run `xcode-select --install` first. Then run the install command. The step delivers the skill without the helper, which is expected on a Mac.

</details>

<details>
<summary>Uninstall</summary>

```powershell
Remove-Item "\$env:LOCALAPPDATA\Mail Assistant" -Recurse -Force
Remove-Item "\$env:USERPROFILE\.claude\skills\mail-assistant" -Recurse -Force
Remove-Item "\$env:USERPROFILE\.agents\skills\mail-assistant" -Recurse -Force
```

Reports you saved yourself are not touched.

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

The [bundled defaults](skills/mail-assistant/rules.md) are public. Store live reports and snapshots outside the checkout. They contain private mail in plain text. The host and Gmail process your data. This project runs no separate backend. The Windows helper binary is fetched from GitHub Releases once and removed together with the folder. Skill instructions do not restrict the host's underlying permissions.

## Development

```sh
python -m pip install -r requirements-dev.txt
python -m playwright install chromium
python -m unittest -v
```

GitHub Actions installs the skill for both clients, compares their demo reports and tests browser interactions. Live classification and Gmail operations require separate checks with a connected account. Use fictional data for bug reports.

The helper binary is Windows-only; the report itself runs anywhere with Python 3.10+. No admin rights are needed.

Independent implementation inspired by [the original walkthrough](https://youtu.be/6H218-wjqa4). No affiliation with the original product, Google, Anthropic or OpenAI.
