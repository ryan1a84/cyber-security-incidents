# [Incident Record] 16 financial sector companies

> Summary: About 100,000 records. Identity verification bypass, test pages, etc. (3.2).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1014-FINANCE-16 |
| Target | 16 financial sector companies |
| Category | Domestic |
| Occurred | Late September |
| Disclosed | 10.14 |
| Type | Externally exposed pages |
| Damage | About 100,000 records |
| Cause | Identity verification bypass, test pages, etc. (3.2) |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-19 |

## 1. Incident Overview

- The common thread is loosely managed externally exposed points, not the core account systems [Reported].
- Shinhan Bank (신한은행): The attacker analyzed the communication structure of the loan broker lookup service, bypassed identity verification, then repeatedly queried while changing customer identifiers (IDOR type).
- KDB Capital (산은캐피탈): An unauthenticated development test page remained even after production launch.
- Busan Bank (부산은행): A page with weak session validation was breached.
- Hyundai Capital (현대캐피탈): A broker lookup page requiring no login was breached.
- Yegaram Savings Bank (예가람저축은행): The cause was an unpatched Redis over 10 years old.

### Downstream/chain impact and follow-up notices

- 9.29: Among the 16 companies, P2P lending platform Mouda (모우다) announced that an external intrusion on 9.27 may have leaked members' and quick-loan applicants' names, mobile numbers, loan application status, KCB credit scores, annual income, etc.; a 10.20 report revealed access through a webpage security vulnerability and a provisional scale of about 18,900 people. [Reported]
- 9.29: P2P lending platform PFCT announced that an external electronic intrusion at around 3:30 a.m. on 9.27 leaked the names, resident registration numbers and phone numbers of 302 users. The company presumed an AI-assisted attack because intrusion attempts continued even after blocking. [Reported]
- 9.30: Shinhan Bank confirmed a partial leak of customer information from its loan solicitation web service and posted an apology pop-up and a leak lookup service on its website; on 10.1 the Financial Supervisory Service (FSS) launched an urgent on-site investigation. [Reported]
- 10.1: Shinhan Bank also stated that the loan solicitation web service was accessed from outside by an abnormal method bypassing authentication, leaking the names, phone numbers, annual income and calculated credit limits of about 25,000 customers (including 66 resident registration numbers and 97 CIs), and it suspended the service, blocked external IPs and applied security patches. It said SuperSOL and Ddangyo were unaffected. [Reported]
- 10.2: BNK Busan Bank also stated that a webpage with insufficient session validation was attacked, exposing the names, phone numbers, dates of birth and emails of 11 outsourced development staff. It viewed the attack as targeting systems such as the employee mobile sales support system, and said no general customer data was leaked. [Reported]
- 10.2: KB Kookmin Bank (KB국민은행) stated that there was abnormal external access to its employee mobile work support system, leaking the names, contact numbers, addresses, encrypted resident registration numbers, etc. of 119 customers. On 10.26 it corrected this after re-verifying existing intrusion records, identifying an additional 1,631 customers and 460 employees for a total of 2,210 (explaining it was not a new attack). [Reported]
- 10.2: Hana Bank (하나은행) was also reported to have confirmed a leak of 89 customers' personal data. All of the 5 major banks were attacked that day; for Woori and NH NongHyup, whether data leaked was not reported. [Reported]
- 10.3: Welcome Savings Bank (웰컴저축은행) discovered a hack of corporate customer information during an internal inspection and reported it to authorities. It estimated up to about 2,200 records of company names, contact person names, emails and phone numbers were leaked, and said the path was under investigation. [Reported]
- 10.7: CrowdStrike stated that it obtained the AI penetration testing tool ARTEX and Claude Code session logs from an attacker server targeting Korean financial institutions from late September to early October, and also confirmed conversations in which the attacker asked AI where to sell the leaked data. It assessed with moderate confidence that the attacker is likely a Chinese speaker with financial motives. [Reported]
- 10.13: MG Community Credit Cooperatives (새마을금고, central federation) confirmed that a hacking attack leaked some information, including the names, addresses and resident registration numbers of about 400-some customers, and reported it to financial authorities. It reportedly blocked overseas IPs but was attacked again from dozens of new IPs. [Reported]
- 10.16: OK Savings Bank (OK저축은행) stated that after abnormal access to its loan application webpage on 10.12 (250 people), an attack on its mobile deposit service page from 03:32 to 07:34 on 10.15 added 268 people, for a final total of 518 (names, account numbers, product names, balances, interest rates, last transaction dates) leaked. [Reported]

## 2. Detailed Analysis (3.2 Breach of peripheral systems at 16 financial companies)

- Not the core network, but loosely managed externally exposed points such as loan broker pages, development test pages and employee work support systems were breached.
- **Detection delay [Reported]:**
  - Hyundai Capital: a 24-minute attack noticed 5 days later through the Financial Security Institute's notification of the attacking IP
  - Yegaram Savings Bank: noticed 14 days later
  - Hana Bank (하나은행): access continued for 10 hours 36 minutes
- An emergency inspection of 555 companies by the FSS found missing security patches, neglected end-of-support systems, no 24-hour security monitoring, and missing authentication on externally exposed systems at 130 of them.
- Analysis suggests that multi-factor authentication (MFA) alone would have blocked many of them.

## 3. Attack Techniques

