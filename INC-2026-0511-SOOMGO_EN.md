# [Incident Record] Brave Mobile (Soomgo)

> Summary: About 4,000 people (reported), masked card numbers, etc. Suspected external intrusion and hacker extortion, intrusion path unconfirmed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0511-SOOMGO |
| Target | Brave Mobile (브레이브모바일) (Soomgo (숨고)) |
| Category | Domestic |
| Occurred | 4.27 |
| Disclosed | 5.11 |
| Type | Web service intrusion |
| Damage | About 4,000 people (reported), masked card numbers, etc. |
| Cause | Suspected external intrusion and hacker extortion, intrusion path unconfirmed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Suspected external intrusion and hacker extortion, intrusion path unconfirmed
- 4.27: Signs of external intrusion and leakage recognized; a hacker claimed a leak and demanded payment [Reported]
- 5.11: Website notice, individual notification of affected people, report to security authorities [Official]
- Vulnerability fixed and an external security firm brought in; criticized for a slow response with no app/push notification [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: Boannews (보안뉴스) 5.11 original article (no intrusion path or extortion details); search '숨고 해킹 원인 해커 협박 침투 경로'; search: 숨고 개인정보 유출 해커 협박 원인 과징금; search: 숨고 해킹 4천명 카드번호 유출 해커 금전 요구; search: 숨고 브레이브모바일 해킹 개인정보위 조사 침투 원인; search: 숨고 개인정보 유출 공지 해커 마스킹 카드번호

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing externally exposed web/APIs and access controls on admin accounts.

## References

- Boannews, Soomgo posts notice of suspected personal data leak... begins proactive response (2026.5.11): http://www.boannews.com/news/articleView.html?idxno=143558
- Newspim (뉴스핌), Fast response is key… controversy over Soomgo's handling of personal data leak (2026.5.12): https://www.newspim.com/news/view/20260512000936

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
