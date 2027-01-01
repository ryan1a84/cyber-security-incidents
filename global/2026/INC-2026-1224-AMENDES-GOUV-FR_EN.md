# [Incident Record] Amendes.gouv.fr (online traffic fine payment, ANTAI, France)

> Summary: Online fine payment suspended; leak of 2.7 million fines is only a claim. Prosecutors say ANSSI confirmed a compromise, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-AMENDES-GOUV-FR |
| Target | Amendes.gouv.fr (online traffic fine payment, ANTAI, France) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.24 |
| Type | Service outage |
| Damage | Online fine payment suspended; leak of 2.7 million fines is only a claim |
| Cause | Prosecutors say ANSSI confirmed a compromise, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- France's Interior Ministry suspended online payment of fines as a precaution on December 24. Other channels such as phone and tobacco shops still work. [Reported]
- The Paris prosecutor told Le Monde that the cyber agency ANSSI had confirmed the compromise and opened a preliminary investigation. The ministry says nothing shows unauthorized access to the ANTAI system and that no personal data is affected so far. [Reported]
- The attacker claims to have published 2.7 million fine records. [Claimed]

## 2. Attack Techniques

- The ministry says the data sits with an outside payment provider, which it has not named. [Reported] ([Clubic, Online payment of fines suspended after leak of 2.7 million tickets (2026.12)](https://www.clubic.com/actualite-645763-le-paiement-en-ligne-des-amendes-est-suspendu-apres-la-fuite-de-2-7-millions-de-pv-et-le-delai-pour-payer-est-plus-court-de-15-jours-par-cheque.html))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([Clubic, Online payment of fines suspended after leak of 2.7 million tickets (2026.12)](https://www.clubic.com/actualite-645763-le-paiement-en-ligne-des-amendes-est-suspendu-apres-la-fuite-de-2-7-millions-de-pv-et-le-delai-pour-payer-est-plus-court-de-15-jours-par-cheque.html))
- Where we looked: Clubic (citing Le Monde). The Le Monde, franceinfo and ICI originals could not be opened.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the investigation reports, the agency and the payment provider should preserve logs and replace integration keys.
- **Limit data at the payment provider:** Give the provider only the reference and amount needed for payment, and have it deleted once paid.
- **Warn about fake fine messages:** Fake fine messages may rise, so publish the official payment channels clearly.

## References

- Clubic, Online payment of fines suspended after leak of 2.7 million tickets (2026.12.25): https://www.clubic.com/actualite-645763-le-paiement-en-ligne-des-amendes-est-suspendu-apres-la-fuite-de-2-7-millions-de-pv-et-le-delai-pour-payer-est-plus-court-de-15-jours-par-cheque.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
