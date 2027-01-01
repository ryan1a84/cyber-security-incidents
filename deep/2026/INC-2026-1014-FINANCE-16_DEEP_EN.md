# [Deep Analysis] Compromise of Peripheral Systems at 16 Financial Companies (ARTEX)

> Incident record: [INC-2026-1014-FINANCE-16](../../Korea/2026/INC-2026-1014-FINANCE-16_EN.md) · Written as of 2026-12-15

| Field | Value |
|---|---|
| Impact Scale | Large (about 66,000–68,000 individuals, about 2,200 corporate records) |
| Attack Cost | Low (repeated lookups on external pages lacking authentication) |
| Evidence Level | Medium: financial authority announcements + analysis by 2 security vendors. Per-company intrusion methods only from press reports |
| Threat Actor | TAG-217 (Recorded Future designation). Not attributed to a specific group |

Evidence tags: [Official] announcements by affected organizations or authorities, [Reported] observed facts in press reports and security vendor reports, [Claimed] claims by attackers or third parties (unverified), [Inferred] judgment of the source or of this document. Impact scale and evidence level are noted separately.

## 1. Key Findings

**Confirmed**
- What was breached were not core banking systems but peripheral systems such as loan-broker lookup and employee mobile work-support systems [Reported] (CrowdStrike, Viva100 (브릿지경제)).
- The Chinese open-source AI penetration-testing tool ARTEX was running on the attack server [Reported] (CrowdStrike, Recorded Future).
- A Financial Security Institute official said ARTEX use was confirmed by tracing Shinhan Bank attack IPs and logs [Reported] (Herald Corporation (헤럴드경제)).
- Personal data of at least 68,000 people at at least 7 financial companies leaked [Reported] (public reports cited by Recorded Future).

**Unconfirmed**
- Which stage the AI tool automated at each financial company has not come to light. Recorded Future also wrote that "how much AI sped up the attack is not established by evidence" [Reported].
- There are no police investigation results or final findings from financial authorities yet [Reported] (GovInfoSecurity).
- A full list of the 16 companies has not been officially published as a whole.
- An FSS official said it was not confirmed whether AI was used in the attack [Reported] (Viva100). This conflicts with the Financial Security Institute official's remarks (Herald Corporation).

**This document's judgment**
- The essence of the attack is "external pages lacking authentication" more than "AI hacking." Whatever the tool, object-level authorization and bulk-lookup detection would likely have stopped it [Inferred].

## 2. Timeline

- **8.17~8.22:** Internet scanning and server-to-server test connections recorded on TAG-217 infrastructure. No successful access to victim systems confirmed at this stage [Reported] (Recorded Future)
- **9.26:** Records of AI tools, reconnaissance, traffic proxying, payload delivery and payment processing review accumulated in the attack environment [Reported] (Recorded Future)
- **Late September–early October:** campaign activity period [Reported] (CrowdStrike)
- **Early October:** Financial Services Commission discloses the incident [Reported] (Recorded Future)
- **10.7:** CrowdStrike analysis published [Reported]
- **10.8:** FSS tallies emergency self-inspection of 555 companies [Reported] (Viva100)
- **10.14:** Confirmed compromises tallied at 16 companies [Reported] (Viva100)

Detection delays [Reported] (Viva100):
- Yegaram Savings Bank (예가람저축은행): 9.16 customer data server accessed → 9.30 detected (14 days)
- Hyundai Capital (현대캐피탈): 9.27 attack of about 24 minutes → 10.2 detected (5 days). Found via Financial Security Institute attack IPs received while checking another company's incident
- Hana Bank (하나은행): access for 10 hours 36 minutes from 12:16 on 9.30 → external access blocked about 13 hours after the attack ended → signs of leak confirmed at 06:00 on 10.2

## 3. Attack Techniques

