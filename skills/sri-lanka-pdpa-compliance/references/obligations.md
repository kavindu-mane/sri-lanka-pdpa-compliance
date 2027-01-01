# Obligations, section by section

Paraphrased from the Act as amended. Labels: LAW, DRAFT, PENDING, GOOD.

## Definitions that decide cases (s.56)
- **Personal data**: anything that identifies a person directly or indirectly, including name, ID number, financial data, location, online identifier. IP addresses, device IDs, WhatsApp numbers and ad click IDs should be treated as personal data.
- **Special categories**: race or ethnicity, politics, religion or philosophy, genetics, biometrics used to identify, health, sex life or orientation, offences and convictions, **data relating to a child**.
- **Child**: under 16.
- **Financial data** is defined but is not in the special category list. Still treat it as high risk.
- **Consent**: freely given, specific, informed, unambiguous, by written declaration or affirmative action. Pre-ticked boxes and silence fail.
- **Breach**: any act or omission causing accidental or unlawful destruction, loss, alteration, disclosure of or access to personal data. Lost data counts, not only stolen data.
- **Processor**: separate from the controller. Employees are not processors.

## Part I: processing (LAW)

**s.5 Lawful basis.** Pick one Schedule I ground per purpose, and record it:
- (a) consent
- (b) contract with the person, or steps they asked for before one
- (c) legal obligation under written law
- (d) emergency to life, health or safety
- (e) public interest task or official power
- (f) legitimate interests, unless the person's interests override, especially for children. Schedule I names examples: existing client relationships, uses a person would reasonably expect, strictly necessary fraud prevention, strictly necessary network security

**Special categories** need a Schedule II ground: consent for specified purposes (parent or guardian for a child), employment or social security duties under law, emergency where the person cannot consent, data the person manifestly made public, legal claims, written law or public interest with safeguards, care by a health professional, archiving or research under law. Contract and legitimate interests are **not** on this list. So a tour company storing medical or allergy details normally needs explicit consent.

**Consent conditions (Schedule III).** You can prove it; it is separate from other terms; plain and accessible; not bundled into a service that does not need it; the person is told beforehand that they can withdraw.

**s.6 Purpose**: specified, explicit, legitimate; no incompatible reuse.
**s.7 Minimisation**: adequate, relevant, proportionate.
**s.8 Accuracy**: keep up to date; correct or erase wrong data without undue delay. This applies now, before Part II starts.
**s.9 Retention**: identifiable only as long as the purpose needs.
**s.10 Security**: appropriate technical and organisational measures. The Act names encryption, pseudonymisation, anonymisation and access controls.
**s.11 Transparency**: give Schedule V information, in writing or electronically, concise and easy to find. See `legal-pages.md`.

**s.12 Data Protection Management Programme**: every controller, whatever its size, scaled to what it does:
records showing how ss.5-11 are met; safeguards based on DPIAs; built into governance; internal oversight; a way to receive complaints, run inquiries and **detect breaches**; periodic review; a way to support people using their rights.

Minimum for a small business: one responsible person, processing record, privacy notice, retention table, vendor list, breach plan and register, request procedure, short staff training, yearly review.

## Part II: individual rights (PENDING)
ss.13 access, 14 withdraw consent or object, 15 rectify, 16 erase, 18 review of solely automated decisions, 19 appeal. See `rights-requests.md`.
What already applies through Part I: telling people about withdrawal (Sch. III), listing rights and the complaint route in the notice (Sch. V), correcting wrong data (s.8), deleting unneeded data (s.9), having a process to support rights (s.12(1)(h)).

## Part III: controllers and processors (LAW, details often DRAFT)

**s.20 DPO.** Required for ministries and government departments, and for anyone (controller **or processor**) whose core activities are: regular and systematic monitoring at prescribed scale; special category processing at prescribed scale; or processing in categories the Authority identifies by guideline as risky. Publish contact details and give them to the Authority. May be shared within a group, and may be outsourced.
- DRAFT scale test: 25,000 or more people (now or within 12 months), 20 or more people doing the processing, plus volume, range, geography, frequency, duration. DRAFT qualifications: relevant degree and good knowledge of data protection law.
- Scales are not finally prescribed. If not clearly required, record the reasoning and name a privacy contact (GOOD). Do not call that person "DPO" unless they do the s.20(5) duties.

**s.21 Controllers** use only processors with suitable safeguards, bound by contract covering subject matter, duration, nature, purpose, data types, categories of people and controller duties. Joint controllers are jointly responsible.

**s.22 Processors** act only on written instructions, bind staff to confidentiality, allow audits on written request, and erase or return data on written instruction at the end. Same terms flow to sub-processors, and the processor stays liable. A processor that decides its own purposes is treated as a controller.

**s.23 Breach.** Controller must notify the Authority in the form, manner and time set by rules. Rules are DRAFT. See `breach-response.md`.

**s.24 DPIA** before: (a) systematic and extensive evaluation of personal data, including special categories and profiling; (b) systematic monitoring of public areas or telecom networks (CCTV, Wi-Fi tracking); (c) anything set by rules. Cover impact and safeguards, involve the DPO, redo when method, technology or process changes, hand over on the Authority's written request.
- DRAFT: 5x5 likelihood and impact score; 10 or more means do one.
- GOOD: also do one for AI chat on customer messages, credit or trust scoring, children's services, biometrics, large location tracking.

**s.25** If the DPIA shows likely harm, mitigate before processing. Consult the Authority where it concerns national security, public order or public health.

**s.26 Transfers abroad.** See `vendors-transfers.md`.

## Part IV: marketing messages (PENDING)
s.27: prior consent for promotional messages by post, telecom, electronic or similar; free opt-out explained at collection and in every message; say what the message is and who sent it.
Until it starts, marketing still needs a Part I lawful basis and a clear notice (LAW). Telecom rules and WhatsApp, Meta and SMS gateway policies apply separately. Recommendation: work to s.27 now.

## Part VII: penalties (PENDING)
See `law-status.md`.
