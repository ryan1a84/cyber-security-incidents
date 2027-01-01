# [Deep Analysis] Hyundai Card (현대카드) Merchant Owner Data Leak (bulk collection from a no-login lookup page)

> Incident record: [INC-2026-1208-HYUNDAI-CARD](../../Korea/2026/INC-2026-1208-HYUNDAI-CARD_EN.md) · Written as of 2026-12-15

| Field | Value |
|---|---|
| Impact Scale | Large (about 800,000 merchant owners, excluding duplicates) |
| Attack Cost | Low (repeated calls to a no-login lookup page through bypass IPs) |
| Evidence level | Medium: three reports relaying the company's announcement agree. No authority investigation results, and the reason owner data was attached to responses is undisclosed |
| Threat Actor | Unknown. No attribution announced or reported |

Evidence tags: [Official] announcements by the affected organization or authorities, [Reported] facts observed in media reports and security vendor reports, [Claimed] claims by attackers or third parties (unverified), [Inferred] judgments by the source or by this document. Impact scale and evidence level are recorded separately.

## 1. Key Findings

**Confirmed**
- The attack point is the website's 'Reward rate lookup by merchant' page [Official] (Hyundai Card, reported by Digital Daily (디지털데일리) and Dealsite (딜사이트)).
- Anyone can use this page without login or identity verification [Reported] (Sisa Journal (시사저널), Digital Daily).
- The information normally shown is merchant name, address, phone number and points reward rate [Reported] (Dealsite, Digital Daily).
- The suspected leaked information is the owner's name, mobile phone, home phone, home address, email and encrypted account number [Official] (Hyundai Card, reported by Dealsite).
- The company said resident registration numbers and card payment information were not queried or leaked [Official] (Hyundai Card, reported by Digital Daily).
- Around 12 noon on December 6, abnormal bulk queries were found during security monitoring [Official] (Hyundai Card, reported by Digital Daily).
- Anomalous access IPs and "bypass access IPs" were identified and blocked [Official] (Hyundai Card, reported by Digital Daily and Dealsite).
- The collection method was identified as "crawling/scraping" [Reported] (Sisa Journal).
- Hyundai Card obtained ISMS-P certification on October 2, two months before the incident [Reported] (Sisa Journal).

**Unconfirmed**
- Why owner data was attached to the reward rate lookup responses has not been disclosed [Reported] (attack technique research record: results of checking Bizwatch (비즈워치), Kyunghyang Shinmun (경향신문) and ZDNet Korea (지디넷코리아)).
- Sisa Journal wrote that the "possibility" that owner data was included is under investigation. There is no definitive company announcement that it was actually in the responses [Reported] (Sisa Journal).
- When collection started and how many days it took have not been disclosed [Reported] (attack technique research record).
- The number, countries and request volumes of the bypass IPs have not been disclosed.
- There are no results yet from the FSS on-site inspection (12.10–16) [Reported] (SBS Biz, quoted from the attack technique research record).
- No circulation or sale of the leaked data has been reported.

**This document's assessment**
- The core flaw is "excessive data exposure in responses" rather than "no authentication". For a public page, having no authentication may be correct by design [Inferred].
- It is likely that the data was not visible on screen but was carried in the API response. A common cause is a structure where an owner object linked to the merchant object gets serialized whole (OWASP API3:2023, Broken Object Property Level Authorization) [Inferred].
- ISMS-P certification is an audit of the management system. It does not examine the response fields of individual public APIs, so the certification and this flaw do not contradict each other [Inferred].

## 2. Timeline

- **10.2:** ISMS-P certification obtained. Second in the card industry after Samsung Card in 2019 [Reported] (Sisa Journal)
- **Collection start date:** Undisclosed
- **Around 12:00 on 12.6:** Abnormal bulk queries on the 'Reward rate lookup by merchant' page identified [Official] (Hyundai Card, reported by Digital Daily)
- **After 12.6:** Signs of a leak caught while analyzing access logs [Official] (Hyundai Card, reported by Dealsite)
- **After 12.6:** Anomalous access IPs and bypass access IPs blocked, monitoring tightened [Official] (Hyundai Card, reported by Digital Daily)
- **12.8:** Report to the relevant authorities completed, incident disclosed [Official] (Hyundai Card, reported by Digital Daily and Sisa Journal)
- **12.10–16:** FSS on-site inspection [Reported] (SBS Biz, quoted from the attack technique research record. Original not confirmed)

- The disclosure date was corrected to 12.8 (2026-12-15). All three reports give 12.8 for disclosure and reporting; 12.6 is the detection date [Reported] (Dealsite, Digital Daily, Sisa Journal).

## 3. Attack Techniques

