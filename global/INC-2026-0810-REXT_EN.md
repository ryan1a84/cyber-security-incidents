# [Incident Record] REXT (retailer operating WonderGOO, Shinseido (신세이도), JEANS MATE; Japan)

> Summary: Ransomware infection of retail chain REXT's internal network. Some stores of several brands closed; cash-only payments.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0810-REXT |
| Target | REXT (retailer operating WonderGOO, Shinseido, JEANS MATE; Japan) |
| Category | Overseas |
| Occurred | 8.9 |
| Disclosed | 8.10 |
| Type | Ransomware |
| Damage | Some WonderGOO, 新星堂 (Shinseido) and other stores closed or services restricted |
| Cause | Ransomware infection of internal network; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- REXT Holdings announced on August 10 that part of subsidiary REXT's internal network had been hit by ransomware [Official].
- Some WonderGOO, WonderREX, 新星堂 (Shinseido), HAPiNS and JEANS MATE stores closed or restricted services, and JEANS MATE stores in principle accepted only cash [Reported].
- ScanNetSecurity reported that RIZAP's "APORITO" business also suffered a system failure [Reported].

## 2. Attack Techniques

- On August 9, damage from unauthorized access by ransomware was confirmed in part of REXT's internal network systems. [Official] ([ScanNetSecurity, Ransomware attack on REXT affects some stores (2026.8)](https://scan.netsecurity.ne.jp/article/2026/08/18/55952.html))
- Whether data leaked and the attack group were not disclosed as of the article. [Reported] ([ScanNetSecurity, Ransomware attack on REXT affects some stores (2026.8)](https://scan.netsecurity.ne.jp/article/2026/08/18/55952.html))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: ScanNetSecurity (citing REXT's 1st and 2nd updates), ScanNetSecurity August ransomware list.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing connection points between store POS/inventory systems and the HQ office network, and external access devices such as VPNs.
- **Reducing damage:** Prepare emergency operating procedures so store payments and sales keep running without HQ systems.

## References

- ScanNetSecurity, Ransomware attack on REXT affects some stores including WonderGOO and Shinseido (2026.8.18): https://scan.netsecurity.ne.jp/article/2026/08/18/55952.html
- ScanNetSecurity, August 2026 ransomware article list (2026.8): https://scan.netsecurity.ne.jp/special/3308/202608/%E3%83%A9%E3%83%B3%E3%82%B5%E3%83%A0%E3%82%A6%E3%82%A7%E3%82%A2

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
