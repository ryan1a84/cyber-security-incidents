# [Incident Record] Craneware (UK)

> Summary: Internal data leaked from a vendor supplying cost and billing software to about 2,000 US hospitals. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0720-CRANEWARE |
| Target | Craneware (UK) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.20 |
| Type | Data leak |
| Damage | Employee and client data leaked; about 2,000 US hospital customers |
| Cause | Intrusion into internal data environment; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- UK-based Craneware, which supplies hospital finance and billing software to about 2,000 US hospitals, disclosed the breach in a London AIM filing [Official].
- Files in part of its internal data environment were viewed and copied in bulk, including employee data and some customer and partner records. It did not say whether patient information was included.
- Comparitech summarized that the Chaos group claimed to have stolen 960GB [Claimed]. Hospital services did not stop.

## 2. Attack Techniques

- An intruder accessed a subset of the internal data environment, and the company reported to the FBI and the UK ICO. [Official] ([The Record, Software provider for US hospitals reports customer data breach (2026.07)](https://therecord.media/software-provider-for-us-hospitals-customer-data-breach))
- It said the intrusion was contained and that company operations and hospital services were not affected. [Official] ([The Record, Software provider for US hospitals reports customer data breach (2026.07)](https://therecord.media/software-provider-for-us-hospitals-customer-data-breach))
- The Chaos group claimed the attack and the theft of 960GB. [Claimed] ([Comparitech, Ransomware roundup: July 2026 (2026.08)](https://www.comparitech.com/news/ransomware-roundup-july-2026/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: The Record (citing the filing), Comparitech, WiseGuru weekly roundup. [Reported] ([WiseGuru, Weekly Review 2026-07-20 (2026.07)](https://buttondown.com/WiseGuru/archive/weekly-review-2026-07-20/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing external access paths and admin accounts of internal file stores where client data accumulates.
- **Supplier checks:** Hospitals and companies should confirm where and how much customer data their critical software suppliers keep.

## References

- The Record, Breach at US hospital software supplier Craneware (2026.7.20): https://therecord.media/software-provider-for-us-hospitals-customer-data-breach
- Comparitech, Ransomware roundup: July 2026 (2026.8.5): https://www.comparitech.com/news/ransomware-roundup-july-2026/
- WiseGuru, Weekly Review 2026-07-20 (2026.7.20): https://buttondown.com/WiseGuru/archive/weekly-review-2026-07-20/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
