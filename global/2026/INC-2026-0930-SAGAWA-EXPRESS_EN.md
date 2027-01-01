# [Incident Record] Sagawa Express (parcel inquiry service, Japan)

> Summary: Up to about 53.23M sender and recipient records (with duplicates) possibly leaked. Unauthorized access to the parcel inquiry service, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0930-SAGAWA-EXPRESS |
| Target | Sagawa Express (parcel inquiry service, Japan) |
| Category | Overseas |
| Occurred | 9.30 detected |
| Disclosed | 9.30 |
| Type | Supply chain |
| Damage | Up to about 53.23M sender and recipient records (with duplicates) possibly leaked |
| Cause | Unauthorized access to the parcel inquiry service, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 9.30: Unauthorized access to the parcel inquiry service was confirmed and disclosed. Nine web services were stopped on 10.1. [Reported]
- 10.23: It put the figure at up to about 53.23 million: names, addresses and phones on labels from 6.21 to 9.30. Card data and passwords were not included. [Reported]
- Shippers were notified individually from 12.21, and their own notices followed in late December. [Reported]
- Knock-on damage (companies): up to 17,269 customers of Sharp's online shop, eyewear chain Zoff (number undisclosed) and others. [Reported]
- Knock-on damage (local government): 7,891 baby goods deliveries in Tokyo, up to about 11,200 voucher shipments in Kyoto and up to 517 pregnant women in Kamakura. [Official/Reported]
- On 12.25 possible leaks were also announced for 281 Saitama Prefecture survey staff and up to 510 Hiroshima City senior gift recipients. [Reported]
- Bizen (145 records), Asakuchi, Tamano, Taku, Bifuka and Sakai, which shipped hometown-tax gifts, also announced possible leaks. [Reported]
- On 12.28 possible leaks were also announced for 21 Fukuyama City tax gift parcels and about 220 contacts in Tokyo's PCR test quality program. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. The company is investigating with an outside body. [Reported] ([INTERNET Watch, 佐川急便、不正アクセスで最大5323万件の個人情報流出の可能性 (2026.10.23)](https://internet.watch.impress.co.jp/docs/news/2150814.html))
- Where we looked: INTERNET Watch, Tokyo notice, Business+IT, issoh summary, Nextlabs list. Sagawa's own notices were not read directly.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Make tracking pages and APIs return no names, addresses or phone numbers.
- **Label retention:** Move label data out of the inquiry service once delivery ends.
- **Shippers and local governments:** Keep shipment lists searchable by date so recipients can be told after a carrier breach.

## References

- INTERNET Watch, 佐川急便、不正アクセスで最大5323万件の個人情報流出の可能性 (2026.10.23): https://internet.watch.impress.co.jp/docs/news/2150814.html
- Tokyo Metropolitan Government, notice on the Sagawa Express breach (2026.12.24): https://www.metro.tokyo.lg.jp/information/press/2026/12/2026122419
- Business+IT, Zoffやシャープ、東京都に波及 (2026.12.26): https://www.sbbit.jp/article/cont1/189725
- Nextlabs, list of organizations that disclosed leaks in 2026 (2026.12): https://nextlabs.jp/insights/security-log/
- Kankeijinko, data leak news list (2026.12.27, citing Saitama and Hiroshima): https://kankeijinko.jp/mynaportal-data-leak/data-breach-news/
- Leak tracker, Fukuyama City tax gifts (2026.12.28): https://jouhourouei.clipmaster.jp/cases/a1f6b2f83fdbc10a
- Leak tracker, Tokyo PCR test quality program (2026.12.28): https://jouhourouei.clipmaster.jp/cases/9c858898aaf02de5

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
