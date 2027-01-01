# [Incident Record] 80+ Flemish municipalities via Inovim (Belgium)

> Summary: About 1.2 million people claimed (national register numbers, eID, IBAN). The recycling center software vendor's storage server management page was exposed with a weak password and no MFA.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1125-INOVIM-FLANDERS |
| Target | 80+ Flemish municipalities via Inovim (Belgium) |
| Category | Overseas |
| Occurred | 11.6–11.14 |
| Disclosed | 11.25 |
| Type | Supply chain |
| Damage | About 1.2 million people claimed (national register numbers, eID, IBAN) |
| Cause | The recycling center software vendor's storage server management page was exposed with a weak password and no MFA |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Residents' data from several municipalities leaked through a single server of Inovim, the common IT vendor for Flemish municipal recycling centers [Reported].
- Security firm Secutec estimated 82, later more than 120, municipalities and about 1.2 million people [Claimed]. We could not confirm an official count.

## 2. Attack Techniques

- The vendor left the storage server's management page open to the internet, protected only by a weak admin password with no MFA (SOCRadar analysis). [Reported] ([Cyber3Lab, Behind the Hack: How One Recycling Park Server Leaked the Data of 1.2 Million Flemish People (2026.12)](https://www.cyber3lab.be/en/news/behind-the-hack-recycling-park-server-1-2-million-flemish-people))
- Multiple customer folders sat on one server without separation and the files were unencrypted, so one credential reached every municipality's folder. [Reported] ([Cyber3Lab, Behind the Hack: How One Recycling Park Server Leaked the Data of 1.2 Million Flemish People (2026.12)](https://www.cyber3lab.be/en/news/behind-the-hack-recycling-park-server-1-2-million-flemish-people))
- The attacker issued 1,801 commands from November 6 to 14 using a DeepSeek-based AI agent (SOCRadar analysis). [Reported] ([Cyber3Lab, Behind the Hack: How One Recycling Park Server Leaked the Data of 1.2 Million Flemish People (2026.12)](https://www.cyber3lab.be/en/news/behind-the-hack-recycling-park-server-1-2-million-flemish-people))
- Leaked items are names, addresses, dates of birth, national register numbers, ID card numbers, IBANs and some vehicle plate numbers. [Reported] ([The Brussels Times, Over 100 Belgian municipalities now exposed to cyberattack (2026.11)](https://www.brusselstimes.com/2427814/over-100-belgian-municipalities-now-exposed-to-cyberattack))

## 3. Prevention Checkpoints

- **Vendor server:** Take storage device management pages off the internet and apply MFA to admin accounts.
- **Customer separation:** Write into contracts that the vendor server separates each municipality's folder with its own credentials and encryption.
- **Data held:** Question whether national register numbers and IBANs are really needed for recycling center entry, and reduce them.

## References

- Cyber3Lab, Behind the Hack: How One Recycling Park Server Leaked the Data of 1.2 Million Flemish People (2026.12): https://www.cyber3lab.be/en/news/behind-the-hack-recycling-park-server-1-2-million-flemish-people
- The Brussels Times, Over 100 Belgian municipalities now exposed to cyberattack (2026.11.28): https://www.brusselstimes.com/2427814/over-100-belgian-municipalities-now-exposed-to-cyberattack

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
