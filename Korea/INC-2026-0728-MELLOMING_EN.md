# [Incident Record] Melloming (멜로밍)

> Summary: Scale undisclosed; all email addresses, some real names and phone numbers. Member data queried with a stolen internal API key and posted on GitHub.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0728-MELLOMING |
| Target | Melloming |
| Category | Domestic |
| Occurred | 7.27 |
| Disclosed | 7.28 |
| Type | API key theft |
| Damage | Scale undisclosed; all email addresses, some real names and phone numbers |
| Cause | Member data queried with a stolen internal API key and posted on GitHub |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Member data queried with a stolen internal API key and posted on GitHub
- 7.27 22:42 leak began; 23:02 member data posted on GitHub [Official]
- 23:25 detected; 23:39 service emergency shutdown [Official]
- 7.28 0:06 reported to KISA, request to block the GitHub post [Official]

## 2. Attack Techniques

- At 23:08 on July 27, identity-verified member data was posted to GitHub a second time. [Official] ([Everynews (에브리뉴스), Melloming personal data leak… API key stolen (2026.7.29)](http://www.everynews.co.kr/news/articleView.html?idxno=48400))
- At 23:32 the company asked KISA, and at 23:38 asked GitHub directly, to block the post. [Official] ([Everynews, Melloming personal data leak… API key stolen (2026.7.29)](http://www.everynews.co.kr/news/articleView.html?idxno=48400))
- How the API key was exposed and the scope of its permissions are under investigation. [Reported] ([Economy Science (이코노미사이언스), Melloming personal data posted on GitHub 20 minutes after hack (2026.7.28)](https://www.e-science.co.kr/news/articleView.html?idxno=132522))
- No leak of passwords or authentication tokens has been confirmed. [Reported] ([Economy Science, Melloming personal data posted on GitHub 20 minutes after hack (2026.7.28)](https://www.e-science.co.kr/news/articleView.html?idxno=132522))

## 3. Prevention Checkpoints

- **Internal API keys:** Narrow key permissions to the lookup scope actually needed and rotate keys regularly.
- **Member data lookups:** Detect and cut off bulk queries that sweep all members with a single key.

## References

- Economy Science, Melloming personal data posted on GitHub 20 minutes after hack (2026.7.28): https://www.e-science.co.kr/news/articleView.html?idxno=132522
- Everynews, Melloming personal data leak… API key stolen in hack, real names and phone numbers exposed (2026.7.29): http://www.everynews.co.kr/news/articleView.html?idxno=48400

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
