# [Deep Analysis] Wemade (위메이드) WEMIX Foundation (위믹스재단) WEMIX$ unauthorized minting (initialize re-call)

> Incident record: [INC-2026-0727-WEMADE-WEMIX](../../Korea/2026/INC-2026-0727-WEMADE-WEMIX_EN.md) · Written as of 2026-12-15

| Field | Value |
|---|---|
| Impact Scale | Large (about 5.22 million WEMIX$ minted without authorization, face value about 7.7 billion KRW. Bridge, DEX and some games' on-chain functions suspended) |
| Attack Cost | Low (admin replaced with a single re-call of the public function initialize. No internal intrusion or key theft needed) |
| Evidence level | Medium: three media outlets relayed the WEMIX team's own root cause analysis with the same content. No independent report from an external audit firm or on-chain analytics firm was found |
| Threat Actor | Unknown. No source has presented attribution evidence |

Evidence tags: [Official] announcements by the affected organization or authorities, [Reported] facts observed in media reports and security vendor reports, [Claimed] claims by attackers or third parties (unverified), [Inferred] judgment of a source or of this document. Impact scale and evidence level are recorded separately.

## 1. Key Findings

**Confirmed**
- This was not an admin key compromise. The WEMIX team said "there was no intrusion into internal systems and no leak of the admin private key" [Official] (Digital Today (디지털투데이), CEO Score Daily (CEO스코어데일리)).
- The cause is the initialize function of the proxy contract. In the third upgrade in November 2022, its execution limit was raised from once to twice [Official] (Digital Today, Saturday Economy (토요경제)).
- The added second call had no access restriction. Saturday Economy reported that "no separate access restriction was set on the second initialization function call" [Official].
- The attack targeted two contracts: DIOS (WEMIX$ price stabilization) and AMA (1:1 collateral exchange) [Official] (Digital Today).
- The two contracts were unused contracts scheduled for retirement under the WEMIX$ wind-down plan [Official] (Digital Today).
- The first detection came from internal monitoring that caught abnormal game token prices [Official] (Digital Today).

**Unconfirmed**
- Whether the 9 flash loans were within one transaction or across multiple transactions has not been disclosed.
- The foundation is reviewing through what procedure the outsourced developer deployed the third upgrade code [Official] (Digital Today, Saturday Economy).
- No source says whether an external code audit was performed at the time of the upgrade.
- The frozen amount, final loss and compensation plan have not been disclosed [Official] (Digital Today, Block Media (블록미디어)).
- Damage on the game token side was only mentioned as "some traces" [Official] (Digital Today, Saturday Economy).

**This document's assessment**
- The "once → twice" description fits an upgrade reinitialization pattern (OpenZeppelin `reinitializer(2)`-style) with the permission restriction (modifier) left out [Inferred]. The actual code could not be verified from public sources.
- 7.7 billion KRW is the face value of the minted amount [Reported] (Saturday Economy, "based on face value"). The collateral actually drained was about 720,000 USDC.e and over 30,000 WEMIX [Official] (Digital Today). The two figures should be distinguished when stating the scale of damage [Inferred].
- The core failures were "leaving live minting rights on contracts scheduled for retirement" and "not reconciling minted supply against collateral in real time" [Inferred].

## 2. Timeline

- **2022.10:** DIOS and AMA deployed. Admin registered normally with one initialize execution [Official] (Digital Today)
- **2022.11:** Third upgrade. initialize execution limit raised from 1 → 2; access restriction on the second call omitted [Official] (Digital Today, Saturday Economy)
- **2025.9:** WEMIX$ phased wind-down (phase-out) announced [Reported] (Block Media, "September last year")
- **2026.7.26 18:17:** DIOS and AMA admin addresses changed to a third party [Official] (Digital Today, Block Media)
- **7.26~7.27:** Minting rights revoked, liquidity withdrawn, bridge, DEX and game on-chain functions suspended [Official] (Digital Today, Block Media)
- **7.27:** Incident disclosed via WEMIX notice [Reported] (Block Media)
- **7.28 13:00:** Formal report to investigative authorities [Official] (Digital Today)
- **7.30:** Root cause analysis published. The initial "owner permission takeover" explanation was refined to a missing access restriction on initialize [Official] (Digital Today, Saturday Economy)
- **7.30:** Announcement that Legend of YMIR (레전드 오브 이미르) blockchain content would resume that day [Official] (Digital Today)

The time from the start of the attack to revocation of permissions has not been disclosed.

## 3. Attack Techniques

| Stage | Details | ATT&CK | Evidence |
|---|---|---|---|
| Reconnaissance | Confirmed the upgraded proxy could be reinitialized | T1595 | [Inferred] judged from the form of the attack |
| Initial access | Deployed an attack contract and called the second initialize in the same transaction | T1190 | [Official] Digital Today |
| Privilege takeover | Replaced DIOS and AMA admin with the attack contract, granting minting and exchange rights | T1098 | [Official] Digital Today, Saturday Economy |
| Privilege takeover | Changed the address receiving minting proceeds and fees to the attacker's address | T1098 | [Official] Digital Today, Saturday Economy |
| Impact | Repeated flash loans and swaps 9 times, alternately abusing AMA exchange and DIOS price-adjustment minting | T1657 | [Official] Digital Today |
| Cash-out | Exchanged WEMIX$ for USDC.e and WEMIX → bridged to Ethereum and BNB Chain → swapped to ETH and USDT → spread across multiple wallets | T1657 | [Reported] Block Media |
| Cash-out | Deposited some assets to centralized exchanges | Unknown | [Reported] Block Media |

- No source specified ATT&CK techniques. All mappings in the table are this document's.
- ATT&CK Enterprise does not directly cover on-chain attacks. T1190 is an approximate mapping for "an admin function anyone can call" and T1098 for "admin address replacement" [Inferred].
- According to the whitepaper, WEMIX$ is 100% collateralized by USDC held by the foundation and is minted only through DIOS [Reported] (Block Media). The attack took over this minting path itself.
- The WEMIX team said it was not a flaw in the Chainlink protocol itself [Reported] (Block Media).

## 4. Threat Actor

- No source has named or attributed the attacker [Reported] (Block Media).
- The WEMIX team handed on-chain analysis materials to investigative authorities and asked exchanges and stablecoin issuers to freeze funds [Official] (Digital Today).
- Some addresses have already been frozen [Official] (Digital Today). The frozen amount has not been disclosed [Reported] (Block Media).

## 5. Impact

- Amount minted without authorization: 5,225,524.9997 WEMIX$ [Official] (Digital Today). Block Media wrote "about 5,225,525" in the body and "5.23 million" in the headline [Reported].
- Transferred out: 723,244 USDC.e and 34,752 WEMIX [Official] (Digital Today, Saturday Economy).
- Block Media (7.28) wrote about 724,198 USDC.e and about 30,736 WEMIX [Reported]. As these were early counts before the root cause analysis, the Digital Today figures take priority [Inferred].
- The damage amount of about 7.7 billion KRW is based on face value [Reported] (Saturday Economy, CEO Score Daily). The WEMIX team's position is that "the minted amount is not the same as the financial loss" [Reported] (Block Media).
- Suspended services [Official] (Digital Today, Block Media):
  - Chainlink CCIP bridge, Play Bridge (in cooperation with Chainlink)
  - WEMIX$ exchange module, PNIX DEX
  - WEMIX-USDC.e, WEMIX-WEMIX$, CROW/TIPO/PLAY-WEMIX$ liquidity pools
  - Some games' blockchain content, NFT market trading and bidding
- Some overseas exchanges halted WEMIX deposits and withdrawals as a precaution [Official] (Digital Today).
- This is the second major incident in the WEMIX ecosystem. In March last year, about 9 billion KRW was drained in an attack on the Play bridge [Reported] (CEO Score Daily). Saturday Economy also used "second hack" in its headline [Reported].
- The incident occurred while a sale of management control was under way (Chairman Park Kwan-ho's (박관호) 39.33% stake, scheduled to close in October) [Reported] (CEO Score Daily).

## 6. Detection and Prevention Recommendations

**Development**
- Call `_disableInitializers()` in the constructor of the implementation contract.
- Bundle upgrade and reinitialization into one transaction with `upgradeToAndCall`. Make the time a reinitialization function is separately open zero.
- Always pair `reinitializer(n)` with an admin restriction. A "version limit" is not a permission control.
- Add an invariant test that "an initialize call from a non-admin address reverts." Re-run it on every upgrade.
- Make an external audit mandatory when an upgrade diff includes changes related to initializers or roles.

**Operations**
- Before winding down contracts scheduled for retirement, first revoke minting and exchange rights and pause them. The "unused contract" was a "contract with minting rights."
- Set real-time alerts on admin change events (OwnershipTransferred, RoleGranted, AdminChanged, Upgraded). In this case the first signal was an admin replacement event.
- Reconcile total WEMIX$ supply against the USDC collateral balance every block. Automatically halt minting if a discrepancy arises.
- Set per-block/per-hour minting caps and bridge transfer limits (rate limits).
- Set up a contact network in advance for freeze requests to exchanges and stablecoin issuers.

**Management**
- Even for contracts developed by outsourced developers, the foundation directly holds deployment rights and upgrade approval. Use multisig and timelock by default.
- Manage a permission list for every contract in operation (who can mint, upgrade, pause) as an asset register.
- In damage notices, state "face value minted" and "collateral actually drained" separately. This is needed to restore market trust.

## 7. Game Security Perspective (Accounts, Virtual Currency, Client, Cheats)

**Smart contract admin rights = game server GM tool rights**
- This structure is the same as a GM tool API left open without authentication. initialize was the "admin registration API," and anyone could use the second call [Inferred].
- Just as game companies tie currency-granting rights in GM tools to dual approval, contracts should separate the minting role (MINTER) from the admin role (ADMIN) and put the admin role under multisig + timelock.
- With a timelock, the admin replacement would not have taken effect immediately, giving time to respond before the 9 repeated mints [Inferred].

**Currency ledger integrity**
- WEMIX$ is a collateralized currency, so there is a simple invariant: "total supply ≤ collateral balance" [Reported] (Block Media whitepaper description). The moment this invariant broke is the moment of the incident.
- If game currency ledger reconciliation (sum of issuance logs = sum of holdings + sum of consumption) runs only in batches, detection is late as in this case. On-chain, per-block reconciliation is possible.
- Detection started from abnormal game token prices [Official] (Digital Today). This is the same approach as using abnormal auction house or exchange prices as a signal of currency duplication (dupes).
- Ledger reconciliation should have fired before price monitoring. Price is a signal that comes after liquidity has already been drained [Inferred].

**Cash-out flow: same structure as cashing out at exchanges after account takeover**
- Flow: unauthorized minting → collateral exchange via DEX and AMA → bridge to other chains → stablecoins → spread across wallets → deposit to centralized exchanges [Reported] (Block Media).
- The stages match the game pattern "stolen account → currency transfer → auction house sale → RMT dealer → cash" [Inferred].
- The points to break the chain are also the same. Bridge limits and deposit holds correspond to auction house listing limits and new-trade cooldowns [Inferred].
- Because game token pools such as CROW, TIPO and PLAY were paired with WEMIX$, infinitely minted WEMIX$ could have drained game token liquidity as well [Inferred] (judged from Block Media's pool list).

**Client and cheats**
- This case has nothing to do with game client tampering or cheats. It happened solely due to a permission design flaw on the server (contract) side [Inferred].
- So this is a type that client protection (obfuscation, integrity checks) cannot stop. Contracts need the same level of review as server-authoritative game design.

**Checks on game integration servers**
- If game servers receive chain events and convert them into in-game currency, a rule is needed to hold token deposits minted by an "unexpected minter" [Inferred].
- The WEMIX team blocked game blockchain content and resumed in stages starting with game-centered services [Official] (Digital Today). Having designed per-game on-chain function kill switches in advance reduced the spread of damage [Inferred].

## 8. Sources

- Digital Today, WEMIX$ authority takeover caused by proxy contract initialize flaw (2026.7.30): https://www.digitaltoday.co.kr/en/view/87476/wemix-dollar-authority-takeover-caused-by-proxy-contract-initialize-flaw
- Block Media, WEMIX stablecoin hacked… network fully halted after 5.23 million minted without authorization (2026.7.28): https://www.blockmedia.co.kr/archives/1121174
- Saturday Economy, Wemade discloses cause of second WEMIX hack… vulnerability from 2022 upgrade process (2026.7.30): https://sateconomy.co.kr/news/view/1065599929696047
- CEO Score Daily, Cause of WEMIX hack revealed… smart contract vulnerability exploited (2026.7.31): https://www.ceoscoredaily.com/page/view/2026073111320482548
- Report: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 1, 2, 3.8, 7
