# [Incident Record] Everlight Radiology (imaging reads, used by Queensland and Canberra public hospitals, Australia)

> Summary: Public hospital patients' names, addresses, birth dates, Medicare details; over 380 in Canberra. Imaging vendor's system breached; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-EVERLIGHT-RADIOLOGY |
| Target | Everlight Radiology (imaging reads, used by Queensland and Canberra public hospitals, Australia) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.23 |
| Type | Supply chain |
| Damage | Public hospital patients' names, addresses, birth dates, Medicare details; over 380 in Canberra |
| Cause | Imaging vendor's system breached; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.23: The vendor told two Queensland health services of the breach. Fifteen patients were identified at first. [Official]
- Patients from Mackay, Townsville and Darling Downs were added later. [Official]
- 12.24: Canberra Health Services said data of imaging patients from 2019 to 2025 was accessed. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Official] ([Queensland Government, Cyber response (2026.12.29)](https://www.cdsb.qld.gov.au/news/cyber-response))
- Where we looked: the Queensland notice, IronSights. Only the headline of the Canberra Times story was seen.

## 3. Prevention Checkpoints

- **Outsourced reads:** State in the contract when the vendor deletes images and patient data.
- **Client hospitals:** Get a list of how much old patient data the vendor still holds.

## References

- Queensland Government, Cyber response (2026.12.29): https://www.cdsb.qld.gov.au/news/cyber-response
- IronSights, Australian Data Breaches 2026 (2026.12.31): https://ironsights.com.au/australian-data-breach-tracker/2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
