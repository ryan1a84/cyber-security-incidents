# [Deep Analysis] Internet Post Office (인터넷우체국) recipient data leak (abuse of non-member delivery location change function)

> Incident record: [INC-2026-1127-EPOST](../../Korea/2026/INC-2026-1127-EPOST_EN.md) · Written as of 2026-12-15

| Field | Value |
|---|---|
| Impact Scale | Large (about 730,000 people; names, addresses, phone numbers) |
| Attack Cost | Low (non-member lookup function called repeatedly from overseas IPs for 8 days) |
| Evidence Level | Medium: multiple reports relaying announcements by Korea Post (우정사업본부) and the Ministry of Science and ICT (MSIT) agree. Flaw type and lookup method undisclosed |
| Threat Actor | Unknown. At the stage of a request for police investigation |

Evidence tags: [Official] announcements by the affected organization or authorities, [Reported] facts observed in media reports and security vendor reports, [Claimed] claims by attackers or third parties (not verified), [Inferred] judgment by a source or by this document. Impact scale and evidence level are recorded separately.

## 1. Key Findings

**Confirmed**
- The target was the 'recipient delivery location change service' of the mobile Internet Post Office [Official] (Korea Post, reported by Byline Network and MTN).
- It is a function that lets a person who received a delivery notification SMS change where they receive the item [Reported] (Byline Network).
- From November 17 to 24, over 8 days, data on registered mail in delivery was looked up [Official] (Korea Post, reported by Yonhap News).
- Overseas IPs were used in the attack [Official] (Korea Post, reported by Byline Network).
- Signs of the leak were detected around 10:30 a.m. on November 25 [Official] (Korea Post, reported by Yonhap News and MTN).
- The damage grew from 113,855 people in the one-day analysis to about 730,000 for the full 8 days [Official] (Korea Post, reported by MTN).
- The leaked items are names, addresses and phone numbers; it explained that financial data was not included [Official] (Korea Post, reported by Yonhap News).
- MSIT said it had "taken action on Internet Post Office security vulnerabilities through an emergency inspection" [Official] (MSIT official, Yonhap News report of 12.1).
- The government is pursuing a full rebuild of the Internet Post Office [Official] (MSIT official, Yonhap News report of 12.1).

**Unconfirmed**
- Whether it was authentication bypass or sequential enumeration of registered mail numbers has not been disclosed [Reported] (report Chapter 9, attack technique research record).
- The attack technique research found 'lookup without authentication by trying registered mail numbers', but the bypass method and lookup volume were undisclosed [Reported] (attack technique research record).
- The countries and number of the overseas IPs, and whether proxies were rotated, have not been disclosed.
- There is no explanation of why it went undetected for 8 days, or who detected it and how [Reported] (Byline Network, Yonhap News).
- Reports differ on whether only recipients or also senders were affected. Byline Network wrote recipients; Yonhap News wrote senders and recipients [Reported].
- There are no police investigation results yet.

**This document's judgment**
- The "key" to the non-member function was very likely just the registered mail number. If the SMS link had contained a one-time token, it would have been hard to collect data on 730,000 people from overseas [Inferred].
- About 90,000 people's data were looked up per day on average over 8 days (730,000 ÷ 8). It must be assumed there was no per-function lookup volume baseline alarm [Inferred].
- The follow-up measures were IP blocking and service suspension. Before those measures, the non-member function appears to have had no access control or lookup volume limit [Inferred] (report 3.8).

## 2. Timeline

- **11.17–11.24:** Data on registered mail in delivery looked up, over 8 days [Official] (Korea Post, reported by Yonhap News)
- **11.25 around 10:30:** Signs of the leak detected [Official] (Korea Post, reported by Yonhap News)
- **11.25:** Delivery location change function suspended; mobile web access from overseas IPs blocked [Reported] (Byline Network)
- **11.26:** Non-member services of Internet Post Office and Post Office Shopping temporarily suspended [Reported] (Byline Network)
- **11.27:** Leak made public [Reported] (Byline Network)
- **11.28:** One-day analysis result of 113,855 people (including corporations) announced [Reported] (MTN, Yonhap News)
- **As of 11.29:** Delivery location change available only on PC [Reported] (Byline Network)
- **11.30:** About 730,000 people counted for the full 8 days [Official] (Korea Post, reported by Yonhap News and MTN)
- **11.30:** Individual notification of all affected people completed; no secondary damage confirmed [Official] (Korea Post official, reported by MTN)
- **12.1:** MSIT emergency inspection measures and full rebuild plan announced [Official] (MSIT official, reported by Yonhap News)

