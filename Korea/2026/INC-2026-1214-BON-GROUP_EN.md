# [Incident Record] Bon Group (본그룹) (Bonjuk (본죽), Bon Dosirak (본도시락))

> Summary: Outage of kiosks, POS and Bon Order ordering at some stores. External ransomware attack; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-BON-GROUP |
| Target | Bon Group (Bonjuk, Bon Dosirak) |
| Category | Domestic |
| Occurred | 12.12 |
| Disclosed | 12.14 |
| Type | Ransomware |
| Damage | Outage of kiosks, POS and Bon Order ordering at some stores |
| Cause | External ransomware attack; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- Ransomware caused an outage of store ordering and payment systems; intrusion path undisclosed
- Around 23:00 on 12.12, external ransomware attack confirmed [Reported]
- Outage of unmanned kiosks and POS at some franchise stores and of the company's own ordering app Bon Order [Reported]
- Related servers cut off and reported to the relevant agencies. Whether personal data was leaked is undisclosed [Reported]
- 12.24: Bon IF said an outside investigation found no personal data leak. It reported to KISA on 12.13 and to the PIPC on 12.15 [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: Rechecked the original SBS article (2026.12.14): ransomware family, intrusion path and POS supplier not stated; Bon IF (본아이에프) described it only as a 'server outage'; searches: 'Bon Group ransomware Bonjuk kiosk POS', 'Bon Group ransomware Bon Order outage', 'Bon IF ransomware hacking', 'Bon Group Korea ransomware Bonjuk' — no mention in follow-up reports, ASEC or ransomware tracking pages; Digital Daily (디지털데일리) 12.14 (ransomware family, intrusion path and POS supplier not stated); News Space (뉴스스페이스) 12.14 (23:00 on 12.12 is only the detection time, not the initial intrusion time; distinction between attack damage and blocking measures undisclosed); IT Daily (아이티데일리) 12.15 (app still showed a 'server outage' pop-up at 09:00 on 12.15; family and path not stated); expanded search 'Bon Group Bonjuk ransomware hacking whether personal data leaked'

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking external access paths to the servers connected to POS and kiosks.
- **Store ordering:** Provide an offline mode so store payments keep working even during server outages.

## References

- SBS, Bon Group hit by ransomware attack (2026.12.14): https://news.sbs.co.kr/news/endPage.do?news_id=N1008891738
- Digital Daily, Bon IF says ransomware probe found no personal data leak (2026.12.24): https://www.ddaily.co.kr/page/view/2026122417372821623

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 · 3.8 · 4.5
