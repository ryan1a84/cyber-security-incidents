# [Deep Analysis] Lotte ON leak of 7.14 million members (abnormal system calls)

> Incident record: [INC-2026-1210-LOTTE-ON](../../Korea/2026/INC-2026-1210-LOTTE-ON_EN.md) · Written as of 2026-12-15

| Field | Value |
|---|---|
| Impact Scale | Large (about 7.14 million people: 3.36 million CI only, 3.78 million including member data) |
| Attack Cost | Low (inferred) (login through external calls alone, with no mention of malware or supply chain) |
| Evidence Level | Medium: impact scale and items match between the company notice and 4 media outlets. The attack method is a single phrase, "abnormal system calls" |
| Threat Actor | Unknown. Police investigation requested, no attribution announced |

Evidence tags: [Official] announcements by the affected organization or authorities, [Reported] observed facts from media reports and security vendor reports, [Claimed] claims by attackers or third parties (unverified), [Inferred] assessment by a source or by this document. Impact scale and evidence level are recorded separately.

## 1. Key Findings

**Confirmed**
- The company's explanation is "illegal login through abnormal external system calls" [Official] (Yonhap News (연합뉴스), Financial News (파이낸셜뉴스)).
- The illegal login was around 10 a.m. on December 5 (Sat) [Official] (Yonhap News, Herald Business (헤럴드경제)).
- Detection was around December 7 (Mon) [Reported] (Herald Business, Weekly Kyunghyang (주간경향)).
- Of about 7.14 million people, 3.36 million had only CI leaked and 3.78 million had other member data leaked too [Official] (Financial News, Weekly Kyunghyang).
- Due to "technical limitations," the leaked items per customer could not be identified, so all possible items were notified [Official] (Yonhap News, Herald Business).
- Reported to KISA and the PIPC, and a police investigation was requested [Official] (Yonhap News, Financial News).

**Unconfirmed**
- Which system or API was called has not been disclosed.
- It is unknown whether the "illegal login" was to member accounts, admin/internal accounts, or a bypass of token issuance.
- No source addresses whether it was credential stuffing.
- The duration of the attack and the detection path (internal monitoring or external tip) have not been disclosed.
- The company did not answer whether CI was encrypted [Reported] (Weekly Kyunghyang).
- It also did not answer about the time of recognition, the time individual notifications were completed, or whether the statutory notification deadline was met [Reported] (Weekly Kyunghyang).

**This document's assessment**
- Data on 7.14 million people went out in one incident. That scale is hard to reach by logging in as members one at a time. We believe an account/session or internal API reaching many members' data was opened [Inferred].
- 3.36 million had only CI leaked. There may have been a data path returning only CI separately from member data [Inferred].
- Being unable to identify items per customer suggests the data access logs did not record returned items [Inferred].

## 2. Timeline

- **12.5 (Sat) around 10:00:** Illegal login through abnormal external system calls [Official] (Yonhap News, Herald Business)
- **12.7 (Mon) approx.:** Detection/recognition, report to relevant agencies [Reported] (Herald Business, Weekly Kyunghyang)
- **12.10 15:08:** First Yonhap News report. Website notice and CEO apology the same day [Reported] (Weekly Kyunghyang, Financial News)
- **12.11 03:30:** A Weekly Kyunghyang reporter received the notification email. About 137 hours 30 minutes after the incident [Reported] (Weekly Kyunghyang)
- **12.11:** A law firm began recruiting participants for a joint lawsuit against Lotte Shopping [Reported] (Weekly Kyunghyang)
- **12.13:** Lotte ON reconfirmed the 3.36 million figure and answered specific questions with "the investigation is continuing" [Reported] (Weekly Kyunghyang)

- About 2 days from occurrence to detection, spanning a weekend [Inferred].
- Per the sources, 12.5 is the occurrence and recognition was around 12.7 [Inferred] (based on Herald Business and Weekly Kyunghyang). The report's 3.8 wording "leak confirmed 12.5" was corrected on 2026-12-15.
- No cause has been announced since 12.10 [Reported] (report Chapter 9, Weekly Kyunghyang).

## 3. Attack Techniques