- The attack tool was ARTEX, a Chinese-made open-source agent-type penetration testing tool. [Inferred] ([CrowdStrike, Unknown Threat Actor Uses AI-Driven ARTEX to Target South Korean Finance (2026.10.7)](https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/))
- ARTEX used DeepSeek as its main LLM and ran Claude Code, Grok and GLM sessions in parallel. [Inferred] ([CrowdStrike, Unknown Threat Actor Uses AI-Driven ARTEX to Target South Korean Finance (2026.10.7)](https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/))
- At one bank the loan progress lookup service for brokers was breached; at another, the employee mobile work support system. [Reported] ([CrowdStrike, Unknown Threat Actor Uses AI-Driven ARTEX to Target South Korean Finance (2026.10.7)](https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/))
- Session logs, configuration and memory files were exposed in an open directory on the attacker's server. [Inferred] ([CrowdStrike, Unknown Threat Actor Uses AI-Driven ARTEX to Target South Korean Finance (2026.10.7)](https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/))
- Recorded Future tracks the actor as TAG-217 and assessed that it tested and scanned infrastructure from August 17. [Inferred] ([Recorded Future, TAG-217 Targets South Korean Financial Services with ARTEX](https://www.recordedfuture.com/blog/tag-217-artex-south-korean-banks))
- Both firms view the actor as a financially motivated Chinese speaker but did not attribute it to a specific group. [Inferred] ([Recorded Future, TAG-217 Targets South Korean Financial Services with ARTEX](https://www.recordedfuture.com/blog/tag-217-artex-south-korean-banks))
- Deep-dive analysis: [deep/INC-2026-1014-FINANCE-16_DEEP_EN.md](../../deep/2026/INC-2026-1014-FINANCE-16_DEEP_EN.md)

## 4. Prevention Checkpoints

- **Broker lookup service:** Validate on the server that only customers who completed identity verification can be looked up.
- **Development test pages:** Remove unauthenticated test pages before production launch.
- **Externally exposed pages:** Detect in real time repeated lookups that iterate over customer identifiers.
- Recommendations by Development/Operations/Management: [Deep-dive analysis Chapter 6](../../deep/2026/INC-2026-1014-FINANCE-16_DEEP_EN.md#6-detection-and-prevention-recommendations)

## References

- Bridge Economy (브릿지경제), 'Side door' hacking in the financial sector (2026.10.25): https://viva100.com/article/20261021501327
- Recorded Future, TAG-217's ARTEX attacks on the Korean financial sector: https://www.recordedfuture.com/blog/tag-217-artex-south-korean-banks
- CrowdStrike, Unknown Threat Actor Uses AI-Driven ARTEX to Target South Korean Finance (2026.10.7): https://www.crowdstrike.com/en-us/blog/unknown-threat-actor-uses-artex-to-target-south-korean-finance/
- Financial News (파이낸셜뉴스), P2P lenders breached too... PFCT and Mouda data leaked (2026.10.4): https://www.fnnews.com/news/202610041813000672
- Financial News, Report on the Mouda and PFCT intrusion incidents (2026.10.20): https://www.fnnews.com/news/202610201517053927
- iNews24 (아이뉴스24), Welcome Savings Bank leaks about 2,000 corporate customer records… two P2P lenders also breached (2026.10.4): https://inews24.com/view/2011741
- Money Today (머니투데이) (republished by Seoul Pn), Mouda and PFCT hit over Chuseok holiday… AI attacks spread to the P2P lending sector (2026.10.4): https://supple.kr/news/cmutm5s8e000mzhh0bha78hhs
- Dailysecu (데일리시큐), Shinhan Bank partially leaks customer information… FSS launches urgent on-site investigation (2026.10.1): https://www.dailysecu.com/news/articleView.html?idxno=208667
- Dailysecu, Shinhan Bank confirms data leak of about 25,000 people via authentication bypass… SuperSOL and Ddangyo unaffected (2026.10.1): https://www.dailysecu.com/news/articleView.html?idxno=208680
- Money Today Network (머니투데이방송), BNK Busan Bank also hit by hacking… personal data of 11 outsourced staff leaked (2026.10.2): https://news.mtn.co.kr/news-detail/2026100218194990987
- CEO Score Daily (CEO스코어데일리), 16 victims including savings banks, mutual finance and virtual assets… about 100,000 personal data records leaked (2026.10.15): https://ceoscoredaily.com/page/view/2026101515474424788
- iNews24, Shinhan and KB breached through work networks, not customer apps… 'security emergency' in banking (2026.10.2): https://inews24.com/view/2011536
- Money Today Network, KB Kookmin Bank personal data leak 119→2,210 people… 18 times more than initially announced (2026.10.26): https://news.mtn.co.kr/article/2026102620431848443
- Dailysecu, [Issue Analysis] 'ARTEX and AI chat logs' found on server attacking Korean financial firms… hacker even asked where to sell leaked data (2026.10.8): https://www.dailysecu.com/news/articleView.html?idxno=208781
- SBS Biz, MG Community Credit Cooperatives confirms data leak of about 400 people, reports to authorities (2026.10.13): https://biz.sbs.co.kr/amp/article/20000339707
- Dailian (데일리안), Financial sector hacking victims expand to 16 companies… 100,000 personal data records leaked (2026.10.14): https://www.dailian.co.kr/news/view/1701491/
- SBS Biz, OK Savings Bank: "Final total of hacked data leak 518 people"… more than doubled (2026.10.16): https://biz.sbs.co.kr/amp/article/20000340489
- SBS Biz, Again after one day… Shinhan, then Kookmin and Hana customer data stolen (2026.10.2): https://biz.sbs.co.kr/article/20000338176
- SBS Biz, All 5 major banks attacked… unprecedented AI hacking fear (2026.10.2): https://biz.sbs.co.kr/article/20000338192

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
