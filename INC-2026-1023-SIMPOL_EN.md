# [Incident Record] Simpol (심폴) (plant specialty online store)

> Summary: Visitors redirected toward an external site; no signs of data leakage. An outsider inserted a script into the online store without authorization; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1023-SIMPOL |
| Target | Simpol (plant specialty online store) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 10.23 |
| Type | Malicious script injection into website |
| Damage | Visitors redirected toward an external site; no signs of data leakage |
| Cause | An outsider inserted a script into the online store without authorization; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.22: The company confirmed that an outsider had inserted a script into the online store without authorization, attempting to redirect visitors to an external site. [Official]
- 10.23: It posted a notice on its website about responding to security anomalies and said it removed the malicious code, changed access rights including admin accounts, and reported to KISA. [Official]
- 10.29: It was reported that there were no signs of personal information leakage so far, and whether users were actually redirected or infected had not been confirmed. [Reported]

## 2. Attack Techniques

- The attacker inserted a script into the online store website that attempted to redirect visitors to an external site. The insertion path and location were not disclosed. [Reported] ([Dailysecu (데일리시큐), Simpol, Korea's largest plant specialty online store, hacked… malicious script inserted, attempted redirects to external site (2026.10.29)](https://www.dailysecu.com/news/articleView.html?idxno=209170))
- The company advised users to clear their browser cache and, if they had run a suspicious file, to run an antivirus scan. [Reported] ([Dailysecu, Simpol, Korea's largest plant specialty online store, hacked… malicious script inserted, attempted redirects to external site (2026.10.29)](https://www.dailysecu.com/news/articleView.html?idxno=209170))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu; web search (Simpol script)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check online store admin account and FTP access logs and the patch status of the platform and plugins, and pin the list of external scripts on pages and monitor for changes.
- **Cause undisclosed:** Keep advising visitors during the incident period to clear their cache and check their PCs.

## References

- Dailysecu, Simpol, Korea's largest plant specialty online store, hacked… malicious script inserted, attempted redirects to external site (2026.10.29): https://www.dailysecu.com/news/articleView.html?idxno=209170

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
