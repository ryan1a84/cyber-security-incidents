# [Incident Record] Joycity

> Summary: Claimed leak of tens of GB including source code; company denies core data was leaked. Ransomware group AuditTeam breached the internal network, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0409-JOYCITY |
| Target | Joycity (조이시티) |
| Category | Domestic Game |
| Occurred | Undisclosed |
| Disclosed | 4.9 |
| Type | - |
| Damage | Claimed leak of tens of GB including source code; company denies core data was leaked |
| Cause | Ransomware group AuditTeam breached the internal network, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Ransomware group AuditTeam breached the internal network, path undisclosed
- 4.8: AuditTeam listed Joycity on its dark web leak site and demanded negotiation [Reported]
- The published data included a Notepad file storing admin accounts and passwords in plaintext [Reported]
- The company said it detected malware the previous month, isolated and cleaned it, and that personal data servers were unaffected; reported to KISA [Official]
- Not confirmed: The leak scope rests mainly on the attacker's claims; the company acknowledged the hack but denied that important data was leaked.

## 2. Attack Techniques

- A tracking site estimated the attack date as March 5, 34 days before the posting (April 8). [Claimed] ([ransomware.live, AuditTeam victim list joycity (posted 2026.4.8)](https://www.ransomware.live/id/am95Y2l0eUBBdWRpdFRlYW0=))
- 13 employees infected with infostealers related to joycity.com were counted, but a link to this intrusion is unconfirmed. [Claimed] ([ransomware.live, AuditTeam victim list joycity (posted 2026.4.8)](https://www.ransomware.live/id/am95Y2l0eUBBdWRpdFRlYW0=))
- The published data contained the internal file server structure, development directories and project folders. [Reported] ([News Journalism (뉴스저널리즘), Joycity hit by ransomware… admin accounts stored in Notepad (2026.4.14)](https://www.ngetnews.com/news/articleView.html?idxno=549837))
- Which system the admin accounts in the Notepad file belonged to has not been confirmed. [Reported] ([News Journalism, Joycity hit by ransomware… admin accounts stored in Notepad (2026.4.14)](https://www.ngetnews.com/news/articleView.html?idxno=549837))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing access paths to internal file servers and PCs infected with infostealers.
- **Admin accounts:** Find and remove admin passwords written in plaintext in Notepad files and the like.

## References

- News Journalism, Joycity hit by ransomware… admin accounts stored in Notepad (2026.4.14): https://www.ngetnews.com/news/articleView.html?idxno=549837
- ransomware.live, AuditTeam victim list joycity (posted 2026.4.8): https://www.ransomware.live/id/am95Y2l0eUBBdWRpdFRlYW0=

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
