# Audit and fix

## Process
1. **Scope.** Entity, role (controller, processor, both), sites, apps, channels (WhatsApp, Facebook, Instagram, phone, paper), audience countries, date. Record what you could not access.
2. **Recheck law status** (Step 0 in SKILL.md).
3. **Map the data.** Follow each item: collected where, stored where, seen by whom, sent to which vendor and country, deleted when. Save in `assets/processing-record.csv`. Informal stores are where small businesses fail: staff phones, WhatsApp chats, shared Google Sheets, CSV exports, email inboxes, old hosting.
4. **Collect evidence.**
   - Code: run `scripts/pdpa_scan.py`, then read schemas, forms, API responses, logs, env handling.
   - Live site, as an ordinary visitor: network requests before and after any consent choice, cookies set, form fields and nearby text, footer links, HTTPS. Do not probe for vulnerabilities, log in to others' accounts or submit fake bookings without written permission.
   - People and papers: contracts, access lists, retention practice, past incidents.
5. **Test the controls** below.
6. **Rate and report** with `assets/audit-report-template.md`.
7. **Fix and retest.** A finding closes on evidence, not on "done".

## Controls

### GOV Governance
| ID | Check | Basis |
|---|---|---|
| GOV-1 | Controller or processor role is identified for each activity | LAW s.56, ss.21-22 |
| GOV-2 | Named person is responsible; oversight exists | LAW s.12 |
| GOV-3 | Written management programme, sized to the business | LAW s.12 |
| GOV-4 | Processing record is complete and current | LAW s.12(1)(a) |
| GOV-5 | DPO need assessed and recorded; if required, appointed, published, sent to Authority | LAW s.20 (scale DRAFT) |
| GOV-6 | Staff trained; confidentiality signed | LAW s.12, s.22 for processors |
| GOV-7 | Complaints can be received and are tracked | LAW s.12(1)(f) |

### LAW Lawfulness
| ID | Check | Basis |
|---|---|---|
| LAW-1 | Each purpose has one recorded Schedule I basis | LAW s.5 |
| LAW-2 | Special category and under-16 data has a Schedule II ground | LAW s.5 |
| LAW-3 | Consent is opt-in, separate, specific, unbundled | LAW Sch. III |
| LAW-4 | Consent is provable: who, when, what text, which channel | LAW Sch. III(a) |
| LAW-5 | Withdrawal is explained before consent, and works | LAW Sch. III(d) / PENDING s.14 |
| LAW-6 | Legitimate interest use has a short written balancing note | GOOD |
| LAW-7 | No reuse for incompatible purposes (e.g. bookings into ad audiences) | LAW s.6 |

### NOT Notices
| ID | Check | Basis |
|---|---|---|
| NOT-1 | Notice has every applicable Schedule V item | LAW s.11 |
| NOT-2 | Reachable from every page and given at each collection point, including WhatsApp and offline | LAW s.11 |
| NOT-3 | Notice matches what the system really does | LAW s.11 |
| NOT-4 | Data from third parties: person told within a month, or at first contact or first disclosure if sooner | LAW Sch. V(4)-(5) |
| NOT-5 | Plain language, in languages the audience uses | LAW s.11 (intelligible) / GOOD (languages) |
| NOT-6 | Trackers disclosed; non-essential ones wait for a choice | LAW ss.5, 11 for a basis and disclosure; opt-in banner is GOOD, see `legal-pages.md` |

### MIN Minimisation, accuracy, retention
| ID | Check | Basis |
|---|---|---|
| MIN-1 | Every field is needed; NIC, passport and birth date justified | LAW s.7 |
| MIN-2 | People can get wrong data corrected | LAW s.8 |
| MIN-3 | Retention period per data type, with reason | LAW s.9 |
| MIN-4 | Deletion actually runs, including exports, chats, files and vendors | LAW s.9 |
| MIN-5 | No real personal data in test, demo or repo | LAW ss.7, 10 |

