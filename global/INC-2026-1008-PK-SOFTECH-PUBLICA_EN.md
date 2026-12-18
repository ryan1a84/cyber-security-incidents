# [Incident Record] Swiss Pension Funds (Publica, etc.) via PK Softech (Switzerland)

> Summary: Estimated over 100,000 federal employees (AHV numbers, salaries, bank accounts). Pension fund software supplier breached by Akira; real data kept for testing.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1008-PK-SOFTECH-PUBLICA |
| Target | Swiss Pension Funds (Publica, etc.) via PK Softech (Switzerland) |
| Category | Overseas |
| Occurred | Late September |
| Disclosed | 10.8 |
| Type | Ransomware |
| Damage | Estimated over 100,000 federal employees (AHV numbers, salaries, bank accounts) |
| Cause | Pension fund software supplier breached by Akira; real data kept for testing |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Swiss federal pension fund Publica disclosed on October 8 that data had been exfiltrated in an attack on an external software supplier. The supplier detected the attack in late September [Official].
- The supplier is pension fund management software vendor PK Softech, and other customers such as the City of Zurich pension fund (PKZH) and the Bern pension fund also investigated the impact [Reported].
- Tages-Anzeiger reported that data on more than 100,000 federal employees was involved, but there is no official confirmation [Reported]. PKZH said AHV numbers, salaries and bank accounts (IBAN) were included [Reported].

## 2. Attack Techniques

- The federal prosecutor said ransomware group Akira exfiltrated the data and merged this case into its existing Akira investigation. [Official] ([watson, Pension fund data stolen by hackers: why the case raises new questions (2026.11)](https://www.watson.ch/schweiz/digital/705538861-pk-softech-ag-und-publica-ransomware-attacke-wirft-neue-fragen-auf))
- PKZH said it had sent real member data to the supplier for software migration testing. PK Softech also acknowledged that non-pseudonymized data may have been in test systems during the project. [Reported] ([watson, Pension fund data stolen by hackers: why the case raises new questions (2026.11)](https://www.watson.ch/schweiz/digital/705538861-pk-softech-ag-und-publica-ransomware-attacke-wirft-neue-fragen-auf))
- On December 15, Publica acknowledged that the test data sent to the supplier had only been pseudonymized, so individuals could be identified. Because the attacker destroyed part of the data, the scope of the leak could not be fully determined. [Official] ([Swiss Cybersecurity, Update: Publica admits errors in data anonymization (2026.12)](https://www.swisscybersecurity.net/news/2026-10-08/bundespensionskasse-publica-meldet-datenabfluss))
- How the attacker first got into the supplier was not disclosed. [Reported] ([bluewin, Data Breach Following a Cyberattack on the Federal Pension Fund (2026.10.8)](https://www.bluewin.ch/en/news/data-breach-following-a-cyberattack-on-the-federal-pension-fund-li.3628219))

## 3. Prevention Checkpoints

- **Test data:** Verify that test data handed to an outsourced processor is actually anonymized before handing it over.
- **Retention at the outsourced processor:** Include confirmation of deletion of data after projects end in contracts and periodic reviews.
- **Scoping damage:** Maintain in advance a list of what data was entrusted to each outsourced processor.

## References

- bluewin, Data Breach Following a Cyberattack on the Federal Pension Fund (2026.10.8): https://www.bluewin.ch/en/news/data-breach-following-a-cyberattack-on-the-federal-pension-fund-li.3628219
- watson, Pension fund data stolen by hackers: why the case raises new questions (2026.11): https://www.watson.ch/schweiz/digital/705538861-pk-softech-ag-und-publica-ransomware-attacke-wirft-neue-fragen-auf
- Swiss Cybersecurity, Update: Publica admits errors in data anonymization (2026.12): https://www.swisscybersecurity.net/news/2026-10-08/bundespensionskasse-publica-meldet-datenabfluss

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