| Stage | Details | ATT&CK | Evidence |
|---|---|---|---|
| Resource development | Obtaining bypass access IPs (proxies, etc.) | T1090 | [Official] Hyundai Card (reported by Digital Daily). Number and type undisclosed |
| Initial access | Reward rate lookup page with no login or identity verification | T1190 | [Reported] Sisa Journal |
| Collection | Bulk queries by crawling/scraping | T1119 | [Reported] Sisa Journal |
| Defense evasion | Spreading requests across multiple IPs | T1090 | [Inferred] Judged from the announcement of blocking bypass IPs |
| Exfiltration | The lookup response itself was the leak. No separate exfiltration stage | N/A | [Inferred] |

- No source specified ATT&CK techniques. T1190, T1090 and T1119 in the table are all this document's mapping.
- The company's announcement goes only as far as saying "bypass access IPs" were used. Whether IPs were rotated has not been confirmed [Inferred].
- The phrase "rotating IPs" in sections 3.4 and 3.8 of the report was changed to "bypass access IPs" on 2026-12-15.
- The same report judged that "since the function itself works normally, WAF signatures would not catch it" [Inferred] (report 3.4).
- How the search conditions were varied (dictionary input of regions, business types, merchant names, etc.) has not been disclosed.
- There are three possible ways owner data could be attached to responses [Inferred].
  - The response DTO serializes the whole entity instead of selecting only screen fields
  - Fields are hidden only on screen and included as-is in the JSON
  - The search API reuses an internal lookup API and misses the permission separation
- The fact that it was detected means there was a mechanism to detect anomalous query volume. However, this was after data on 800,000 people had accumulated [Inferred].
- Same type of incident: [INC-2026-1127-EPOST_DEEP_EN.md](INC-2026-1127-EPOST_DEEP_EN.md) (Internet Post Office (인터넷우체국), bulk calls to a non-member lookup function).

## 4. Threat Actor

- No attacker attribution has been announced or reported.
- Only the fact that bypass access IPs were used has been disclosed [Official] (Hyundai Card, reported by Digital Daily).
- There is no basis to judge whether the motive was financial or data collection for phishing.

## 5. Impact

- About 800,000 merchant owners (excluding duplicates) [Official] (Hyundai Card, reported by Dealsite). Digital Daily and Sisa Journal wrote "about 800,000 records" [Reported].
- Suspected leaked items [Official] (Hyundai Card, reported by Dealsite): name, mobile phone, home phone, home address, email, encrypted account number
- The report's 3.8 entry omits home phone number. Added based on the reports.
- No secondary damage had been confirmed as of the articles [Official] (Hyundai Card, reported by Dealsite).
- The company said it notified people individually by text and email and would compensate financial losses according to law [Official] (Hyundai Card, reported by Dealsite).
- Owners' personal contact details leaked together with their transaction relationship with the card company. This combination is well suited to phishing that impersonates card companies or VAN companies to change settlement accounts [Inferred].
- Home addresses leaked bundled with business addresses, exposing the personal details of sole proprietors [Inferred].
- Because the incident came right after certification, questions were raised about the effectiveness of the management system [Reported] (Sisa Journal).

## 6. Detection and Prevention Recommendations

**Development**
- Build public lookup API responses as dedicated DTOs containing only screen fields. Do not serialize entities as-is.
- Run public searches only against read-only views separated from the owner personal data table.
- Put response schema contract tests in CI. Fail the build if fields such as name, phone or address appear.
- Set a cap on the number of search results, limit page depth, and prohibit empty search terms and wildcards.
- Add bot detection (challenges, device signals) to no-login functions as well.

**Operations**
- Continuously monitor no-login API response size and the appearance of personal data fields (DLP).
- Group query volume by ASN, proxy reputation and device fingerprint rather than by IP. When bypass IPs are used, query volume per IP is low.
- Put detection rules on anomalous search term distributions (cycling through regions and business types, dictionary input).
- Record whether each page or API has "no authentication" and its response fields in the external attack surface inventory (ASM).
- After detection, trace back the collection start time through logs and disclose it. The collection period is currently undisclosed.

**Management**
- Confirm whether no-login public functions are within the ISMS-P certification scope and whether response fields were checked.
- Make a security review a condition of deployment for new or changed public pages.
- Put a separate-channel reconfirmation procedure in place for settlement account change requests to merchant owners.
- Do not use certification as proof of security level; track ongoing inspection metrics separately (number of public APIs, number of response field violations).

## 7. Sources

- Dealsite, 800,000 Hyundai Card merchant owner records (2026.12.8): https://dealsite.co.kr/articles/174326
- Digital Daily, Hyundai Card merchant owner data leak (2026.12.8): https://www.ddaily.co.kr/page/view/2026120818460492489
- Sisa Journal, Hyundai Card no-login lookup page (2026.12.9): https://www.sisajournal.com/news/articleView.html?idxno=396951
- SBS Biz, FSS on-site inspection (URL not obtained. Quoted from the attack technique research record, original not confirmed)
- Bizwatch (12.9), Kyunghyang Shinmun (12.8), ZDNet Korea (12.9): scope checked in the attack technique research record. URL not obtained
- "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 · 3.4 · 3.8 · 4.2–4.4
