# [Incident Record] Plaud (AI voice recorder and notes service, USA)

> Summary: Some customers' recordings, transcripts and AI summaries accessed; number undisclosed (over 3 million users in all). Unauthorized access to part of its AWS storage; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-PLAUD |
| Target | Plaud (AI voice recorder and notes service, USA) |
| Category | Overseas |
| Occurred | 12.15 (detected) |
| Disclosed | 12.31 |
| Type | Data leak |
| Damage | Some customers' recordings, transcripts and AI summaries accessed; number undisclosed (over 3 million users in all) |
| Cause | Unauthorized access to part of its AWS storage; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.15: Unusual activity was detected in part of its AWS storage. [Official]
- 12.31: It announced that files in some customer workspaces were affected, 16 days after detection. [Official]
- It cannot yet tell customers which files. It said there is no evidence of misuse. [Official]

## 2. Attack Techniques

- How the storage was entered is undisclosed. [Official] ([Plaud, Security notice (2026.12.31)](https://security.plaud.ai/notice))
- Where we looked: the Plaud notice, The Cryptonomist, iTWire.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check storage keys and bucket policies and turn on object-read logging.
- **Business users:** List recordings that held confidential talks and delete old files.

## References

- Plaud, Security notice (2026.12.31): https://security.plaud.ai/notice
- The Cryptonomist, Plaud data breach (2027.1.1): https://en.cryptonomist.ch/2027/01/01/plaud-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
