# Vendors and data leaving Sri Lanka

Nearly every modern stack sends data abroad: cloud hosting, managed databases, email, analytics, Meta, Google, AI APIs, help desks. Sri Lanka does not ban this. It requires a proper instrument (s.26, Directives No. 1 of 2026).

## Vendor procedure
1. List each vendor: data, purpose, role, hosting country, sub-processors, contract link, end-of-contract deletion.
2. Decide the role. Processor: acts on your instructions. Separate controller: uses data for its own purposes (many ad platforms, banks, OTAs, airlines). Read the vendor's terms, as roles vary by product.
3. Processors: sign a contract with the terms below. `assets/processor-agreement-template.md` for your own; for large vendors, accept their data processing terms and record gaps.
4. Abroad: choose a transfer route.
5. Put vendor and country in the notice and the processing record.

## Contract terms
LAW (ss.21-22): subject matter, duration, nature, purpose, data types, categories of people, controller duties; written instructions only; staff confidentiality; audits on written request; erase or return at the end on written instruction; same terms for sub-processors; processor liable for them.
GOOD: breach alert within 24 hours, security annex, sub-processor approval or notice, help with rights requests and DPIAs, no own use of data, hosting locations, cooperation with the Authority. The draft breach clock can start when the **processor** becomes aware, so a slow vendor uses up the controller's time.

## Transfer routes (LAW)
s.26(1): the transferring party must still meet the processing duties and ss.20-25.
s.26(2): adopt one of five instruments:

| Instrument | Typical use | Condition |
|---|---|---|
| Binding corporate rules | Group companies | Directive 4 |
| Agreement | Vendor contract | Directive 4 |
| Code of conduct | Industry scheme | Directive 4 |
| Certification | Global CBPR, Europrivacy, accredited EU, Swiss or UK schemes, similar | Directive 4 |
| Cross-border impact assessment | Large vendors with fixed terms | Directive 5 |

**Directive 4**: written, binding and enforceable obligations matching the controller's or processor's duties under the Act, **and** expressly enforceable rights for the individuals.
**Directive 5**: assess the destination's written law and its enforcement, plus the recipient's binding commitments. It must reasonably conclude that together they give appropriate safeguards and remedies.
**Directive 7**: where data goes on for further processing to a foreign recipient the Act may not reach, the board (or equivalent) must ensure necessary steps are taken and receive an annual report on them.
**Directive 9**: give the Authority a copy of the instrument relied on, where applicable. No deadline is stated. Ask the Authority how it wants them delivered and keep proof.
No prior approval requirement was found in the Directives.

### Practical reading (this skill's view, confirm for valuable or sensitive data)
- Standard vendor terms are usually written around GDPR. They may not mention Sri Lanka or give Sri Lankan individuals enforceable rights, so do not assume they satisfy Directive 4. An assessment under Directive 5 that relies on those terms is often the more workable route. Use `assets/transfer-assessment-template.md`.
- One assessment per vendor and country pair. Reuse the country section.
- Choosing a region does not end the question: support access from elsewhere and sub-processors may be further transfers.

### Exceptions, s.26(3)
Explicit consent after being told the risks; needed for a contract with the person or steps they asked for; legal claims; public interest; emergency; data only passing through Sri Lanka; other prescribed conditions. Good for one-off needs, such as sending a guest's name to a foreign airline they asked you to book. Weak for routine hosting. Record why it applies.

### Public sector clients
Public authorities may use foreign cloud with an instrument, except for data categories restricted by regulation (s.26(4)-(5)). Check whether any have been prescribed.

## Common stack prompts
| Vendor type | Ask |
|---|---|
| Hosting and database | Region, backups region, encryption, support access, deletion time |
| Meta Pixel, Conversions API, custom audiences | Basis, consent gate, notice, separate controller terms |
| WhatsApp Business | Platform vs app, solution provider in the middle, chat storage |
| Analytics | IP handling, retention setting, ad features off |
| AI APIs | Training use, retention, region, sub-processors |
| Email and SMS | Opt-out sync, log retention |
| Payment gateway | Hosted page, so card data never touches your server |
| Freelancers and agencies | Same contract duties, own accounts, access removed at the end |