- It also reported to the PIPC and requested a police investigation [Official] (Korea Post, reported by Yonhap News).
- The disclosure date was corrected to 11.27 (Byline Network's first report) (2026-12-15). 11.25 is the detection date and 11.28 is the date figures were announced [Reported].
- It was 8 days from the start of the attack to detection. Report 4.4 classifies this as a case of delayed detection/awareness [Inferred] (report 4.4).

## 3. Attack Techniques

| Stage | Description | ATT&CK | Evidence |
|---|---|---|---|
| Resource preparation | Use of overseas IPs | T1090 (unconfirmed) | [Official] Korea Post (reported by Byline Network). Whether proxies were used undisclosed |
| Initial access | Mobile web non-member delivery location change function | T1190 | [Official] Korea Post (reported by MTN) |
| Collection | Bulk lookup of data on registered mail in delivery over 8 days | T1119 | [Official] Korea Post (reported by Yonhap News). Whether automated is [Inferred] |
| Exfiltration | The lookup response itself is the leak | N/A | [Inferred] |

- No source specified ATT&CK techniques. T1190, T1090 and T1119 in the table are all this document's mapping.
- Report 3.4 groups this case with Hyundai Card as the same type: bulk collection via unauthenticated lookup [Inferred] (report 3.4).
- In the sources opened, the IPs in this case are confirmed only as "overseas IPs". Whether IPs were rotated is unconfirmed. The report's wording was also corrected to "overseas IPs" on 2026-12-15.
- There are two possible lookup keys [Inferred].
  - A structure that returns recipient data with the registered mail number alone → number enumeration
  - Changing SMS link parameters to look up other mail items → IDOR type
- The mobile web path was blocked while the PC path was left open. This suggests the flaw may have been only on the mobile path, but it is unconfirmed [Inferred] (judged from Byline Network report).
- By the nature of the function, the original delivery address must be shown for the change to be made. So the design puts the real address in the response [Inferred].
- Incident of the same type: [INC-2026-1208-HYUNDAI-CARD_DEEP_EN.md](INC-2026-1208-HYUNDAI-CARD_DEEP_EN.md) (Hyundai Card, bulk collection via non-login lookup page).

## 4. Threat Actor

- There has been no announcement or report of attribution.
- Only the fact that overseas IPs were used has been disclosed [Official] (Korea Post, reported by Byline Network). Nationality cannot be determined from IP location alone [Inferred].
- Korea Post requested a police investigation [Official] (Korea Post, reported by Yonhap News).

## 5. Impact

- About 730,000 people [Official] (Korea Post, reported by Yonhap News and MTN). The initial announcement was 113,855 people (including corporations) for one day [Official] (Korea Post, reported by MTN)
- Items: names, addresses, phone numbers [Official] (Korea Post, reported by Yonhap News)
- It explained that financial data was not included. The articles did not verify this separately [Official] (Korea Post, reported by Yonhap News).
- Korea Post also sent notices by type to organizations that send mail [Official] (Korea Post, Yonhap News report of 12.1).
- Suspension of non-member services and of mobile delivery location changes inconvenienced users [Reported] (Byline Network).
- Korea Post urged people not to open URLs or QR codes in SMS messages citing address changes, additional delivery fees or damage compensation [Official] (Korea Post, reported by Yonhap News).
- "Registered mail currently in delivery" was leaked together with recipient data. This data greatly increases the credibility of smishing impersonating couriers and the post office [Inferred].
- If the sender of registered mail is an institution, the recipient's situation (lawsuit, debt collection, card issuance, etc.) can be guessed. It becomes material for targeted phishing [Inferred].

## 6. Detection and Prevention Recommendations

**Development**
- Open non-member functions only with a signed one-time token sent by SMS. Do not allow lookups with the registered mail number alone.
- Bind the token to that single mail item, with a short expiry and a usage count limit.
- Show the existing address and name masked on the change screen. The full original address is not needed to make a change.
- Have mobile web, app and PC use the same server API and the same authorization logic.

**Operations**
- Set a daily lookup volume baseline per function and alarm on deviations. Lookups of about 90,000 people's data per day continued for 8 days.
- Make sequentiality of looked-up numbers (sequential enumeration) and lookup success rate detection rules.
- For non-member functions of a domestic service, continuously monitor the share of overseas and hosting ranges. Blocking can be bypassed, so use it as a detection indicator.
- Mark non-member functions separately in the external attack surface/API inventory (ASM) and include them in regular inspection scope.

**Management**
- Inventory all non-member functions of public services for citizens and rate their risk.
- Make design-stage threat modeling and authorization design for non-member functions conditions of the full rebuild.
- In preparation for the spread of smishing after a leak, agree in advance with carriers and KISA on cooperation to block impersonation SMS.

## 7. Sources

- Byline Network (바이라인네트워크), Internet Post Office delivery location change service (2026.11.29): https://byline.network/2026/11/29-583/
- Yonhap News (연합뉴스) (published by Korean Center), Internet Post Office leak (2026.11.30): https://www.koreancenter.or.kr/news/articleView.html?idxno=1447229
- Money Today Broadcasting (머니투데이방송), Post office personal data leak grows to 730,000 people (2026.11.30): https://news.mtn.co.kr/article/2026113020363659809
- Yonhap News (published by Korean Center), Korea Post completes leak notifications, strengthens inspections (2026.12.1): https://www.koreancenter.or.kr/news/articleView.html?idxno=1447795
- Special Times (스페셜타임스), Internet Post Office leaks data of 730,000 people (2026.11.30): https://www.specialtimes.co.kr/news/articleView.html?idxno=492223 (not reopened this time)
- Segye Ilbo (세계일보), Helpless against hacking in public, finance and telecom sectors (2026.11.30): https://www.segye.com/newsView/20261130519376 (not reopened this time)
- 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapters 2, 3.4, 3.8, 4.4, 9
