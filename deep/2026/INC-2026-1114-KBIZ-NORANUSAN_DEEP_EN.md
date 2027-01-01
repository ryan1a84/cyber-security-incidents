# [Deep Analysis] Korea Federation of SMEs (중소기업중앙회) Yellow Umbrella (노란우산) website lookup screen leak

> Incident record: [INC-2026-1114-KBIZ-NORANUSAN](../../Korea/2026/INC-2026-1114-KBIZ-NORANUSAN_EN.md) · Written as of 2026-12-15

| Field | Value |
|---|---|
| Impact Scale | Large (about 362,000 people, including bank account numbers, business registration numbers and payment history) |
| Attack Cost | Low (inferred) (appears to be repeated lookups on the website lookup screen) |
| Evidence level | Medium: two Korea Federation of SMEs notices carried by two outlets. Defect type of the lookup screen undisclosed |
| Threat Actor | Unknown. No attribution announcement or claim |

Evidence tags: [Official] announcements by the affected organization or authorities, [Reported] facts observed in press reports and security vendor reports, [Claimed] claims by attackers or third parties (not verified), [Inferred] judgments by a source or by this document. Impact scale and evidence level are recorded separately.

## 1. Key Findings

**Confirmed**
- An unauthorized outsider accessed the Yellow Umbrella website abnormally [Official] (Korea Federation of SMEs, cited by MTN and Etoday).
- A detailed inspection by an external specialist organization confirmed "the fact that an unauthorized third party looked up and leaked customer personal data and contract information" [Official] (Etoday).
- As follow-up measures, it blocked the attacking IPs and strengthened "access control on the personal data lookup screen" [Official] (Etoday, MTN).
- The scale grew by 157,000 people, from about 205,000 in the first report to about 362,000 [Official] (Etoday).
- This is about 18.8% of the 1.92 million active subscribers. The article wrote "about one in five subscribers" [Reported] (Etoday).

**Unconfirmed**
- How the lookup screen was breached was not disclosed. It is unknown whether it was unauthenticated lookup, identifier tampering (IDOR) or a stolen account.
- The attack period (start to blocking time) and number of lookup requests were not disclosed.
- The number of attacking IPs and whether they were overseas IPs were not disclosed.
- The date of abnormal access differs by source. The first notice says the 11th, Etoday (11.18) says the 10th [Reported] (MTN, Etoday).
- The number of resident registration number digits leaked also differs. The first notice says the first 7 digits, Etoday says the first 6 digits [Reported] (MTN, Etoday).
- Whether a police investigation was requested is not in either source.

**This document's assessment**
- The follow-up measure was specifically aimed at the "lookup screen". We take this to mean that other people's contracts could be looked up on that screen [Inferred].
- At a scale of 360,000 people, this was automated repeated lookup, not a person viewing by hand [Inferred].
- The scale grew 1.8 times after the first report. The scope of initial log analysis appears to have been narrow [Inferred].

## 2. Timeline

- **11.10 or 11.11:** Abnormal access to the website by an unauthorized outsider [Official] (Etoday says the 10th, the first notice the 11th)
- **11.14:** Website notice announcing "suspected signs of third-party lookups", listing 7 suspected items [Official] (MTN)
- **11.14:** Reported possible leak of about 205,000 people to the Personal Information Protection Commission (PIPC) [Official] (Etoday). Breach incident reported to KISA [Official] (MTN)
- **11.18:** Notice of detailed inspection results. Official announcement of leak of about 362,000 people [Official] (Etoday)

- At the time of the first notice, it said "whether data was actually looked up and which items may vary depending on investigation results" [Official] (MTN).
- The disclosure date was corrected to the first notice date, 11.14 (2026-12-15). The earlier record listed the access date 11.10 as the disclosure date.

## 3. Attack Techniques

