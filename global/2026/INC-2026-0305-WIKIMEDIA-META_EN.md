# [Incident Record] Wikimedia Foundation Meta-Wiki (US)

> Summary: A malicious user script ran under a privileged account, infected global JS and vandalized pages for 23 minutes.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0305-WIKIMEDIA-META |
| Target | Wikimedia Foundation Meta-Wiki (US) |
| Category | Overseas |
| Occurred | 3.5 |
| Disclosed | 3.5 |
| Type | Web defacement |
| Damage | About 3,996 pages vandalized, scripts of 85 users replaced |
| Cause | A dormant malicious user script ran under a staff account and infected global JS |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Distribution integrity (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On March 5, a self-propagating JavaScript worm was active on Wikimedia Meta-Wiki for 23 minutes [Official].
- Editing was temporarily restricted, and the foundation said there was no evidence of permanent damage or personal data leakage [Official].

## 2. Attack Techniques

- A user script (test.js) uploaded to Russian Wikipedia in March 2024 was executed, changing global JavaScript files. [Reported] ([BleepingComputer, Wikipedia hit by self-propagating JavaScript worm that vandalized pages (2026.3)](https://www.bleepingcomputer.com/news/security/wikipedia-hit-by-self-propagating-javascript-worm-that-vandalized-pages/))
- Edit history suggests a Wikimedia staff account first ran this script while testing user script functionality; whether this was intentional, a mistake or an account takeover has not been confirmed. [Reported] ([BleepingComputer, Wikipedia hit by self-propagating JavaScript worm that vandalized pages (2026.3)](https://www.bleepingcomputer.com/news/security/wikipedia-hit-by-self-propagating-javascript-worm-that-vandalized-pages/))
- The worm planted a loader in logged-in users' common.js and, where it had permission, in the global MediaWiki:Common.js, and edited arbitrary pages. [Reported] ([BleepingComputer, Wikipedia hit by self-propagating JavaScript worm that vandalized pages (2026.3)](https://www.bleepingcomputer.com/news/security/wikipedia-hit-by-self-propagating-javascript-worm-that-vandalized-pages/))
- The foundation explained that dormant code was activated during a security review. [Official] ([BleepingComputer, Wikipedia hit by self-propagating JavaScript worm that vandalized pages (2026.3)](https://www.bleepingcomputer.com/news/security/wikipedia-hit-by-self-propagating-javascript-worm-that-vandalized-pages/))

## 3. Prevention Checkpoints

- **Script execution by privileged accounts:** Prevent accounts that can edit global JS from running scripts uploaded by other users. (based on inferred path)
- **Monitoring global script changes:** Treat changes to site-wide scripts such as Common.js as subject to immediate alerting and review.
- **Dormant malicious code:** Periodically scan old user scripts and remove malicious loaders.

## References

- BleepingComputer, Wikipedia hit by self-propagating JavaScript worm that vandalized pages (2026.3.5): https://www.bleepingcomputer.com/news/security/wikipedia-hit-by-self-propagating-javascript-worm-that-vandalized-pages/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
