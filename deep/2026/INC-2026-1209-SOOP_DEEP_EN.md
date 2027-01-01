# [Deep Analysis] SOOP (숲) SOOPTORE (숲토어) partner management function SQL injection (integration token exposure)

> Incident record: [INC-2026-1209-SOOP](../../Korea/2026/INC-2026-1209-SOOP_EN.md) · Written as of 2026-12-15

| Field | Value |
|---|---|
| Impact Scale | Small (668 people, excluding duplicates. Excludes real names, contact details and passwords. But includes external service integration tokens) |
| Attack Cost | Low (SQL injection in an externally accessible partner management function) |
| Evidence Level | Medium: three reports relaying the company's notice largely agree. Details of the vulnerable point, the services the tokens were for, and how tokens were stored are undisclosed |
| Threat Actor | Unknown. No source has presented grounds for attribution |

Evidence tags: [Official] announcements by the affected organization or authorities, [Reported] facts observed in press reports and security vendor reports, [Claimed] claims by attackers or third parties (not verified), [Inferred] judgment of a source or of this document. Impact scale and evidence level are recorded separately.

## 1. Key Findings

**Confirmed**
- The point of entry was SOOPTORE's partner management function, not the regular member screens. The attack method was SQL injection [Official] (CEO Score Daily, Special Times, MTN).
- Access and refresh tokens for external service integration were queried from the DB [Official] (MTN).
- SOOP said the tokens had "already expired or were invalidated the same day," so access to accounts and integrated services was not possible [Official] (CEO Score Daily, Special Times).
- It also replaced the secret key used for partner app authentication [Official] (MTN).
- In-house monitoring caught the abnormal access the same day [Official] (CEO Score Daily, Special Times).

**Unconfirmed**
- Which external services the tokens were for, and how many there were, was not disclosed [Reported] (MTN, Special Times).
- Whether the tokens were in the DB in plaintext or encrypted was not disclosed.
- Whether the SQL injection also allowed writes (UPDATE/INSERT) was not disclosed.
- Whether the partner management function was behind authentication or open without authentication was also not disclosed.
- The number of affected people differs by source. CEO Score Daily and Special Times say 668; MTN wrote that "the total number of affected members was not disclosed" [Reported].

**This document's assessment**
- The real problem is less the SQL injection itself than the fact that "the partner management function's DB account could read even the integration token table" [Inferred].
- The secret key replacement appears to mean the key was within the same DB scope as the tokens, or that this possibility could not be ruled out [Inferred].
- Detection and reporting were fast: leak confirmed about 7 hours after the attack began, and reported to KISA about 9.5 hours after that [Official] (CEO Score Daily).

## 2. Timeline

- **12.6 around 08:00:** External attack begins [Official] (CEO Score Daily, MTN)
- **12.6 (same day):** Abnormal external access detected by in-house monitoring [Official] (CEO Score Daily, Special Times)
- **12.6 around 15:00:** Actual leak confirmed [Official] (CEO Score Daily)
- **12.6 (same day):** Vulnerability patched, attack IPs blocked, tokens invalidated, secret key replaced [Official] (MTN, Special Times)
- **12.7 around 00:24:** Reported to KISA [Official] (CEO Score Daily, Special Times)
- **12.7 onward:** Individual email notification to affected people [Official] (Special Times)
- **12.9:** Website notice, press reports [Official] (MTN, Special Times)

The disclosure date was corrected to 12.9, the date of the website notice (2026-12-15). 12.6 is the attack and detection date.

## 3. Attack Techniques

| Stage | Description | ATT&CK | Evidence |
|---|---|---|---|
| Initial access | DB access via SQL injection in SOOPTORE's partner management function | T1190 | [Official] CEO Score Daily, MTN |
| Collection | Queried member IDs and nicknames, point accrual and usage history, order numbers and payment amounts | T1213 | [Official] MTN, Special Times |
| Collection | Queried global→domestic SOOP account migration records | T1213 | [Official] MTN |
| Credentials | Queried access and refresh tokens for external service integration | T1528 | [Official] MTN |

- No source specified ATT&CK techniques. All mappings in the table are this document's.
- T1528 (Steal Application Access Token) is an approximate mapping for "querying integration tokens stored in the DB" [Inferred].
- The leak scope and affected people were identified by analyzing web access logs [Official] (CEO Score Daily). This means WAS and web logs were retained well enough for query-level tracing [Inferred].

## 4. Threat Actor

