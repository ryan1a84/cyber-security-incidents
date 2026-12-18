# [Incident Record] Korea City Air Terminal (한국도심공항) (Official Website)

> Summary: Whether personal information leaked is under investigation (unconfirmed at time of notice). Signs of external intrusion; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0826-KCAT |
| Target | Korea City Air Terminal (Official Website) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 8.26 |
| Type | Website compromise |
| Damage | Whether personal information leaked is under investigation (unconfirmed at time of notice) |
| Cause | Signs of external intrusion; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 8.26: The company posted a notice on its official website that it had found signs of external intrusion and was inspecting the related systems. It said there was no evidence yet of a customer personal information leak and that it was investigating access and leakage with a specialist organization. [Official]
- 8.26: It said it would notify customers as required by law if a leak is confirmed, and as a precaution advised them to change their website passwords immediately. [Official]

## 2. Attack Techniques

- The intrusion path and cause were not disclosed; the company said only that it was inspecting with an external specialist firm. [Reported] ([Boannews (보안뉴스), Signs of compromise detected on Korea City Air Terminal website... successive personal information leaks prompt 'advisory' (2026.8.31)](https://www.boannews.com/news/articleView.html?idxno=145559))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: general search on the Korea City Air Terminal compromise; Boannews 8.31 article

## 3. Prevention Checkpoints

- **Cause undisclosed:** Inspect the access paths between the website and the member DB, check for web shells and tampered files, and reopen only after applying the vulnerability assessment results.
- **Cause undisclosed:** If the investigation confirms a leak, finalize the items and scale and issue a new notice, and monitor anomalous login attempts in preparation for password-reuse attacks.

## References

- Boannews, Signs of compromise detected on Korea City Air Terminal website... successive personal information leaks prompt 'advisory' (2026.8.31): https://www.boannews.com/news/articleView.html?idxno=145559

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