### SEC Security
| ID | Check | Basis |
|---|---|---|
| SEC-1 | HTTPS everywhere; encryption at rest for databases, files, backups | LAW s.10 |
| SEC-2 | Least-privilege access, MFA on admin, hosting, email, Meta, WhatsApp | LAW s.10 |
| SEC-3 | No shared accounts; leavers removed the same day | LAW s.10 |
| SEC-4 | Authorisation on every record (no reading others' data by changing an ID); tenant isolation | LAW s.10 |
| SEC-5 | No secrets in code or client bundle; rotation possible | LAW s.10 |
| SEC-6 | No personal data in logs, URLs, analytics or error trackers | LAW ss.7, 10 |
| SEC-7 | ID scans and uploads are private, with expiring links | LAW s.10 |
| SEC-8 | Passwords hashed with Argon2id or bcrypt; card data only at the payment provider | LAW s.10 |
| SEC-9 | Patching, tested backups, access logs on sensitive data | LAW s.10 |

Section 10 asks for "appropriate" measures. These are this skill's reading of it, not a statutory list.

### VEN Vendors and transfers
| ID | Check | Basis |
|---|---|---|
| VEN-1 | Vendor list: role, data, country, contract | LAW ss.12, 21 |
| VEN-2 | Processor contract has the s.21 and s.22 terms | LAW |
| VEN-3 | Each transfer abroad has a directive instrument or a documented s.26(3) exception | LAW s.26 |
| VEN-4 | Copy of the instrument given to the Authority where applicable | LAW Directive 9 |
| VEN-5 | Annual board report where Directive 7 applies | LAW Directive 7 |
| VEN-6 | Sub-processors covered by the same terms | LAW s.22(3) |

### RIS Risk
| ID | Check | Basis |
|---|---|---|
| RIS-1 | DPIA done before s.24 processing | LAW s.24 |
| RIS-2 | Harm mitigated before launch | LAW s.25(1) |
| RIS-3 | Automated decisions and profiling disclosed with meaningful logic | LAW Sch. V(1)(m) |

### BRE Breach
| ID | Check | Basis |
|---|---|---|
| BRE-1 | Breaches can be detected (alerts, logs, staff know whom to tell) | LAW s.12(1)(f) |
| BRE-2 | Written plan, contacts, decision maker and deputy | LAW s.23 / GOOD |
| BRE-3 | Able to notify Authority within 72 hours | DRAFT |
| BRE-4 | Register of all breaches, including unreported ones | DRAFT / GOOD |
| BRE-5 | Vendors must alert quickly (24 hours suggested) | GOOD |
| BRE-6 | Plan rehearsed yearly | GOOD |

### RIG Rights
| ID | Check | Basis |
|---|---|---|
| RIG-1 | Process exists to support rights | LAW s.12(1)(h) |
| RIG-2 | One person's data can be found, exported, corrected, erased across all systems | PENDING ss.13-16 |
| RIG-3 | One-month reply can be met and tracked | PENDING s.17 |
| RIG-4 | Identity checked without collecting more than needed | PENDING s.17(4) |

### MKT Marketing
| ID | Check | Basis |
|---|---|---|
| MKT-1 | List has a recorded basis and source; no bought lists | LAW ss.5, 11 |
| MKT-2 | Consent before promotional messages | PENDING s.27, recommended now |
| MKT-3 | Free opt-out in every message; suppression list honoured everywhere | PENDING s.27, recommended now |
| MKT-4 | Customer lists uploaded to ad platforms only if disclosed, with a basis, and with transfer covered | LAW ss.5, 6, 11, 26 |

## Rating

| Severity | Use when | Target |
|---|---|---|
| Critical | Personal data is exposed now, or special category data has no protection or basis | Today |
| High | In-force duty clearly missing with real risk to people | 7-14 days |
| Medium | In-force duty partly met, or limited risk | 30 days |
| Low | DRAFT, PENDING or GOOD item | 90 days or before commencement |

A PENDING or DRAFT gap is not a breach of law today. Rate it Low or Medium and say why. If the audit itself uncovers an exposure, stop, tell the user at once, and switch to `breach-response.md`. Do not leave it for the report.

## Fix order
1. Stop exposure: close public buckets, open admin pages, leaked keys (rotate, do not only delete), cross-account access.
2. Stop unlawful intake: remove needless fields, pre-ticked boxes, trackers with no basis.
3. Publish a true privacy notice and form notices.
4. Vendor contracts and transfer instruments.
5. Processing record, retention table, deletion jobs (take a verified backup decision and owner approval before the first bulk delete).
6. Breach plan, register, training.
7. Rights tooling and marketing preferences.
