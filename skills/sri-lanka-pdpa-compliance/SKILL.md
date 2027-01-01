---
name: sri-lanka-pdpa-compliance
description: Use for anything about Sri Lanka's Personal Data Protection Act (PDPA No. 9 of 2022, amended by No. 22 of 2025) - compliance audits of websites, apps, codebases or businesses; fixing gaps; designing or building PDPA-compatible systems (schemas, forms, consent, cookies, pixels, WhatsApp or AI chat, retention, hosting abroad); writing privacy policies, cookie notices, processor agreements, DPIAs; handling access or deletion requests; and responding to a data breach, hack or leak. Use it even when the user does not say PDPA, whenever a Sri Lankan business or Sri Lankan users' personal data is collected, stored, shared, exported or leaked.
---

# Sri Lanka PDPA compliance

Audit, fix, build and maintain systems under Sri Lanka's Personal Data Protection Act, and handle breaches.

Law snapshot in this skill: **checked 1 January 2027**. It is a working guide, not legal advice. Say so once in any client deliverable, and send the items in "When to call a lawyer" to a Sri Lankan attorney.

## The one thing people get wrong

The Act is **partly** in force. Never say "the PDPA is fully in force", "you will be fined Rs. 10 million now" or "the law requires 72 hours" without checking the status.

| Label | Meaning | What it covers (1 Jan 2027) |
|---|---|---|
| `LAW` | In force, mandatory | ss.2-3, Part I (ss.4-12, lawful processing, notices, security, management programme), Part III (ss.20-26, DPO, processors, breach, DPIA, transfers), Parts V, VI, VIII-X, Cross-Border Directives No. 1 of 2026 |
| `DRAFT` | Consultation text from Oct 2024, not binding | 72-hour breach rule, DPO thresholds (25,000 people / 20 staff), DPIA form and scoring, appeals procedure, fees |
| `PENDING` | Enacted, no start date appointed | Part II (individual rights, one-month reply), Part IV (marketing messages), Part VII (penalties up to Rs. 10 million) |
| `GOOD` | Good practice, this skill's advice | Everything else |

Attach one of these labels to every requirement you state in an audit, a plan or advice. Build for `DRAFT` and `PENDING` items now because retrofitting is expensive, but describe them honestly.

## Step 0: check the law is still as described

Commencement dates have moved before: the March 2025 date was withdrawn four days before it arrived. At the start of an audit, legal page, or breach job, and whenever this snapshot is over 30 days old, open:

- https://www.dpa.gov.lk/Background (which Parts are in force)
- https://www.dpa.gov.lk/guidelines (new rules, directives, gazettes)

If something changed, follow the new position, tell the user what changed, and offer to update this skill (`references/law-status.md` has the steps). If the pages cannot be reached, say which date your information is from. In a live breach, contain first and check in parallel.

## Pick the mode

| User wants | Mode | Read |
|---|---|---|
| "Are we compliant?", review a site, app or business | **Audit** | `references/audit.md`, `references/obligations.md` |
| Close gaps | **Fix** | `references/audit.md` (fix order), `references/engineering.md` |
| New system or feature, schema, form, tracking | **Build** | `references/engineering.md`, plus `references/vendors-transfers.md` if any vendor or foreign host |
| Privacy policy, cookie notice, form text, terms | **Legal pages** | `references/legal-pages.md`, `assets/privacy-notice-template.md` |
| Leak, hack, lost device, wrong recipient | **Breach** | `references/breach-response.md` FIRST |
| Access, correction or deletion request | **Rights** | `references/rights-requests.md` |
| Hosting, SaaS, Meta, Google, AI vendors | **Vendors** | `references/vendors-transfers.md` |
| Keep compliant over time | **Maintain** | `references/maintain.md` |
| "What does the law say about X" | **Advise** | `references/obligations.md`, `references/law-status.md` |

## Always establish first