| Stage | Details | ATT&CK | Evidence |
|---|---|---|---|
| Resource development | 2 VPSes set up (Hong Kong operations server + ARTEX server), 9 proxy IPs | T1583.003, T1090 | [Reported] CrowdStrike |
| Capability acquisition | ARTEX deployed. Main LLM DeepSeek, with Claude Code, Grok and GLM sessions in parallel. Chinese-language penetration-testing prompts | T1588.007 | [Reported] CrowdStrike |
| Reconnaissance | Internet scanning in August, default-password trial tools | T1595, T1110.001 | [Reported] Recorded Future |
| Initial access | Bypass of the "simplified authentication procedure" on the loan-broker mobile web | T1190 | [Reported] Viva100 (Shinhan Bank (신한은행)) |
| Initial access | Unauthenticated dev test page left after go-live | T1190 | [Reported] Viva100 (KDB Capital (산은캐피탈)) |
| Initial access | Broker lookup page with no login, pages with weak session validation | T1190 | [Reported] Viva100 (Hyundai Capital, BNK Busan Bank (부산은행)) |
| Initial access | Customer data server accessed via unpatched Redis over 10 years old | T1190 | [Reported] Viva100 (Yegaram Savings Bank) |
| Initial access | Abnormal access to the sales support system (ODS) for 10 hours 36 minutes | Unknown | [Reported] Viva100 (Hana Bank) |
| Collection/exfiltration | Mass collection by repeatedly calling legitimate lookup functions | T1119, T1041 | [Inferred] judged from the access methods above |

- The description of the Shinhan Bank case as repeated lookups with changed identifiers (IDOR-type) is in report section 3.8, but could not be reconfirmed from the sources above [Inferred].
- The breached point differed by company. At one, outsourced developers' personal data leaked; at another, customer data [Reported] (Recorded Future).
- Claude Code session logs, ARTEX configuration and memory files were exposed in an open directory on the attacker's server, enabling analysis [Reported] (CrowdStrike).
- The T1119 and T1041 mappings are this document's inference. The only ATT&CK techniques named by the sources are T1583.003, T1588.007 and T1090.

## 4. Threat Actor

- Recorded Future tracks it as TAG-217 and does not attribute further [Reported].
- CrowdStrike assessed "Chinese-speaking, financially motivated" with moderate confidence, based on Chinese tools and Chinese-language prompts [Inferred] (CrowdStrike).
- The same tool was also used in incidents in Japan, Taiwan and the US, but whether it is the same actor is unconfirmed [Reported] (report 5.4).

## 5. Impact

- About 66,000 individuals, about 2,200 corporate records [Reported] (Recorded Future, GovInfoSecurity, report 5.4)
- By company [Reported] (Viva100): Yegaram Savings Bank 43,246 people, Shinhan Bank about 25,000 (name, phone number, annual income, loan limit), KDB Capital 848 records, Hyundai Capital 146 brokers (including resident registration numbers), Hana Bank 89 people, BNK Busan Bank 11 outsourced developers
- As of 10.8, the FSS emergency self-inspection found missing patches, neglected end-of-support systems, no 24-hour monitoring and missing authentication on externally exposed systems at 130 of 555 companies [Reported] (Viva100)
- The "about 100,000 records" in the incident record metadata is the sum from early reports. Ranges differ by source, so the figures above take precedence.

## 6. Detection and Prevention Recommendations

**Development**
- Lookup APIs verify on the server that the requested object belongs to the logged-in user. Identifiers hidden on screen can still be changed and sent.
- Remove dev/test paths from the build before production deployment, and automatically check after deployment whether they are reachable from outside.

**Operations**
- Keep the inventory of externally exposed assets and APIs continuously updated (ASM). Non-customer pages such as broker and employee pages are easy to miss.
- Set detection rules on lookup counts per account and per identifier, and on sequential identifier lookups. These are calls to legitimate functions, so WAF signatures do not catch them.
- When attack IPs arrive from the Financial Security Institute or threat intelligence, search past logs retroactively. Hyundai Capital was unaware for 5 days until notified.

**Management**
- Assign budget and owners so peripheral systems get the same security standards (authentication, patching, monitoring) as core banking systems.
- Rather than making "AI hacking" response a separate initiative, prioritize closing gaps in existing basic controls first [Inferred].

## 7. Sources

- CrowdStrike, Unknown Threat Actor Uses AI-Driven ARTEX to Target South Korean Finance (2026.10.7): https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/
- Recorded Future, TAG-217 Targets South Korean Financial Services with ARTEX: https://www.recordedfuture.com/blog/tag-217-artex-south-korean-banks
- Viva100, "Side-door" hacking in the financial sector (2026.10.25): https://viva100.com/article/20261021501327
- GovInfoSecurity, Korean bank customer data leaks and the ARTEX investigation: https://www.govinfosecurity.com/south-korea-suspects-ai-tool-helped-steal-bank-customer-data-a-33031
- Herald Corporation, Financial Security Institute official's remarks confirming ARTEX use: https://biz.heraldcorp.com/article/10892497