| Stage | Description | ATT&CK | Evidence |
|---|---|---|---|
| Initial access | Illegal login from outside through abnormal system calls | T1190 or T1078 | [Official] Yonhap News, Financial News |
| Collection | Queried member data, delivery addresses, refund accounts, order history, CI | T1119 | [Official] items. Automation is [Inferred] |
| Exfiltration | Data on about 7.14 million people taken out | T1041 | [Official] scale. Channel is [Inferred] |
| Response | Blocked attack IPs and access paths, began a full security vulnerability review | N/A | [Official] Financial News |

- Herald Business's English article rendered it as "unauthorized logins through abnormal external system calls" [Reported].
- The company advised changing passwords on other sites that use the same password as Lotte ON [Official] (Financial News). This advice alone does not establish credential stuffing [Inferred].
- Passwords are not among the leaked items [Official] (Yonhap News and Financial News item lists).
- Building entrance door codes appear to be values stored as delivery instructions [Inferred].
- The initial access mapping is left undecided. If it was a call flaw, T1190; if a stolen account, T1078.
- No source specified ATT&CK. The incident record inferred T1190; the rest are this document's mappings.

## 4. Threat Actor

- No attribution announcement, attacker claim or report of sale posts was found.
- The company requested a police investigation to determine the cause and any further damage [Official] (Yonhap News).

## 5. Impact

- About 7.14 million individual members: 3.36 million CI only (47%), 3.78 million including member data [Official] (Financial News, Weekly Kyunghyang)
- Common items: member ID number, name, mobile number, email, ID, date of birth, sex [Official] (Yonhap News)
- Common items: refund account, delivery address and contact, building entrance door code, ordered product history [Official] (Yonhap News)
- Only Financial News additionally listed Lotte Members customer number and personal customs clearance code [Reported]. They are not in the Yonhap News or Herald Business lists.
- The notification email described the leaked item only as the two letters "CI" [Reported] (Weekly Kyunghyang).
- CI is an identifier based on the resident registration number, so it cannot be changed and is not revoked by deleting the account [Reported] (Weekly Kyunghyang).
- The planned claim in the joint lawsuit is at least 300,000 KRW per person. The 3.36 million with only CI leaked are also being considered as participants [Reported] (Weekly Kyunghyang).
- Building entrance door codes leaked together with delivery addresses. An online leak leads to physical entry risk [Inferred].
- Refund accounts leaked together with order history. They can be used immediately in refund/delivery impersonation texts [Inferred].

## 6. Detection and Prevention Recommendations

**Development**
- Fix the authentication method for login and token issuance APIs per call origin (app, web, partner integration), and reject calls from other paths.
- For member lookup APIs, restrict on the server the range of members one session can view. The same applies to internal and partner APIs.
- Store CI separately from other member data and encrypt it with a separate key. Exclude it from lookup API responses by default.
- Delete building entrance door codes after a set period following delivery. Do not return them in order history responses either.

**Operations**
- Record the target member ID number and returned fields in data access logs. In this case, leaked items per customer could not be identified.
- Set detection rules for token issuance counts, members queried per session, and bulk queries outside business hours.
- Make bulk query alerts go straight to the on-call staff on weekends and holidays too. In this case, it occurred on a Saturday and was detected on Monday.
- In notifications, explain what items like CI mean and what customers can do. Article 34 of the Personal Information Protection Act requires this.

**Management**
- Decide and disclose the timing and scope of the cause announcement. At a scale of 7.14 million, prolonged non-disclosure of the cause increases the burden of litigation and regulatory response.
- Re-examine and reduce the need to retain data accumulated for convenience, such as delivery notes and refund accounts.

## 7. Sources

- Yonhap News (published by Korean Center (한민족센터)), Lotte ON leaks personal data of 7.14 million members… notice via website and text (2026.12.10): https://www.koreancenter.or.kr/news/articleView.html?idxno=1452369
- Financial News, Lotte ON leaks personal data of 7.14 million customers… may include building entrance door codes (2026.12.10): https://www.fnnews.com/news/202612101624190637
- Herald Business, Lotte On suffers data breach affecting 7.14M (2026.12.10): https://biz.heraldcorp.com/article/10965811
- Weekly Kyunghyang, Lotte ON 'CI leak' of 3.36 million… with no explanation of what CI even is (2026.12.13): https://weekly.khan.co.kr/article/202612132228001
