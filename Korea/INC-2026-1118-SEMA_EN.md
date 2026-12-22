# [Incident Record] Science and Technology Mutual Aid Association (과학기술인공제회)

> Summary: About 210,000 member records, 16 data types including resident registration numbers and passwords (encrypted). Intrusion exploiting a server security vulnerability; unauthorized viewing of personal information.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1118-SEMA |
| Target | Science and Technology Mutual Aid Association |
| Category | Domestic |
| Occurred | 11.8 |
| Disclosed | 11.18 |
| Type | Web service intrusion |
| Damage | About 210,000 member records, 16 data types including resident registration numbers and passwords (encrypted) |
| Cause | Intrusion exploiting a server security vulnerability; unauthorized viewing of personal information |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Intrusion exploiting a server security vulnerability; unauthorized viewing of personal information
- Intrusion around 04:00 on 11.8, recognized around 21:30 the same day [Reported]
- Leak confirmed by an external security firm's investigation on 11.25; text message notifications from 11.27 [Reported]
- Malware removed, access blocked, vulnerability patched, reported to relevant authorities [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: Yonhap News (연합뉴스) report on the association as republished (koreancenter) (2026.11.27); Special Times (스페셜타임스) report (2026.11.27) — vulnerability type, malware and target server undisclosed, only 04:10 intrusion and 21:32 recognition confirmed; search for 'Science and Technology Mutual Aid Association hacking vulnerability malware web shell'; Byline Network (바이라인네트워크) 11.27 (vulnerability, server and malware type not stated); MTN 11.27 (vulnerability type not stated); Yonhap News roundup republished by Korean Center (한민족센터) 11.27

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking unapplied security patches and externally exposed services on the member information server.
- **Member resident registration numbers:** Store member resident registration numbers separately and examine whether they need to be kept at all.

## References

- Byline Network, 210,000 member records leaked at Science and Technology Mutual Aid Association (2026.11.27): https://byline.network/2026/11/27-711/
- Money Today Broadcasting (머니투데이방송), Science and Technology Mutual Aid Association also hacked… 210,000 member records leaked (2026.11.27): https://news.mtn.co.kr/article/2026112714154880272

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8, 4.5
