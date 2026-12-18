# [Incident Record] Insung Data (인성데이타) (Daegu public delivery app Daeguro, 대구로)

> Summary: About 25,000 store owners' bank account numbers, about 250 staff accounts. External intrusion, presumed via the merchant sign-up processing system.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1102-DAEGURO |
| Target | Insung Data (Daegu public delivery app Daeguro) |
| Category | Domestic |
| Occurred | 10.31 |
| Disclosed | 11.2 |
| Type | Server intrusion |
| Damage | About 25,000 store owners' bank account numbers, about 250 staff accounts |
| Cause | External intrusion, presumed via the merchant sign-up processing system |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.31: An intrusion incident occurred on the Daeguro server. [Reported]
- 11.1: Operator Insung Data detected signs around 9 p.m., ran an emergency check and reported to the Daegu Metropolitan Police Agency cyber investigation unit. [Reported]
- 11.2: Reported to KISA, notified current merchants of a suspected external intrusion via POS, and suspended withdrawals. [Official]
- 11.4: Specific details, including the bank account number leak, were sent by text message, including to owners of closed stores; in response to criticism of late notification, Daegu City explained it notified after the KISA investigation results. [Reported]

## 2. Attack Techniques

- The operator presumed the intrusion came through the system that processes merchant sign-ups, but this has not been confirmed. [Inferred] ([Yonhap News (연합뉴스) (published on Supple), 'Daeguro' hack exposes about 25,000 store owners' bank account numbers… controversy over late notification (Roundup 2) (2026.11.5)](https://supple.kr/news/cmw36ep4y1tikal9p0npiev0b))
- The operator described it as a fast AI-assisted attack, but this has not been verified. [Claimed] ([Yonhap News (published on Supple), 'Daeguro' hack exposes about 25,000 store owners' bank account numbers… controversy over late notification (Roundup 2) (2026.11.5)](https://supple.kr/news/cmw36ep4y1tikal9p0npiev0b))
- The login IDs and passwords of about 250 current and former staff who access the Daeguro system were exposed. [Reported] ([Yonhap News (published on Supple), 'Daeguro' hack exposes about 25,000 store owners' bank account numbers… controversy over late notification (Roundup 2) (2026.11.5)](https://supple.kr/news/cmw36ep4y1tikal9p0npiev0b))

## 3. Prevention Checkpoints

- **Merchant sign-up processing system:** Check input validation and file upload restrictions, and minimize externally exposed functions. (based on inferred path)
- **Operations accounts:** Change all staff account passwords and apply multi-factor authentication and access IP restrictions.
- **Settlement data:** Store store owners' bank account numbers encrypted, and detect anomalies in bulk queries and exports.

## References

- Yonhap News (published on Supple), 'Daeguro' hack exposes about 25,000 store owners' bank account numbers… controversy over late notification (Roundup 2) (2026.11.5): https://supple.kr/news/cmw36ep4y1tikal9p0npiev0b

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
