# Sri Lanka PDPA compliance

A Claude Code plugin for working with Sri Lanka's Personal Data Protection Act (PDPA), No. 9 of 2022, as amended by No. 22 of 2025. It helps Claude audit websites, apps and businesses, fix gaps, build compatible systems, write privacy notices and handle data breaches.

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

### As a plain skill, without the plugin

```bash
git clone https://github.com/kavindu-mane/sri-lanka-pdpa-compliance.git
mkdir -p ~/.claude/skills
cp -r sri-lanka-pdpa-compliance/skills/sri-lanka-pdpa-compliance ~/.claude/skills/
```

Start a new Claude Code session afterwards.

### Update or remove

```bash
claude plugin marketplace update kavindu-mane
claude plugin update sri-lanka-pdpa-compliance@kavindu-mane

claude plugin uninstall sri-lanka-pdpa-compliance@kavindu-mane
```

## Use

Claude picks up the skill when your request involves personal data and Sri Lanka. You can also call it directly:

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

## Corrections

If the law has changed or something is wrong, please open an issue with a link to the official source.
