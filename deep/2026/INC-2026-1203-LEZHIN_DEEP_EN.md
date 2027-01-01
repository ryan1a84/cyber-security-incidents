# [Deep Analysis] Lezhin Comics Legacy Storage Leak (during cloud migration)

> Incident record: [INC-2026-1203-LEZHIN](../../Korea/2026/INC-2026-1203-LEZHIN_EN.md) · Written as of 2026-12-15

| Field | Value |
|---|---|
| Impact Scale | Large (about 3.24 million records of ID, date of birth and email; about 49,000 customer inquiry records) |
| Attack Cost | Low (inferred) (legacy storage outside operations. However, evidence is weak because the leak path is undisclosed) |
| Evidence Level | Low: only 1 article relaying the company's explanation. Leak path, occurrence date and discovery date undisclosed |
| Threat Actor | Unknown. Not even disclosed whether it was an external intrusion |

Evidence tags: [Official] announcements by affected organizations or authorities, [Reported] observed facts in press reports and security vendor reports, [Claimed] claims by attackers or third parties (unverified), [Inferred] judgment of the source or of this document. Impact scale and evidence level are noted separately.

## 1. Key Findings

**Confirmed**
- Lezhin Entertainment (레진엔터테인먼트) confirmed an external leak of data on customers who signed up before June 2024 [Official] (Money Today (머니투데이)).
- The voluntary report to the PIPC was made on December 3. The article's original wording is "said on this day that it voluntarily reported to the Personal Information Protection Commission on the 3rd" [Official] (Money Today 2026.12.3).
- The company said the leak occurred while moving existing server data to the cloud [Official] (Money Today).
- It said the leaked data was from past storage and "unrelated to currently operating systems" [Official] (Money Today).
- Discovery came through "a recent data review process" [Official] (Money Today).
- It said no password leak was confirmed and no damage cases had been reported [Official] (Money Today).

**Unconfirmed**
- No source was found for the date 11.30 in the incident record and report. The articles opened do not contain the expression "the 30th."
- The actual leak date and discovery date were not disclosed.
- Whether it was an external intrusion or a storage public-access/configuration error was not disclosed.
- The type of legacy storage (DB dump, object storage, backup files) was not disclosed.
- It is unknown whether the migration was done in-house or outsourced.
- It is unknown whether the 49,000 customer inquiry records contained payment or refund data.

**This document's judgment**
- The incident date should be taken as 12.3 (report and disclosure). 11.30 stays an unconfirmed date until a source is found [Inferred].
- The June 2024 boundary appears to be the data cutoff point of the legacy storage [Inferred].
- The core issue is that real data remained in storage "unrelated" to operating systems. We regard it as data outside asset inventory and destruction management [Inferred].

## 2. Timeline

- **Before June 2024:** period in which affected customers signed up [Official] (Money Today)
- **Time unknown:** leak during migration of legacy server data to the cloud [Official] (Money Today)
- **Time unknown ("recent"):** leak confirmed during data review [Official] (Money Today)
- **12.3:** voluntary report to the PIPC, disclosed the same day. Individual notices to affected people by email, etc. [Official] (Money Today 2026.12.3, published 10:10)

- Disclosure date corrected to 12.3 and occurrence date to unknown (2026-12-15). The 11.30 in the earlier record had no source.
- The time from occurrence to discovery is unknown.

## 3. Attack Techniques

| Stage | Details | ATT&CK | Evidence |
|---|---|---|---|
| Exposure condition | Data on users who signed up before June 2024 remained in legacy storage unrelated to operations | N/A | [Official] Money Today |
| Initial access | Leak during cloud migration. Path undisclosed | Unknown | [Official] Money Today |
| Collection/exfiltration | About 3.24 million records of ID, date of birth and email; about 49,000 customer inquiry records | T1530 candidate | Items [Official]. Technique [Inferred] |
| Detection | Found during internal data review | N/A | [Official] Money Today |

- 3.24 million is the count of "data containing both date of birth and email address" [Official] (Money Today). It is a count of records, not people.
- Three paths are common during migration: public settings on temporary storage, exposure of migration access keys, and abandoned source servers [Inferred].
- No source distinguishes which of these it was. Research also found no reports on whether there was an external intrusion [Inferred] (research notes).
- No ATT&CK technique is named by the sources. T1530 (Data from Cloud Storage) is this document's candidate mapping, and there is no confirmation that the data left from the cloud side.

## 4. Threat Actor

- No attribution announcement, attacker claim or report of a sale post was found.
- Whether there was an external actor at all has not been disclosed.

## 5. Impact

- About 3.24 million records of ID, date of birth and email [Official] (Money Today)
- About 49,000 customer inquiry records [Official] (Money Today)
- No password leak confirmed [Official] (Money Today)
- The company began a full review of data transfer and retention history [Official] (Money Today).
- It said it would support damage consultation and remedy procedures through a dedicated channel on its website [Official] (Money Today).
- The company urged customers not to click links in impersonating emails or texts or enter personal data [Official] (Money Today).
- IDs and emails leaked together. They could be combined with passwords leaked from other services for credential stuffing [Inferred].

## 6. Detection and Prevention Recommendations

**Development**
- Pseudonymize personal data in migration data before moving it, or move only the needed columns.
- Make public access blocking and encryption the defaults for temporary migration storage from creation (IaC templates).
- Issue migration access keys as temporary credentials valid only for the work period.

**Operations**
- For each migration project, list source, temporary and target storage, and confirm destruction of source and temporary copies at the end.
- Continuously check cloud storage public settings and external access (CSPM).
- Turn on and retain access logs for legacy storage too. Without logs, the timing and scope of a leak cannot be determined.
- Store customer inquiry records with sensitive values such as payment and contact details masked.

**Management**
- Make destruction of subscriber data past its retention period a prerequisite before migration. The less data moved, the smaller the incident surface.
- Disclose investigation results (path, occurrence date, discovery date) at a set time. The company also said it would "transparently communicate the results."

## 7. Content Platform Perspective (Accounts, Payments)

- Payment data is not among the leaked items the company listed [Official] (Money Today).
- However, it did not separately state whether payment data was included [Inferred].
- If paid coins and passes are tied to accounts, the ID and email list is a starting point for account takeover attempts [Inferred].
- Affected accounts should get new-device login alerts, password reset recommendations and re-authentication on payment method changes [Inferred].
- Since usage history may be sensitive if exposed for this service, the scope of the customer inquiry content should be disclosed [Inferred].

## 8. Sources

- Money Today (published on Supple), Lezhin Entertainment confirms personal data leak… voluntarily reports to PIPC (2026.12.3): https://supple.kr/news/cmx6uy52s98amqv7i65lbk6d8
