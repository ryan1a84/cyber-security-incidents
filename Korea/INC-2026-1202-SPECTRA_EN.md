# [Incident Record] Spectra (스펙트라) (enterprise customer support solution, subscription service)

> Summary: Possible leak of support users' emails and other contact details; scale not determined. Unauthorized access to internal and subscription service servers; path under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1202-SPECTRA |
| Target | Spectra (enterprise customer support solution, subscription service) |
| Category | Domestic |
| Occurred | 11.30 |
| Disclosed | 12.2 |
| Type | Server breach (supply chain) |
| Damage | Possible leak of support users' emails and other contact details; scale not determined |
| Cause | Unauthorized access to internal and subscription service servers; path under investigation |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 11.30: An outsider is believed to have accessed internal servers and some operating servers of the subscription service for clients between November 30 and December 2. [Reported]
- 12.2: It became aware of the unauthorized access at 00:22, reported to KISA, blocked the access path, changed server, DB and account access credentials, and notified clients individually. [Official]
- 12.4: Nate Communications (네이트커뮤니케이션즈) disclosed signs that customer email addresses were viewed and extracted without authorization from Spectra's customer center email support system (exfiltration and scale under investigation). [Reported]
- 12.5: Spectra has over 400 cumulative clients (announced in 2025) but did not disclose the number of affected clients or people. [Reported]

### Downstream/chain impact and follow-up notices

- 12.4: Client Nate Communications said it confirmed signs that customer email addresses were viewed and extracted without authorization from Spectra's email support system. Whether data was exfiltrated and the scale are under investigation. [Reported]
- 12.11: Kyowon Wells warned that encrypted names of its KakaoTalk chat customers may have leaked. Spectra had told it on 12.9. The scale is undisclosed. [Reported]

## 2. Attack Techniques

- The breach scope is internal servers and some operating servers of the subscription service; the intrusion path and attack technique have not been disclosed. [Reported] ([Dailysecu (데일리시큐), [Exclusive] Enterprise support solution firm Spectra hacked… possible customer personal data leak (2026.12.3)](https://www.dailysecu.com/news/articleView.html?idxno=209942))
- Signs of unauthorized viewing and extraction of customer email addresses from client Nate's email support system were confirmed, suggesting client data was accessed through the SaaS support system. [Reported] ([Dailysecu, [Issue analysis] After Douzone Bizon and MetaM, Spectra with over 400 cumulative clients hacked... signs of Nate leak (2026.12.5)](https://www.dailysecu.com/news/articleView.html?idxno=209972))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: 2 Dailysecu articles; company notice (not directly verified)

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review the management access paths (remote access, admin accounts) of the support SaaS operating servers and per-client data query logs.
- **Support solution clients:** Shorten retention of emails, chats and attachments accumulated in outsourced support systems, and include in contracts the right to receive bulk query/extraction logs if the outsourced processor is breached.

## References

- Dailysecu, [Exclusive] Enterprise support solution firm Spectra hacked… possible customer personal data leak (2026.12.3): https://www.dailysecu.com/news/articleView.html?idxno=209942
- Dailysecu, [Issue analysis] After Douzone Bizon and MetaM, Spectra with over 400 cumulative clients hacked... signs of Nate leak (2026.12.5): https://www.dailysecu.com/news/articleView.html?idxno=209972
- Daily Secu, Spectra breach reaches Kyowon Wells (2026.12.27): https://www.dailysecu.com/news/articleView.html?idxno=210529

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