| Stage | Details | ATT&CK | Evidence |
|---|---|---|---|
| Initial access | Unauthorized outsider abnormally accesses the Yellow Umbrella website | T1190 | [Official] MTN, Etoday |
| Collection | Look up customer and contract information via the personal data lookup screen | T1119 | [Official] Etoday. Automation is [Inferred] |
| Exfiltration | Data on about 362,000 people taken out | T1041 | [Official] scale. Channel is [Inferred] |
| Response | Attacking IPs blocked, attack logs analyzed, lookup screen access control strengthened | N/A | [Official] Etoday |

- Leaked items differed by customer [Official] (Etoday). Response items appear to have differed by screen or lookup unit [Inferred].
- It said the back digits of resident registration numbers were "managed with encryption that cannot be decrypted" and did not leak [Official] (MTN).
- IP blocking was cited as the first measure. Bulk lookups may have come from a small number of IPs [Inferred].
- No source mentioned credential stuffing or brute force. There is currently no basis for viewing it as an account attack [Inferred].
- No source specified ATT&CK. T1190 is the incident record's inferred mapping; T1119 and T1041 are this document's mappings.

## 4. Threat Actor

- We found no attribution announcement, attacker claim or report of dark web sale posts.
- The Korea Federation of SMEs advised not to respond to contacts impersonating Yellow Umbrella staff [Official] (Etoday). This is a measure against secondary phishing.

## 5. Impact

- About 362,000 people. About 205,000 in the first report [Official] (Etoday)
- Customer information: name, front digits of resident registration number, mobile phone, home address and phone, email, customer/contract/application numbers, consent to receive communications [Official] (Etoday)
- Business information: business name, business registration number, opening date, business address and contact [Official] (Etoday)
- Mutual-aid payment information: monthly installment amount, payment date, number of months paid, total amount paid [Official] (Etoday)
- Financial information: bank and account number for personal transfers [Official] (Etoday)
- The 7 suspected items in the first notice did not include business, payment or account information [Official] (MTN). Items increased after the detailed inspection.
- Subscriber base figures differ. Etoday says 1.92 million active, MTN says 3.41 million cumulative [Reported].
- It provided individual text messages to affected people and a website function to look up each person's leaked items [Official] (Etoday, MTN).
- Small business owners' business registration numbers, accounts and payment histories leaked as one bundle. This is well suited for tailored impersonation using mutual-aid payouts or loans as bait [Inferred].

## 6. Detection and Prevention Recommendations

**Development**
- Check customer number and contract number parameters on lookup screens on the server against the owner of the login session. Even values not shown on screen can be altered and sent to break in.
- If contract and application numbers are sequential, use separate identifiers for external exposure.
- Mask bank account numbers and business registration numbers in lookup responses. Show full values only after separate authentication for tasks that need them.

**Operations**
- Set detection rules on lookup counts per account, session and IP and on the number of distinct contract numbers looked up. Because these are normal function calls, WAF signatures do not catch them.
- When determining incident scope, review all logs before and after the first IP block. In this case, 157,000 people were added after the first report.
- Record the target customer number and returned items in lookup logs. This lets you immediately identify leaked items per customer.
- Keep a reporting channel open for impersonation texts and calls targeting affected customers, and add extra verification steps to mutual-aid payout and cancellation requests.

**Management**
- For services of a financial nature, such as mutual aid and pensions, set a financial-sector-level inspection cycle and owner for externally exposed pages.
- Beyond regular penetration testing, make authorization verification a deployment condition for every new or changed lookup function.

## 7. Sources

- Supple (서플) (repost of Etoday (이투데이)), Yellow Umbrella personal data of 362,000 leaked…even business registration numbers and bank account numbers included [Roundup] (2026.11.18): https://supple.kr/news/cmwltzkak1z4atevd19r55a9x
- Money Today Broadcasting (MTN, 머니투데이방송), Signs of 'Yellow Umbrella' personal data leak…"abnormal external access" (2026.11.14): https://news.mtn.co.kr/article/2026111416393615682
