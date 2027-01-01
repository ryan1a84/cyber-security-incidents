# [Deep Analysis] Weverse payment information API breach (423,000 accounts)

> Incident record: [INC-2026-0906-WEVERSE](../../Korea/2026/INC-2026-0906-WEVERSE_EN.md) · Written as of 2026-12-15

| Field | Value |
|---|---|
| Impact Scale | Large (422,584 records by account ID. Direct identifiers, passwords and card numbers excluded) |
| Attack Cost | Low (inferred) (bulk collection via a single externally exposed API. Vulnerability type undisclosed) |
| Evidence level | Medium: the CEO-signed notice matches press and security vendor reports. Vulnerability type and breach period undisclosed |
| Threat Actor | Unknown. The company describes it only as an 'external actor' |

Evidence tags: [Official] announcements by the affected organization or authorities, [Reported] facts observed in press reports and security vendor reports, [Claimed] claims by attackers or third parties (not verified), [Inferred] judgments by a source or by this document. Impact scale and evidence level are recorded separately.

## 1. Key Findings

**Confirmed**
- On the night of 9.6 a notice was posted in the name of CEO Yang Ju-il (양주일), and 422,584 records by account ID were leaked [Official] (company notice as relayed by SBS Biz).
- Weverse did not find it on its own. It learned of it through an external tip that came via KISA [Reported] (Dealsite).
- The target was an API that processes payment information [Reported] (Bitdefender).
- The company acknowledged shortcomings in its work processes, saying "recognition of the damage and follow-up response did not proceed quickly" [Reported] (Dealsite).
- Leaked items are internal identification numbers and payment metadata. It said passwords, names, contacts and full card information were excluded [Official] (company explanation as relayed by Bitdefender).
- The company asked the attacker to return the personal data and said it would pursue legal liability [Official] (SBS Biz).

**Unconfirmed**
- The start and duration of the breach were not disclosed. The occurrence date in the incident record is also 'Undisclosed'.
- The type of API vulnerability (missing authentication, missing object-level authorization, parameter tampering, etc.) was not disclosed.
- It is unknown whether the tipster was the attacker or a third party who saw the data.
- There are no results from the authorities' investigation yet [Reported] (Money Today: "authorities are investigating").

**This document's assessment**
- The follow-up measures include "removing internal identifiers from externally exposed data" [Official] (Bitdefender). It appears that internal identification numbers were exposed in client responses and that the payment API could be queried with those values [Inferred].
- The scale of 420,000 records appears to be the result not of one or two calls but of repeated lookups while changing identifier values. Missing object-level authorization (IDOR-type) is the most likely cause [Inferred].
- The company notice's promise of a "full review of externally exposed APIs" signals that a list of externally exposed APIs was not maintained before the incident [Inferred].

## 2. Timeline

- **Unknown:** External actor collects data through the payment information API. Timing undisclosed
- **9.3:** KISA, having received an external tip, contacts Weverse [Reported] (Bitdefender)
- **9.4:** Weverse reports to KISA and begins notifying users [Reported] (Bitdefender)
- **9.6 night:** Notice in the CEO's name, 422,584 records disclosed [Official] (SBS Biz)
- **9.7:** SBS Biz and Bitdefender report [Reported]
- **9.13:** Dealsite reports detection via external tip and the admission of delayed response [Reported]
- **9.28:** Money Today reports it together with Musinsa and Gangnam Unni as API leak cases [Reported]

Detection path: external tip → KISA → company. Not caught by in-house monitoring [Reported] (Dealsite).

## 3. Attack Techniques

| Stage | Details | ATT&CK | Evidence |
|---|---|---|---|
| Reconnaissance | Identify internal identification numbers and API paths from app/web responses | T1595 | [Inferred] judged from follow-up measures |
| Initial access | Abnormal access to the payment information processing API | T1190 | [Reported] Bitdefender, Money Today |
| Collection | Collect payment metadata for about 420,000 accounts | T1119 | [Inferred] judged from scale |
| Exfiltration | Take collected data outside | T1041 | [Inferred] judged from return request |

- Money Today summarized that the three cases of Weverse, Musinsa and Gangnam Unni "all share the trait that personal data leaked through APIs" [Reported].
- The same article pointed to APIs that "check only login information and do not properly verify permission to view personal data". It did not state whether this explanation applies to Weverse [Reported].
- The company notice described the cause only as a "service security vulnerability" and an "abnormal attack" [Official] (SBS Biz).
- No source specified ATT&CK. All mappings in the table are this document's own.

## 4. Threat Actor

- The company described the actor only as an 'external actor' [Official] (SBS Biz).
- Making a return request may mean the company had a means of contacting the actor. There is no public evidence [Inferred].
- No source gave grounds for attribution, so this document does not attribute either.
- HYBE Group's October employee data leak (an external solution integrated with electronic approval) is a separate incident [Reported] (report Chapter 2).

## 5. Impact

- 422,584 records by account ID [Official] (SBS Biz, Dealsite and Bitdefender agree)
- Items [Reported] (SBS Biz, Bitdefender): internal identification number, payment method type, PG company name, currency, purchase amount, cancellation amount, purchase date/time, purchase status, refund date/time
- SBS Biz reports that the payment items were classified as general information, not personal data [Reported]. The company said the internal identification number "cannot be used externally" [Official].
- The company explained that payment forgery or unauthorized transfers would be difficult with the leaked information alone [Official] (Bitdefender).
- The 'Large' impact scale is based on record count (100,000 or more). By item sensitivity alone, it is lower than financial or resident registration number leaks [Inferred].

Fan platform account perspective [Inferred]:
- When purchase amounts and times leak grouped by account, 'big-spending fans' are revealed. They become priority targets for targeted phishing and account takeover.
- Impersonation messages using real purchase history, such as "refund/cancellation processing", as bait become easier. Bitdefender also advised caution about unexpected refund or cancellation requests [Reported].
- If other APIs also use the internal identification number as a key, it could be reused for secondary lookups. The company said it 'cannot be used externally', but this has not been verified.

## 6. Detection and Prevention Recommendations

**Development**
- For payment and purchase history APIs, verify on the server that the requested object belongs to the logged-in account.
- Do not expose sequential internal identifiers to clients. Replace them with separate, unguessable IDs for external use.
- Keep only the response fields the screen needs. Check whether there is any reason to expose even PG company names and refund times.

**Operations**
- Keep the list of externally exposed APIs continuously updated from gateway logs. Raise an alert when an undocumented path is called.
- Set a detection rule on the number of distinct identifier values looked up per account/token. Normal users only view their own payment history.
- Have an owner and procedure that can block the relevant API within the same day of receiving an external tip or a KISA contact.

**Management**
- For fan platforms with payment features, designate payment-area APIs as a separate security review target.
- Run a bug bounty or a standing reporting channel so external tips come in directly before going through KISA.

## 7. Sources

- SBS Biz, HYBE fan platform Weverse leaks 420,000 personal data records (2026.9.7): https://biz.sbs.co.kr/amp/article/20000333058
- Dealsite (딜사이트), HYBE's Weverse leaks 420,000 personal data records…belatedly confirmed via external tip (2026.9.13): https://dealsite.co.kr/articles/168756
- Bitdefender, Weverse data breach affects 422,584 user accounts (2026.9.7): https://www.bitdefender.com/en-us/blog/hotforsecurity/weverse-data-breach-422584-users
- Money Today (머니투데이) (posted on Supple), Musinsa, Gangnam Unni, Weverse: 'this' was breached (2026.9.28): https://supple.kr/news/cmul7y9r6000m50cgcziuqb0l
- Report: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.2, 4.5