- No source has named or attributed the attacker.
- Only the fact that the attack IPs were blocked has been disclosed [Official] (Special Times).

## 5. Impact

- Affected people: 668 (excluding duplicates) [Official] (CEO Score Daily, Special Times). MTN reported the scale as undisclosed [Reported].
- Leaked items [Official] (MTN, Special Times, CEO Score Daily):
  - Member IDs (MTN includes nicknames)
  - Point accrual and usage history of some members
  - SOOPTORE order numbers and payment amounts
  - Global→domestic account migration records (mentioned only by MTN)
  - External service integration authentication tokens
- Items not leaked: real names, resident registration numbers, account and card numbers, shipping addresses, contact details, email addresses, account passwords [Official] (Special Times, MTN).
- SOOP said that "it is impossible to link a streamer's broadcast name to their real identity with the leaked data alone" [Official] (CEO Score Daily).
- No secondary damage has been reported [Reported] (CEO Score Daily, Special Times).

## 6. Detection and Prevention Recommendations

**Development**
- Switch all queries, including in partner and admin functions, to bound parameters (prepared statements). Find points that use dynamic SQL, such as sort and search conditions, first.
- Split DB accounts by function. Prevent the partner management function's account from reading the integration token and member tables.
- Consider storing refresh tokens with KMS envelope encryption, or a structure that stores only hashes.
- Align refresh token rotation and reuse detection with the integrated services.

**Operations**
- Put B2B partner portals behind IP allowlists, VPN and MFA. Avoid the same internet exposure as regular member screens.
- Add "queries to tables the function does not normally read" as a detection rule in DB audit logs.
- Prepare in advance a procedure (runbook) for bulk revocation per integrated service when tokens leak. This time, invalidation was done the same day.
- Penetration-test surrounding services such as commerce on the same cycle as the main service.

**Management**
- Include commerce and partner functions attached alongside the main service, like SOOPTORE, in the asset inventory and security review scope (report Chapter 7, item 5).
- Set procedures for notifying partners of integration token leaks and reissuing tokens by contract.

## 7. Game Security Perspective (Accounts, Virtual Currency, Client, Cheats)

**Accounts: integration tokens can be more dangerous than passwords**
- Access and refresh tokens are bearer authentication, so they bypass MFA [Inferred].
- The company said this case ended with expiry and invalidation [Official] (Special Times). However, if valid tokens existed from the start of the attack (08:00) until invalidation, whether they were used in that window has not been disclosed [Inferred].
- Game companies also keep platform account linking tokens (Steam, Google, Apple, streaming platforms) in their DBs. Token tables should be protected at a higher grade than password hash tables [Inferred].
- Post-incident check: Cross-check API calls made with those tokens before the invalidation time against logs on the integrated service side.

**Virtual currency: point ledger integrity**
- Point accrual and usage history was read [Official] (MTN, Special Times). Whether only reads, or writes as well, were possible was not disclosed.
- If the same DB account had write permission, the possibility of point balance tampering cannot be ruled out [Inferred]. The point ledger for the incident period should be reconciled against transaction log totals.
- If the same SQL injection occurred in a game webshop, coupon or partner promotion management function, it would lead to mass issuance of currency or coupons [Inferred].

**Account migration records and identity linking**
- Global→domestic account migration records were exposed [Official] (MTN). This is mapping information between two account systems.
- An attacker who knows only one side's account could use this mapping to identify the other side's account [Inferred]. Monitor impersonation and account takeover attempts targeting streamers for a while.
- The company said linking to real names is impossible [Official] (CEO Score Daily). However, combining IDs, nicknames, payment amounts and migration records with other leaked DBs raises identifiability [Inferred].

**Client/cheats**
- There is no direct relation to the client or cheats. It is an input validation failure on the web server side [Inferred].
- Still, the fact that "a management function, not the regular member screens" was breached is the same problem as exposure of a game's GM tools and operations tools. Check whether operations tool domains are open externally.

## 8. Sources

- CEO Score Daily (CEO스코어데일리), SOOPTORE partner management function security vulnerability exploited (2026.12.9): https://www.ceoscoredaily.com/page/view/2026120916334846688
- Money Today Network (MTN, 머니투데이방송), [Exclusive] SOOP hacked… member personal data and authentication tokens leaked (2026.12.9): https://news.mtn.co.kr/article/2026120912222223121
- Special Times (스페셜타임스), SOOPTORE SQL injection (2026.12.9): https://www.specialtimes.co.kr/news/articleView.html?idxno=496215
- Report: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, Chapter 7
