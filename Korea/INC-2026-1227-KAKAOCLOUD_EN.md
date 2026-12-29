# [Incident Record] Kakao Enterprise (카카오엔터프라이즈) (KakaoCloud)

> Summary: Customer emails, names, passwords and signs of leaked cloud access keys; scale undisclosed. Admin account taken over, then internal systems accessed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1227-KAKAOCLOUD |
| Target | Kakao Enterprise (카카오엔터프라이즈) (KakaoCloud) |
| Category | Domestic |
| Occurred | 12.24 |
| Disclosed | 12.27 |
| Type | Admin account takeover |
| Damage | Customer emails, names, passwords and signs of leaked cloud access keys; scale undisclosed |
| Cause | Admin account taken over, then internal systems accessed |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.24, about 20:16: KakaoCloud saw abnormal access and an admin account was taken over. [Reported]
- 12.27: The company posted a notice and reported to KISA. Some outlets date the notice 12.28. [Reported]
- Some one-way hashed passwords show signs of being cracked, so all were reset. [Reported]
- No spread into customer systems is confirmed so far. [Reported]

## 2. Attack Techniques

- The attacker used the stolen admin account, then reached internal systems. [Reported] ([Daily Secu, KakaoCloud hacked (2026.12.29)](https://www.dailysecu.com/news/articleView.html?idxno=210575))
- How the admin account was taken is undisclosed. [Reported] ([ZDNet Korea, KakaoCloud also hacked (2026.12.28)](https://zdnet.co.kr/view/?no=20261228181612))
- Where we looked: Daily Secu, ZDNet Korea. The company notice was not read directly.

## 3. Prevention Checkpoints

- **Customers:** Reissue access and secret keys, and review new accounts and resources created since 12.24.
- **Admin accounts:** Use passkeys for cloud admin logins and restrict where they can come from.

## References

- Daily Secu, KakaoCloud hacked (2026.12.29): https://www.dailysecu.com/news/articleView.html?idxno=210575
- ZDNet Korea, KakaoCloud also hacked (2026.12.28): https://zdnet.co.kr/view/?no=20261228181612

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
