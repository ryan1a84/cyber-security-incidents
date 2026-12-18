# [Incident Record] Kyushu University (lab devices, Japan)

> Summary: Ransomware infection of a lab device; possible leak of 43 patients' names and surgical videos. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0610-KYUSHU-UNIV |
| Target | Kyushu University (lab devices, Japan) |
| Category | Overseas |
| Occurred | 5.25 |
| Disclosed | 6.10 |
| Type | Ransomware |
| Damage | Possible leak of 43 patients' names and surgical videos |
| Cause | Ransomware after unauthorized access to a lab device, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- A device managed by a Kyushu University lab appears to have been accessed without authorization on May 25 and infected with ransomware [Official].
- On June 10 the university announced it could not rule out that the names and surgical video data of 43 patients had been leaked externally [Official].
- Clinical data remained on individual lab devices. This is the same challenge as managing lab PCs at Korean university hospitals [Inferred].

## 2. Attack Techniques

- The university said, "On May 25, there was unauthorized access due to a cyberattack on a device managed by a lab, and it appears to have been infected with ransomware." [Official] ([ScanNetSecurity, Unauthorized access to Kyushu University lab device (九州大学 研究室端末への不正アクセス) (2026.6)](https://scan.netsecurity.ne.jp/article/2026/06/23/55549.html))
- It said, "We cannot deny the possibility that the names and surgical video data of 43 patients were leaked externally." [Official] ([ScanNetSecurity, Unauthorized access to Kyushu University lab device (九州大学 研究室端末への不正アクセス) (2026.6)](https://scan.netsecurity.ne.jp/article/2026/06/23/55549.html))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: ScanNetSecurity, Japan Cyber Watch 2026 list of ransomware in Japan.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking lab devices' remote access settings (RDP, remote management tools) and whether they are exposed externally.
- **Clinical data for research:** Keep patient videos and names only in de-identified shared storage, not on individual devices.

## References

- ScanNetSecurity, Unauthorized access to Kyushu University lab device (九州大学 研究室端末への不正アクセス) (2026.6.23): https://scan.netsecurity.ne.jp/article/2026/06/23/55549.html
- Japan Cyber Watch, Ransomware Attacks in Japan 2026: A Running List of Confirmed Cases (2026): https://japancyberwatch.com/articles/japan-ransomware-attacks-2026-tracker

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
