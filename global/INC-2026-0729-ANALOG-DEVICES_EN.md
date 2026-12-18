# [Incident Record] Analog Devices (USA)

> Summary: SEC 8-K disclosure by a US semiconductor company. Files exfiltrated via unauthorized access in June; a separate July matter also under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0729-ANALOG-DEVICES |
| Target | Analog Devices (USA) |
| Category | Overseas |
| Occurred | 6.23 |
| Disclosed | 7.29 |
| Type | Data leak |
| Damage | Some files exfiltrated; scope not determined |
| Cause | Unauthorized access to some systems; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Analog Devices disclosed in an SEC 8-K that it confirmed unauthorized access to some systems on June 23 and that files were exfiltrated [Official].
- It said that on July 26 it became aware of a separate, unrelated security matter and is assessing its validity and scope.
- The disclosure date is based on the filing date (7.29 inferred, "Wednesday" in the 7.30 article).

## 2. Attack Techniques

- It confirmed unauthorized access to some systems on June 23 and responded with outside experts and law enforcement. During the investigation it found that "some files" had been exfiltrated. [Official] ([The Record, Analog Devices discloses data breach (2026.07)](https://therecord.media/analog-devices-semiconductor-company-data-breach))
- To the company's knowledge, the data had not been published or used for fraud, and it did not expect a material impact on the business. [Official] ([The Record, Analog Devices discloses data breach (2026.07)](https://therecord.media/analog-devices-semiconductor-company-data-breach))
- ExfilSquad claimed to have taken 570,000 customer-related records. The company did not respond to this claim. [Claimed] ([The Record, Analog Devices discloses data breach (2026.07)](https://therecord.media/analog-devices-semiconductor-company-data-breach))
- Where we looked: The Record, BlackFog July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing externally exposed systems and accounts with access to customer data stores.
- **Exfiltration detection:** Since the exfiltration was found only during the investigation, set criteria that catch large outbound transfers in real time.

## References

- The Record, Analog Devices discloses data breach (2026.7.30): https://therecord.media/analog-devices-semiconductor-company-data-breach
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
