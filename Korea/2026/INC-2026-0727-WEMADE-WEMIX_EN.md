# [Incident Record] Wemade (위메이드) (WEMIX Foundation WEMIX$)

> Summary: 5.22 million WEMIX$ illicitly minted (about 7.7 billion KRW), bridge halted. Access restriction on a second initialize call was missing after a 2022 upgrade.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0727-WEMADE-WEMIX |
| Target | Wemade (WEMIX Foundation WEMIX$) |
| Category | Domestic Game |
| Occurred | 7.26 |
| Disclosed | 7.27 |
| Type | - |
| Damage | 5.22 million WEMIX$ illicitly minted (about 7.7 billion KRW), bridge halted |
| Cause | Access restriction on a second initialize call was missing after a 2022 upgrade |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Access restriction on a second initialize call was missing after a 2022 upgrade
- 7.26 18:17: admin address of the DIOS and AMA contracts changed, unauthorized minting [Official]
- About 720,000 USDC.e and 30,000-plus WEMIX moved out [Official]
- Minting authority revoked; bridge, DEX and some on-chain game features halted [Official]
- Early reports of "admin key theft" were corrected by the foundation's 7.30 analysis to a missing access restriction [Official].

## 2. Attack Techniques

- In the third upgrade in November 2022, the initialize execution limit was loosened from once to twice. [Official] ([Digital Today (디지털투데이), WEMIX$ authority takeover caused by proxy contract initialize flaw (2026.7.30)](https://www.digitaltoday.co.kr/en/view/87476/wemix-dollar-authority-takeover-caused-by-proxy-contract-initialize-flaw))
- The attacker used a second initialize call to set the admin to an attack contract and gained minting authority. [Official] ([Digital Today, WEMIX$ authority takeover caused by proxy contract initialize flaw (2026.7.30)](https://www.digitaltoday.co.kr/en/view/87476/wemix-dollar-authority-takeover-caused-by-proxy-contract-initialize-flaw))
- Flash loans and swaps were repeated 9 times, alternately abusing AMA exchange and DIOS minting. [Official] ([Digital Today, WEMIX$ authority takeover caused by proxy contract initialize flaw (2026.7.30)](https://www.digitaltoday.co.kr/en/view/87476/wemix-dollar-authority-takeover-caused-by-proxy-contract-initialize-flaw))
- DIOS and AMA were unused contracts slated for retirement under the WEMIX$ wind-down plan. [Official] ([Digital Today, WEMIX$ authority takeover caused by proxy contract initialize flaw (2026.7.30)](https://www.digitaltoday.co.kr/en/view/87476/wemix-dollar-authority-takeover-caused-by-proxy-contract-initialize-flaw))
- Internal monitoring first caught the game token price anomaly and identified the attack address. [Official] ([Digital Today, WEMIX$ authority takeover caused by proxy contract initialize flaw (2026.7.30)](https://www.digitaltoday.co.kr/en/view/87476/wemix-dollar-authority-takeover-caused-by-proxy-contract-initialize-flaw))
- The Chainlink CCIP bridge and Play Bridge were halted with Chainlink's cooperation. [Official] ([Digital Today, WEMIX$ authority takeover caused by proxy contract initialize flaw (2026.7.30)](https://www.digitaltoday.co.kr/en/view/87476/wemix-dollar-authority-takeover-caused-by-proxy-contract-initialize-flaw))
- Deep analysis: [deep/INC-2026-0727-WEMADE-WEMIX_DEEP_EN.md](../../deep/2026/INC-2026-0727-WEMADE-WEMIX_DEEP_EN.md)

## 3. Prevention Checkpoints

- **Proxy initialization:** Verify that initialize cannot be called again after an upgrade.
- **Admin address:** Get real-time alerts on contract admin address changes.
- **Unused contracts:** Revoke admin and minting authority on contracts slated for retirement first.
- Recommendations by Development/Operations/Management: [Deep analysis Chapter 6](../../deep/2026/INC-2026-0727-WEMADE-WEMIX_DEEP_EN.md#6-detection-and-prevention-recommendations)

## References

- Blockmedia (블록미디어), WEMIX stablecoin hacked… 5.23 million minted without authorization, network fully halted (2026.7.28): https://www.blockmedia.co.kr/archives/1121174
- Toyo Economy (토요경제), Wemade discloses cause of second WEMIX hack… vulnerability from 2022 upgrade (2026.7.30): https://sateconomy.co.kr/news/view/1065599929696047
- CEO Score Daily (CEO스코어데일리), WEMIX hack cause revealed… smart contract vulnerability exploited (2026.7.31): https://www.ceoscoredaily.com/page/view/2026073111320482548
- Digital Today, WEMIX$ authority takeover caused by proxy contract initialize flaw (2026.7.30): https://www.digitaltoday.co.kr/en/view/87476/wemix-dollar-authority-takeover-caused-by-proxy-contract-initialize-flaw

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
