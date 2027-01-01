# Breach response

Use for any loss, leak, wrong recipient, hack, ransomware, stolen phone, exposed link or account takeover involving personal data. Act first, perfect the paperwork later.

**Status.** Duty to notify the Authority: LAW, s.23. Form, risk threshold, 72 hours and individual notices: DRAFT at 1 Jan 2027. Check https://www.dpa.gov.lk/guidelines for final rules now, while someone else contains. If still draft, follow the draft as the sensible standard and notify without delay. Absence of final rules is not a reason to stay silent.

## First hour
1. Write down the time you became aware, who told you, and what is known. This starts the clock. Under the draft, a processor's awareness can count too.
2. Name one incident lead. Use a channel the attacker cannot read.
3. **Contain without destroying evidence.** Take snapshots, export logs, capture screenshots, then:
   - Leaked key: rotate it, then check its use. Deleting it from git is not enough.
   - Hacked account: end all sessions, reset password, check MFA, recovery email, forwarding rules, connected apps and API tokens.
   - Exposed database or bucket: close public access, keep access logs.
   - Malware or ransomware: isolate from the network, do not wipe or power off if avoidable, protect backups.
   - Lost phone or laptop: remote lock or wipe (note time and encryption state), end sessions.
   - WhatsApp takeover: re-register the number, turn on two-step verification, warn contacts.
   - Wrong recipient: recall, ask for deletion, get written confirmation.
4. Tell the owner or directors. If you are a **processor**, tell the controller now; it decides on notification.

Do not attack back, pay a ransom without legal and police advice, delete logs, announce guesses, or ask staff to keep quiet.

## First 24 hours
- Scope: which systems, period, categories of data, how many people, children or special data, whether data was viewed, copied or posted.
- Root cause, and whether access is really closed.
- Call legal counsel, and insurer if covered.
- Report to Sri Lanka CERT (101, report@cert.gov.lk) for cyber incidents, and police for crime. These do not replace notifying the Authority.
- Check other duties: client contracts, bank or payment provider, telecom or finance regulator, GDPR or other foreign authorities if their residents are affected (GDPR has its own 72-hour rule).

## Assess the risk to people
Judge harm to the individuals, not to the company.

Consider: identity theft, fraud, financial loss, discrimination, reputational harm, loss of confidentiality, loss of control, physical danger. Then the sensitivity and amount of data, ease of identifying people, who has it, how long, and safeguards.

| Level | Example | Authority | Individuals |
|---|---|---|---|
| Low | Strongly encrypted laptop lost, key safe; data already public; quickly restored with no outside access | Draft: not required. Log the reason | No |
| Risk | Names, phones and bookings accessed | Yes | Consider; useful if they can protect themselves |
| High | NIC or passport copies, passwords, bank, health, children's data, live location, or data already misused | Yes | Yes, draft: same time as the Authority |

In doubt, notify. Self-reporting, mitigation and cooperation are penalty factors in s.39 once Part VII starts.

## By 72 hours: notify the Authority
Fill `assets/breach-notice-authority.md`. Contents under the draft: timing and nature, categories of people and data, approximate numbers, contact, likely consequences, risk assessment summary, how individuals will be told, measures taken and planned, signed certification.

- Incomplete facts: send what is known, say what is uncertain, follow with an update.
- Late: send anyway and give reasons.
- Channel: no dedicated breach channel was found on the Authority's site at 1 Jan 2027. Check the site, then call +94 112 697 241 and ask for the secure method. Otherwise email info@dpa.gov.lk **without** attaching raw personal data, and keep proof of sending.

The user must approve and send. Prepare the notice; do not submit it yourself.

## Tell the individuals
Fill `assets/breach-notice-individuals.md`. Plain words, in their language: what happened, what data, what may happen, what you did, what they should do now, whom to contact. Email, SMS, WhatsApp, call or post. Use public notice only where direct contact is not feasible or disproportionate.

- Do not hide it in marketing, blame the customer, or say "no evidence of misuse" when you have not looked.
- Warn about follow-up scams, and never ask for a password or card details in the message.
- If the company's own email or WhatsApp was hacked, use a different channel.
- If police ask you to delay, get it in writing and have counsel advise.
- Send a copy to the Authority (draft rule).

## Recover and learn
Fix the cause, verify, restore cleanly, replay the erasure list after restoring backups, and watch for return. Within two weeks hold a no-blame review: timeline, cause, what worked, actions with owners. Update the processing record, DPIA, contracts and training. Enter **every** incident in `assets/breach-register.csv`, including those not notified, with the reasoning.

## Prepare before it happens
- [ ] Incident lead and deputy, with phone numbers held offline
- [ ] Contacts: lawyer, host, Meta, payment provider, CERT, Authority
- [ ] Admin access list and how to revoke each
- [ ] Logs kept and alerts tested
- [ ] Draft notices in Sinhala, Tamil and English
- [ ] Vendor contracts with 24-hour alert
- [ ] One-hour practice each year: "a staff phone with customer WhatsApp chats was stolen"
