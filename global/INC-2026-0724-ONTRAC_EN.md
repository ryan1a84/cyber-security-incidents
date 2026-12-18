# [Incident Record] OnTrac (OnTrac/LaserShip, USA)

> Summary: Customer data leaked after an intrusion into a US parcel carrier's internal network. Scale, items and path mostly undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0724-ONTRAC |
| Target | OnTrac (OnTrac/LaserShip, USA) |
| Category | Overseas |
| Occurred | 3.20 |
| Disclosed | 7.24 |
| Type | Data leak |
| Damage | Customer names and other data leaked, scale undisclosed |
| Cause | Internal network intrusion, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- US parcel carrier OnTrac (formerly LaserShip) notified customers that their data leaked in an internal network breach [Official].
- Files were accessed on March 20–22 and the breach was detected on March 23. Disclosure came in July.

## 2. Attack Techniques

- The attacker accessed some files on March 20–22, and the company detected it on March 23. [Official] ([BleepingComputer, OnTrac notifies customers of data breach after network hack (2026.07)](https://bleepingcomputer.com/news/security/ontrac-notifies-customers-of-data-breach-after-network-hack))
- The items were redacted in the sample notification letter, so it is not confirmed what data besides names was taken. [Official] ([BleepingComputer, OnTrac notifies customers of data breach after network hack (2026.07)](https://bleepingcomputer.com/news/security/ontrac-notifies-customers-of-data-breach-after-network-hack))
- The company said it took steps so that the data "was recovered and will not be distributed." The outlet viewed this wording as suggesting possible negotiation. [Official] ([BleepingComputer, OnTrac notifies customers of data breach after network hack (2026.07)](https://bleepingcomputer.com/news/security/ontrac-notifies-customers-of-data-breach-after-network-hack))
- Where we looked: BleepingComputer, CM-Alliance July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking remote access paths into the internal network and the patch status of externally exposed servers.
- **Notification delay:** Prepare impact analysis procedures in advance to shorten the four-month gap between detection and notification.

## References

- BleepingComputer, OnTrac notifies customers of data breach after network hack (2026.7.24): https://bleepingcomputer.com/news/security/ontrac-notifies-customers-of-data-breach-after-network-hack
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
