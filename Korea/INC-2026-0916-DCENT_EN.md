# [Incident Record] IoTrust (아이오트러스트) (D'CENT (디센트))

> Summary: An estimated tens of billions of KRW stolen, including about 11.75 million XRP. A random-number generation problem for private keys in old app versions is the likely cause; cause not confirmed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0916-DCENT |
| Target | IoTrust (D'CENT) |
| Category | Domestic |
| Occurred | 9.15–9.20 |
| Disclosed | 9.16 |
| Type | Wallet key generation flaw (inferred) |
| Damage | An estimated tens of billions of KRW stolen, including about 11.75 million XRP |
| Cause | A random-number generation problem for private keys in old app versions is the likely cause; cause not confirmed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- A random-number generation problem for private keys in old app versions is the likely cause; cause not confirmed
- 9.16 abnormal asset transfers from app wallets detected and announced; users advised to move to other wallets [Official]
- 9.18 about 110 reports; the company pointed to a random-number problem in old app versions before 2025.11.5 [Reported]
- 9.22 analysis shared with KISA, request to freeze wallets believed to belong to the hacker [Reported]

## 2. Attack Techniques

- The app wallet mainly generates random numbers from time values, while the hardware wallet uses the secure chip's random number generator. [Reported] ([ZDNet Korea (지디넷코리아), D'CENT wallet asset leaks rise to 110 cases (2026.9.18)](https://zdnet.co.kr/view?no=20260918115412))
- Experts estimate that the random numbers used for mnemonic generation and signing had low complexity, making it possible to compute key candidates. [Inferred] ([ZDNet Korea, D'CENT wallet asset leaks rise to 110 cases (2026.9.18)](https://zdnet.co.kr/view?no=20260918115412))
- Smishing impersonating a firmware update circulated on September 12, but the company did not consider it the primary cause. [Official] ([ZDNet Korea, D'CENT wallet asset leaks rise to 110 cases (2026.9.18)](https://zdnet.co.kr/view?no=20260918115412))
- The stolen assets were spread across 11 wallets believed to belong to the hacker. [Reported] ([ZDNet Korea, D'CENT wallet asset leaks rise to 110 cases (2026.9.18)](https://zdnet.co.kr/view?no=20260918115412))
- In November, the company said it suspected exploitation of a vulnerability in the random-number generation module of older OS versions. [Official] ([My Daily Byte (마이데일리바이트) (citing Yonhap News (연합뉴스)), D'CENT ends app wallet service after hacking damage (2026.11.22)](https://www.mydailybyte.com/littlebit/news/cad1372a-7e9c-49ae-af25-d9fa658979cb))
- In November, it decided to end the app-only wallet service. [Official] ([My Daily Byte (citing Yonhap News), D'CENT ends app wallet service after hacking damage (2026.11.22)](https://www.mydailybyte.com/littlebit/news/cad1372a-7e9c-49ae-af25-d9fa658979cb))

## 3. Prevention Checkpoints

- **Key generation randomness:** Use a cryptographically secure random number generator (CSPRNG), not time values, for mnemonic generation. (based on inferred path)
- **Old app versions:** Force wallets created with vulnerable versions to move to new wallets. (based on inferred path)

## References

- ZDNet Korea, D'CENT wallet asset leaks rise to 110 cases… private key random-number generation problem (2026.9.18): https://zdnet.co.kr/view?no=20260918115412
- SBS Biz, Crypto 'hacking emergency'… estimate of 10 million XRP stolen in D'CENT incident (2026.9.24): https://biz.sbs.co.kr/amp/article/20000336631
- My Daily Byte (citing Yonhap News), D'CENT ends app wallet service after hacking damage (2026.11.22): https://www.mydailybyte.com/littlebit/news/cad1372a-7e9c-49ae-af25-d9fa658979cb

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
