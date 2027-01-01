# [Incident Record] Hyundai Card (현대카드)

> Summary: About 800,000 merchant owners. Mass scraping of a lookup page with no login.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1208-HYUNDAI-CARD |
| Target | Hyundai Card |
| Category | Domestic |
| Occurred | 12.6 |
| Disclosed | 12.8 |
| Type | Unauthenticated lookup page |
| Damage | About 800,000 merchant owners |
| Cause | Mass scraping of a lookup page with no login |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- A typical case missing response data minimization and rate limiting on non-login APIs.
- Intrusion path: the "reward rate lookup by merchant" page with no login or identity verification [Official]
- Weakness: The screen was meant to show only merchant name, address and reward rate. A leak of owners' names, mobile numbers, home phone numbers, home addresses, emails and encrypted account numbers is suspected, and how these were linked is still being investigated [Reported].
- Method: automated mass lookups (scraping) from proxy/bypass IPs [Official/Reported]
- October 2: ISMS-P certification obtained
- December 6, noon: detected by security monitoring
- December 8: reported to authorities and disclosed [Official]

## 2. Detailed Analysis (3.4 Hyundai Card and Internet Post Office (mass collection via unauthenticated lookup functions))

- A pattern of mass calls to lookup functions usable without login. Hyundai Card saw proxy/bypass IPs and Internet Post Office saw overseas IPs; whether IPs were rotated is not confirmed. Because the function itself works as designed, WAF signatures do not catch it; volume- and pattern-based detection and response data minimization are needed.

## 3. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: BizWatch (비즈워치) (12.9); Kyunghyang Shinmun (경향신문) (12.8); ZDNet Korea (지디넷코리아) (12.9); SBS Biz on FSS on-site inspection; 2 articles republished by Korean Center — how owner data leaked and the collection period are undisclosed; only the Financial Supervisory Service (FSS) on-site inspection of 12.10~16 additionally confirmed
- Deep analysis: [deep/INC-2026-1208-HYUNDAI-CARD_DEEP_EN.md](../../deep/2026/INC-2026-1208-HYUNDAI-CARD_DEEP_EN.md)

## 4. Prevention Checkpoints

- **Reward rate lookup page:** Put per-IP and per-session lookup volume limits on non-login lookups.
- **Non-login lookup volume:** Detect automated mass lookups from bypass IPs by lookup pattern.
- **Lookup responses:** Do not include owner contacts, addresses or accounts that the screen does not need in responses.
- Recommendations by Development/Operations/Management: [Deep analysis Chapter 6](../../deep/2026/INC-2026-1208-HYUNDAI-CARD_DEEP_EN.md#6-detection-and-prevention-recommendations)

## References

- Dealsite (딜사이트), Hyundai Card 800,000 merchant owner records (2026.12.8): https://dealsite.co.kr/articles/174326
- Digital Daily (디지털데일리), Hyundai Card merchant owner data leak (2026.12.8): https://www.ddaily.co.kr/page/view/2026120818460492489
- Sisa Journal (시사저널), Hyundai Card non-login lookup page (2026.12.9): https://www.sisajournal.com/news/articleView.html?idxno=396951

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
