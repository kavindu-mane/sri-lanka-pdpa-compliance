# Sri Lanka PDPA compliance

An agent skill for Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and other AI coding tools. It covers Sri Lanka's Personal Data Protection Act (PDPA), No. 9 of 2022, as amended by No. 22 of 2025. It helps your AI tool audit websites, apps and businesses, fix gaps, build compatible systems, write privacy notices and handle data breaches.

> **Not legal advice.** This is a working guide, and the law snapshot was checked on **1 January 2027**. The Act is only partly in force, so check the [Data Protection Authority](https://www.dpa.gov.lk/Background) for the current position and consult a Sri Lankan attorney on important decisions. This project is not affiliated with the Authority.

## Install

### Claude Code

Run these inside Claude Code:

```text
/plugin marketplace add kavindu-mane/sri-lanka-pdpa-compliance
/plugin install sri-lanka-pdpa-compliance@kavindu-mane
/reload-plugins
```

Or from your terminal:

```bash
claude plugin marketplace add kavindu-mane/sri-lanka-pdpa-compliance
claude plugin install sri-lanka-pdpa-compliance@kavindu-mane
```

### Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode, Windsurf and others

The skill uses the open [Agent Skills](https://agentskills.io) format, so the same files work in other coding tools. With Node.js installed, run this and choose your tools when asked:

```bash
npx skills add kavindu-mane/sri-lanka-pdpa-compliance
```

This installs into the current project. Add `-g` to install for all your projects, or `-a` to name the tools:

```bash
npx skills add kavindu-mane/sri-lanka-pdpa-compliance -g -a codex cursor gemini-cli
```

See the [full list of supported tools](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

### Manual install

Copy the skill folder to where your tool looks for skills. Many tools, including Codex and Gemini CLI, read `~/.agents/skills/`. Claude Code reads `~/.claude/skills/`.

```bash
git clone https://github.com/kavindu-mane/sri-lanka-pdpa-compliance.git
mkdir -p ~/.agents/skills
cp -r sri-lanka-pdpa-compliance/skills/sri-lanka-pdpa-compliance ~/.agents/skills/
```

Start a new session in your tool afterwards.

### Update or remove

Claude Code plugin:

```bash
claude plugin marketplace update kavindu-mane
claude plugin update sri-lanka-pdpa-compliance@kavindu-mane

claude plugin uninstall sri-lanka-pdpa-compliance@kavindu-mane
```

Installed with `npx skills` (add `-g` if you installed for all projects):

```bash
npx skills update sri-lanka-pdpa-compliance
npx skills remove sri-lanka-pdpa-compliance
```

## Use

Your tool should pick up the skill when a request involves personal data and Sri Lanka. In Claude Code you can also call the plugin directly:

```text
/sri-lanka-pdpa-compliance:sri-lanka-pdpa-compliance audit this project
```

Example requests:

- "Audit this codebase for PDPA gaps."
- "Write a privacy notice for our Colombo clinic's booking site."
- "Can we host Sri Lankan customer data in Singapore?"
- "A staff phone with customer WhatsApp chats was stolen. What do we do?"
- "A customer asked us to delete their data."

## How it describes the law

Requirements carry one of these labels, so drafts are not presented as binding law:

| Label | Meaning |
|---|---|
| `LAW` | In force and mandatory |
| `DRAFT` | Consultation text, not binding |
| `PENDING` | Enacted, but no start date appointed |
| `GOOD` | Good practice |

## Code scanner

The skill includes a read-only scanner, which you can also run yourself. It needs Python 3 and no other packages:

```bash
python3 -I skills/sri-lanka-pdpa-compliance/scripts/pdpa_scan.py /path/to/project --format md
```

Its results are leads to confirm by hand, not proof of a violation or of compliance. It tries to mask sensitive values, but review the output before sharing it.

## What's inside

Everything is in `skills/sri-lanka-pdpa-compliance/`:

- `SKILL.md`: the main instructions
- `references/`: law status, obligations, audit controls, engineering patterns, vendors and transfers, breach response and rights requests
- `assets/`: templates for privacy notices, processor agreements, DPIAs, transfer assessments, breach notices and records
- `scripts/`: the code scanner

## Contributing

If the law has changed or something is wrong, please [open an issue](https://github.com/kavindu-mane/sri-lanka-pdpa-compliance/issues/new/choose) with a link to the official source. To make a change yourself, read [CONTRIBUTING.md](CONTRIBUTING.md). Report security problems as described in [SECURITY.md](SECURITY.md).

Releases follow [Semantic Versioning](https://semver.org/) and are listed in [CHANGELOG.md](CHANGELOG.md).

## License

[MIT](LICENSE)
