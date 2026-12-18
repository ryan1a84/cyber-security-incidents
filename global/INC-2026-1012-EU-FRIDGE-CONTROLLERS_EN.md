# [Incident Record] Tampering with refrigeration equipment at European supermarkets and blood centers (France and 9 other countries, 10 in total)

> Summary: About 700 stores in France; additional damage in 9 countries on 11.2. Internet-exposed refrigeration controllers remotely manipulated via weak passwords.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1012-EU-FRIDGE-CONTROLLERS |
| Target | Tampering with refrigeration equipment at European supermarkets and blood centers (France and 9 other countries, 10 in total) |
| Category | Overseas |
| Occurred | 10.11 |
| Disclosed | 10.12 |
| Type | Service outage |
| Damage | About 700 stores in France; additional damage in 9 countries on 11.2 |
| Cause | Remote manipulation of internet-exposed refrigeration controllers with weak passwords |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On the night of October 11–12, refrigeration settings at French supermarkets were changed and the fridges warmed up. The Paris prosecutor's office said about 700 stores were affected [Official].
- More than 300 Intermarché and Netto stores, Coopérative U, E.Leclerc, Monoprix and others were affected, followed by discarded goods and more than 15 fires [Reported].
- On November 2, a second wave hit stores in 9 countries including Belgium, Ireland, Sweden and Italy, and refrigeration equipment at French blood centers was also targeted [Reported].
- The French government named a unit under Iran's Islamic Revolutionary Guard Corps (IRGC) as being behind it and issued international arrest warrants for three people [Official].

## 2. Attack Techniques

- ANSSI said Danfoss AK-SM and AK-SC series refrigeration controllers were directly exposed to the internet without firewalls or network segmentation. [Official] ([Le Monde Informatique, Frigos de supermarchés piratés : l'Anssi pointe des failles de sécurité élémentaires (2026.10.22)](https://www.lemondeinformatique.fr/cybersecurite-conformite/2026-10-22-frigos-de-supermarches-pirates-l-anssi-pointe-des-failles-de-securite-elementaires))
- The management interfaces were protected only by weak passwords, and ANSSI judged it was not a zero-day or an advanced attack. [Official] ([Le Monde Informatique, Frigos de supermarchés piratés : l'Anssi pointe des failles de sécurité élémentaires (2026.10.22)](https://www.lemondeinformatique.fr/cybersecurite-conformite/2026-10-22-frigos-de-supermarches-pirates-l-anssi-pointe-des-failles-de-securite-elementaires))
- The attackers changed the defrost settings to high temperatures. [Reported] ([ABC News, What to know about 'unprecedented' cyberattacks on refrigerators in France (2026.11.10)](https://abcnews.com/International/unprecedented-cyberattacks-refrigerators-france/story?id=138028066))
- Stores hit in the second wave also used Danfoss external refrigeration control systems, and the affected equipment in Estonia was an older model. [Reported] ([Euronews, Which countries in Europe have been hit by supermarket fridge cyber incidents (2026.11.3)](https://www.euronews.com/2026/11/03/which-countries-in-europe-have-been-hit-by-supermarket-fridge-cyber-incidents))

## 3. Prevention Checkpoints

- **Remote equipment management:** Take refrigeration and HVAC controllers off the internet, and open remote management only via VPN and allowlisted IPs.
- **Admin passwords:** Change weak passwords and plan replacement of discontinued equipment.
- **Temperature alerts:** Receive setpoint changes and temperature anomalies as separate alerts so you can respond at night as well.

## References

- Le Monde Informatique, Hacked supermarket fridges: ANSSI points to basic security flaws (Frigos de supermarchés piratés : l'Anssi pointe des failles de sécurité élémentaires) (2026.10.22): https://www.lemondeinformatique.fr/cybersecurite-conformite/2026-10-22-frigos-de-supermarches-pirates-l-anssi-pointe-des-failles-de-securite-elementaires
- Euronews, Which countries in Europe have been hit by supermarket fridge cyber incidents (2026.11.3): https://www.euronews.com/2026/11/03/which-countries-in-europe-have-been-hit-by-supermarket-fridge-cyber-incidents
- ABC News, What to know about 'unprecedented' cyberattacks on refrigerators in France (2026.11.10): https://abcnews.com/International/unprecedented-cyberattacks-refrigerators-france/story?id=138028066

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