1. **Who decides why and how the data is used?** That party is the controller. Whoever processes only on its behalf is a processor. An agency that builds and hosts a client's site is normally a processor for the client's customer data, and a controller for its own leads and staff. Most duties sit with the controller, so getting this wrong puts duties on the wrong party.
2. **Does the Act apply?** Yes if processing is wholly or partly in Sri Lanka, or the organisation is resident or incorporated there, offers goods or services to people there, or monitors their behaviour there (s.2). Nationality is irrelevant: foreign tourists' data handled in Sri Lanka counts. Purely personal or household use is out.
3. **Do other laws apply too?** Targeting EU or UK customers can trigger GDPR or UK GDPR. Flag it and do not assume PDPA work covers it. Banking, telecom and health have sector rules as well.
4. **What data is there?** Look for special categories: health, biometrics, ethnicity, religion, politics, sexual life, genetics, offences, and **any data about a child under 16**. These need a Schedule II ground as well as tighter handling. NIC numbers encode birth date and sex, and passports show more than most forms need.

Ask only for what you cannot find. With access to the code or site, look first.

## Mode summaries

### Audit
Scope, map the data, run the controls in `references/audit.md`, record evidence, rate, report. For a codebase, start with the scanner:

```bash
python3 -I scripts/pdpa_scan.py /path/to/project --format md
```

It only reads files, masks anything sensitive, and returns leads rather than verdicts. Confirm each lead by opening the code. It cannot see vendor settings, contracts, staff practice or production config, so list those as "not verified" and never as passes.

### Fix
Order: active exposure, then unlawful collection, then missing notices, then contracts and transfers, then records, then future-proofing. Each fix names the control ID, the change, the owner and how to prove it works. Ask before deleting production data, rotating live credentials or publishing legal text.

### Build
Before writing code, fill a small data table: field, purpose, lawful basis, retention, who sees it, where it is stored. A field with no purpose is not collected. Then apply the patterns in `references/engineering.md` and finish with its release checklist.

### Legal pages
Write from the real data map, never from a generic template. A notice describing things the system does not do is itself a transparency failure. Leave no placeholder in published text.

### Breach
Contain, preserve evidence, start the log with the time of awareness, assess risk, notify, fix. Work to 72 hours as the planning deadline. The duty to notify the Authority is `LAW`, while the 72-hour period is `DRAFT`.

## Output rules

- Every finding carries: control ID, status label, evidence (file and line, URL, or screenshot), risk, fix, owner, how to verify.
- Use four results: Pass, Partial, Fail, Not verified. Do not publish a single "% compliant" figure. It hides critical gaps and cannot be defended.
- Never certify or promise that someone "is PDPA compliant". Say what was checked, when, and what was found.
- Keep real personal data out of reports. Mask NICs, phones and emails in evidence.
- Write for the reader: plain words for owners, exact file references for developers.
- Structure audit reports with `assets/audit-report-template.md`.
- Offer notices in Sinhala, Tamil and English where the audience uses them, with a fluent human reviewing translations of legal text.

## When to call a lawyer

A breach with likely high risk to people or any regulator contact, special category data at scale, children's services, relying on a transfer exception in s.26(3), a dispute or refused request, signing processor or transfer agreements of real value, employee monitoring, or finance, health and telecom clients.

## Files

- `references/law-status.md` - what is in force, sources, change log, how to update
- `references/obligations.md` - duties section by section
- `references/audit.md` - control list, rating, fix order
- `references/engineering.md` - build patterns and release checklist
- `references/legal-pages.md` - what must be shown and where
- `references/vendors-transfers.md` - processors and cross-border data
- `references/breach-response.md` - incident playbook
- `references/rights-requests.md` - handling requests
- `references/maintain.md` - recurring calendar and triggers
- `assets/` - fill-in templates (privacy notice, processor agreement, transfer assessment, DPIA, processing record, breach notices, breach register, audit report)
- `scripts/pdpa_scan.py` - codebase scanner
