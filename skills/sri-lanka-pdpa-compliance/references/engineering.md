# Building PDPA-compatible systems

Examples use TypeScript, Prisma and PostgreSQL. The patterns carry over to NestJS, Laravel or anything else. Match the project's existing stack.

## 1. Start with the data table
| Field | Purpose | Basis | Special? | Retention | Who sees it | Where |
|---|---|---|---|---|---|---|

Questions that remove most risk:
- Can the feature work without the field? Can we ask later, or ask for less (age band, not birth date)?
- NIC or passport: is viewing it enough? If a copy is truly needed, when is it deleted?
- Is a free-text box inviting health or other sensitive details? Add a hint, or a specific field with consent.

Mark fields in the schema so tools can find them:
```prisma
model Booking {
  id          String   @id @default(uuid())
  customerId  String
  /// @pii purpose=booking basis=contract retain=policy:booking
  phone       String
  /// @pii special=health purpose=safety basis=consent retain=trip_end+30d
  dietaryNote String?
  deleteAfter DateTime
}
```

## 2. Consent that can be proved
```prisma
model ConsentEvent {
  id            String   @id @default(uuid())
  subjectId     String
  purpose       String   // one row per purpose, never "all"
  action        String   // GRANTED | WITHDRAWN
  noticeVersion String
  textShown     String   // exact words and language shown
  channel       String   // web | whatsapp | paper | phone
  createdAt     DateTime @default(now())
  @@index([subjectId, purpose, createdAt])
}
```
Append only; the latest event wins. Check it at the moment of use, in the sending job, not only when building the list. One unticked box per purpose. Withdrawing is as easy as agreeing. Do not use consent where contract is the honest basis: a booking cannot run without the name, so "consent" there is misleading.

## 3. Trackers
Load Meta Pixel, GA4, TikTok, heatmaps and similar only after the visitor's choice:
```tsx
'use client'
import Script from 'next/script'
export function Marketing() {
  const { marketing } = useConsent()   // false until chosen
  if (!marketing) return null
  return <Script id="pixel" src="/pixel-loader.js" strategy="afterInteractive" />
}
```
- Server-side events (Conversions API) must check the same choice. Hashing an email does not make it anonymous: the platform matches it back to a person.
- Accept and Reject equally visible; choice changeable from the footer.
- Embedded maps, videos, chat widgets and remote fonts also send data to vendors. Load on click, or self-host.
- Verify in the browser network tab with a clean profile: nothing to ad domains before the choice.

## 4. Retention that runs
Policy lives in one table, not in people's heads:

| Data | Suggested start point (GOOD) | Notes |
|---|---|---|
| Unconverted enquiries | 6-12 months | |
| Bookings, orders, invoices | As tax and company law requires | Confirm period with the client's accountant |
| ID or passport copies | Delete when the check or trip ends | |
| Health or dietary notes | Trip end + 30 days | |
| Chat transcripts | 6-12 months | |
| CCTV | About 30 days | |
| Application logs | 30-90 days | |
| CVs, unsuccessful | 6 months | |
| Suppression list | Keep minimal identifier | Needed to respect opt-outs |

These are starting points, not statutory periods. Run a daily job that deletes or truly anonymises, logs counts only, supports legal hold, and alerts on failure. Cover files, search indexes, caches, analytics and vendors. Backups: let them expire on a short cycle and replay the erasure list after any restore. Removing only the name is not anonymisation if phone, booking reference or rare details remain.

## 5. Access and isolation
- Check ownership on the server for every record. Hidden buttons are not access control.
- Multi-tenant: database-per-tenant or PostgreSQL row-level security; test that tenant A cannot read tenant B.
- Roles by need: a driver sees pickup name, place and phone, not the passport.
- Return explicit fields from APIs. Never pass whole database rows to client components.
- Log who viewed or exported sensitive records. MFA for admins. Session expiry.
- Files: private bucket, random keys, signed links lasting minutes, type and size checks.

## 6. Encryption and secrets
TLS everywhere, provider encryption at rest, field-level encryption (AES-256-GCM with keys outside the database) for NIC, passport, bank and health fields. For lookups on an encrypted field store an HMAC, not a plain hash: NICs and phones have few possible values and a plain hash can be reversed by guessing. Secrets live in a secret manager. In Next.js anything starting `NEXT_PUBLIC_` is public.

## 7. Logs and errors
```ts
const logger = pino({ redact: {
  paths: ['req.headers.authorization','req.headers.cookie','*.phone','*.email','*.nic','*.passport','*.password'],
  censor: '[redacted]' } })
```
Laravel: mask through a Monolog processor and `$dontFlash`. Turn off default personal data in Sentry or similar and scrub request bodies. Keep personal data out of URLs: they end up in logs, history and ad platforms.

## 8. Rights tooling
Build three functions early: `findSubject`, `exportSubject`, `eraseSubject`. Keep a registry where each module declares what it holds, so new tables cannot be forgotten, and add a test that fails when a `@pii` model is not registered. Admin needs: request log, due date, identity check result, decision, reason.

## 9. WhatsApp, Messenger, Instagram commerce
- The merchant is normally the controller, the platform builder a processor. Meta's role varies by product, so check its current terms.
- First reply or profile links to the privacy notice: "We use your details to handle your order. Privacy: link".
- Do not ask for NICs, card numbers or health details in chat. Use a secure form.
- Keep service messages and marketing separate. STOP works at once and syncs across channels.
- Staff phones: business account, screen lock, 2-step verification, no cloud backup to personal accounts, removal when staff leave.

## 10. AI features
- Sending chats to a model provider is sharing with a vendor, and usually a transfer abroad. Cover contract, notice and transfer instrument.
- Strip identifiers the task does not need before the call. Use settings or contract terms with no training on your data and short retention.
- Tell people they are dealing with AI. Give a human route for decisions that matter (s.18 PENDING; disclosure of automated decisions is LAW through Schedule V).
- Separate tenants in prompts, vector stores and memory. Embeddings of personal data are still personal data, so erase them too.
- Profiling or scoring customers: do a DPIA first.

## 11. Detecting breaches
Alert on: bulk export or unusual read volume, repeated failed logins, new admin, public bucket, disabled logging, secrets found in the repo. Give staff one simple route to report. Keep access logs long enough to investigate.

## Release checklist
- [ ] Data table complete; no unexplained field
- [ ] Lawful basis recorded; Schedule II ground for special and under-16 data
- [ ] Notice updated and shown at the collection point
- [ ] Consent opt-in, provable, withdrawable
- [ ] No tracker before choice, checked in the network tab
- [ ] Cross-user and cross-tenant access tests pass
- [ ] No personal data in logs, URLs or repo
- [ ] Deletion job tested, including files and vendors
- [ ] Vendors listed, contracted, transfer covered
- [ ] DPIA decision recorded
- [ ] Alerts and backup restore tested
- [ ] Processing record updated
