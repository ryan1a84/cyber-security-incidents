# [Incident Record] Macromill Embrain (마크로밀엠브레인) (Panel Power)

> Summary: Phone numbers changed on 83 accounts, reward points used on 75 accounts. Account takeover by trying ID/password combinations obtained elsewhere.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0630-PANELPOWER |
| Target | Macromill Embrain (Panel Power) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 6.30 |
| Type | Credential stuffing |
| Damage | Phone numbers changed on 83 accounts, reward points used on 75 accounts |
| Cause | Account takeover by trying ID/password combinations obtained elsewhere |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Account takeover by trying ID/password combinations obtained elsewhere
- Abnormal login attempts detected, then the IPs blocked [Official]
- Suspected affected accounts checked and restored; individuals notified [Official]
- Reported to KISA; users with the same password advised to change it [Official]
- Since the actually affected accounts number in the dozens, the impact scale was lowered to Medium [Inferred].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: Boannews original article (6.30); search: 패널파워 크리덴셜 스터핑 — detection time, period and whether two-factor authentication was used are undisclosed; search: 패널파워 마크로밀엠브레인 계정 도용 크리덴셜 스터핑 개인정보위 과징금 (no reports of sanctions); search: 엠브레인 패널파워 비정상 로그인 적립금 도용 공지 2차 인증 (no follow-up besides the Boannews original)

## 3. Prevention Checkpoints

- **Login:** Group IPs and devices with high failure rates and block them in stages.
- **Phone number change:** Require one more verification via the existing number when changing it.
- **Reward point use:** Detect point use right after account information changes as an anomalous transaction.

## References

- Boannews (보안뉴스), No. 1 survey panel Embrain Panel Power hit by credential stuffing (2026.6.30): http://www.boannews.com/news/articleView.html?idxno=144402

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8, 4.5
