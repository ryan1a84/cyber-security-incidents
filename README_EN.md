한국어: [README.md](README.md)

# Security Incident Records (per incident, 2026 onward)

**[Open the search page](https://ryan1a84.github.io/cyber-security-incidents/index_EN.html)**: find incidents by company name and filter by attack path, attack cost and year and month disclosed. The top menu also searches the IOCs, CVEs and detection points.

These records split the incidents covered in the Chapter 2 table, Chapter 5 and the Appendix of the yearly reports (such as "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)") into one file per incident. The records are updated daily and the report every Sunday, so their counts can differ in between.

- Counts: <!--n:total-->1241 incidents<!--/n--> in all. `index.json` holds every year, distinguished by `year` (disclosure year) and `kind` (국내 / 국내 게임 / 해외 게임사 / 해외: Domestic / Domestic Game / Overseas Game Company / Overseas).
  - 2027: <!--n:kinds_2027-->0 domestic, 0 domestic game companies, 0 overseas game companies and 0 overseas incidents<!--/n-->. [List](LIST_2027_EN.md), [statistics](STATS_2027_EN.md)
  - 2026: <!--n:kinds_2026-->461 domestic, 20 domestic game companies, 31 overseas game companies and 729 overseas incidents<!--/n-->. [List](LIST_2026_EN.md), [statistics](STATS_2026_EN.md)
- Overseas incidents are collected mainly for large cases, while game company, government and AI company cases are included at any size; the overseas list is not exhaustive.
- For security staff, [detection/](detection/README_EN.md) links the incident records to an IOC CSV, the CVEs used with fixed versions, and detection points by intrusion path.
- Incidents left out of the table (attacker claims, not hacking, original source unconfirmed) and the reasons are in [analysis/](analysis/).
- Counts and shares are in [STATS_2027_EN.md](STATS_2027_EN.md) and [STATS_2026_EN.md](STATS_2026_EN.md), regenerated daily from `index.json` by `scripts/make_stats.py`. The same script fills in the counts and record date in this README and LIST.
- License: records and data are CC BY 4.0, scripts are MIT. Please [credit the source](#license-and-attribution) whenever you use them.
- Record date: <!--n:date-->2027-01-01<!--/n--> (by disclosure date, newest first)

## Contents

- [How Non-Experts Can Use This](#how-non-experts-can-use-this)
  - [Checking whether a service you use was breached](#checking-whether-a-service-you-use-was-breached)
  - [Running a system without security staff](#running-a-system-without-security-staff)
- [Folder Layout](#folder-layout)
- [File Conventions](#file-conventions)
- [Structure of a Record](#structure-of-a-record)
- [Deep Analysis (deep/)](#deep-analysis-deep)
- [Classification Criteria](#classification-criteria)
- [List](#list)
- [How to Add a New Incident](#how-to-add-a-new-incident)
- [License and Attribution](#license-and-attribution)
  - [How to Credit](#how-to-credit)
  - [Not Covered by the License](#not-covered-by-the-license)

## How Non-Experts Can Use This

You don't need to be a security expert to use these records. There are two common cases.

### Checking whether a service you use was breached

1. Search the [search page](https://ryan1a84.github.io/cyber-security-incidents/index_EN.html) for the service or company name. It covers all years. You can also use Ctrl+F in the list files ([2027](LIST_2027_EN.md), [2026](LIST_2026_EN.md)). The Target column shows both the company and the service, and the vendor's name when a vendor was the cause.
2. Open the record and check the **Damage** row of the metadata table to see what data was exposed.
3. Check the evidence tag. `[Official]` is the company's statement, `[Reported]` is media reporting, and `[Claimed]` is an unverified attacker claim.

These records **cannot tell you whether your own data was included.** Check the company's individual notice or announcement.

| Exposed data | What to do |
|---|---|
| Password | Change it everywhere you reused it, and turn on two-factor authentication. |
| Phone number, email | Don't tap links in "compensation" or "refund" messages about the incident. Check in the official app or site instead. |
| Resident registration number, ID card | (Korea) Apply for identity-theft prevention and mobile sign-up blocking at [M-Safer](https://www.msafer.or.kr), and register with the Financial Supervisory Service's exposed-data accident prevention system on [FINE](https://fine.fss.or.kr). |
| Card or account number | Tell your card company or bank and ask for a reissue or payment alerts. |
| Name, address | Watch for fake delivery or postal contacts. |

In Korea, you can get advice or file a report with KISA's Personal Information Infringement Report Center (call 118, [privacy.kisa.or.kr](https://privacy.kisa.or.kr)). For damage involving banks, cards or insurance, contact the Financial Supervisory Service (1332).

### Running a system without security staff

For example an online shop, a school or clinic website, or a members' database run without security staff.

1. **Start with your vendors:** use the [search page](https://ryan1a84.github.io/cyber-security-incidents/index_EN.html) or the lists to look up your hosting, shop, LMS or groupware solution, and payment provider. Many incidents spread from one breached vendor to many of its customers (Initial Access Path `Via vendor/cloud`).
2. **Close the `Low` attack-cost gaps first:** `Low` means the breach needed little skill. Check these four first.
   - No admin page or API opens without logging in
   - Admin login has attempt limits and two-factor authentication
   - No keys or passwords are exposed in source code, config files or repositories
   - Solutions, plugins and servers are fully patched
3. **Reuse the checkpoints:** pick records similar to your system and use their "Prevention Checkpoints" as a checklist.
4. **Get help:** in Korea, small and medium businesses can apply for KISA's security vulnerability check on [KISA Boho](https://boho.or.kr/kr/subPage.do?menuNo=205009). If you suspect a hack, call 118.

## Folder Layout

| Location | Contents |
|---|---|
| [Korea/](Korea/) | Domestic and domestic game company records (Korean, English), in folders by disclosure year |
| [global/](global/README_EN.md) | Overseas and overseas game company records (Korean, English), in folders by disclosure year |
| [deep/](deep/) | Deep analysis of major incidents |
| [analysis/](analysis/) | Incidents left out of the table, with reasons |
| [detection/](detection/README_EN.md) | Check and detection data: IOCs, CVEs, detection points (Korean and English) |
| [scripts/](scripts/) | Statistics script |
| [LIST_2027_EN.md](LIST_2027_EN.md), [LIST_2026_EN.md](LIST_2026_EN.md) | Full list of domestic and overseas incidents |
| `index.json` | Full list for all years (machine-readable); `year` is the disclosure year and `file` holds each record's path |
| [STATS_2027_EN.md](STATS_2027_EN.md), [STATS_2026_EN.md](STATS_2026_EN.md) | Counts and shares |

## File Conventions

- Filename: `INC-YYYY-MMDD-TARGET_KR.md` / `_EN.md` (Korean / English) (YYYY-MMDD is the disclosure date). Domestic and domestic game company records go in the year folder inside `Korea/` (`Korea/2027/`); overseas and overseas game company records go in the one inside `global/`. Deep analyses are split the same way (`deep/2026/`).
- In January 2027 the 2026 records were moved into year folders. If an old link does not open, add `2026/` after `Korea/`, `global/` or `deep/`. File names are unchanged.
- Years are split by **disclosure date**. An incident that occurred in 2026 but was disclosed in 2027 is a 2027 record. An incident disclosed in 2026 but found later goes into the 2026 records.
- Disclosure dates are written `MM.DD`, with the year in `year`. An occurrence date carries a year, as in `2026.12.28`, only when it differs from the disclosure year.
- Follows the `CTI-YYYY-MMDD-TARGET_LANG.md` convention of the reference repository.
- `index.json`: the list for all years in machine-readable form.

## Structure of a Record

1. Summary: damage + cause
2. Metadata table: occurred/disclosed dates, type, damage, cause, impact scale, attack cost, initial access path, failed control, ATT&CK initial access, evidence tags
3. Incident Overview: account from report section 3.8 (some from 3.1–3.7)
4. Detailed Analysis: only for incidents covered separately in report sections 3.1–3.7
5. Attack Techniques: intrusion, spread and exfiltration methods given in public sources. Each sentence has an evidence tag and source link. If not revealed, "undisclosed" and where we looked
6. Prevention Checkpoints: 2–3 lines on blocking the point breached in this incident, catching it earlier, and reducing damage. For cause-undisclosed incidents, 1–2 lines based on the failed control. Lines relying on an inferred path are marked (based on inferred path). Deep-analysis incidents link to recommendations by Development/Operations/Management
7. References: sources from report Chapter 10 and material found while researching attack techniques

## Deep Analysis (deep/)

Major incidents are analyzed separately in `deep/{disclosure year}/{Incident ID}_DEEP_KR.md` / `_DEEP_EN.md`. The link is at the end of "Attack Techniques" in the corresponding record.

- Structure: Key Findings (Confirmed/Unconfirmed separated), Timeline, Attack Techniques and ATT&CK mapping, Threat Actor, Impact, Detection and Prevention Recommendations (Development/Operations/Management), plus Accounts, Virtual Currency, Client and Cheats perspective for game companies, Sources
- Selection criteria: incidents with low attack cost × large damage, and domestic game company incidents with large damage or wide ripple effects, where public material is sufficient

## Classification Criteria

- Attack cost (used instead of severity): Low = unauthenticated lookup, brute force, exposed keys, unpatched / Medium = stolen accounts/sessions, via outsourced processor/vendor/cloud / High = zero-day, isolation bypass / Unknown = path undisclosed. If the path is only partly disclosed, (inferred).
- Initial access path (attacker view): Direct web/API attack / Use of accounts/keys / Via vendor/cloud / Undisclosed
- Failed control (practitioner view): Authentication/authorization / Vendor/cloud access / Accounts/keys/sessions / Patching / Assets/data / Distribution integrity / Availability / Undisclosed
- ATT&CK initial access: mechanically mapped from the path (T1190, T1078, T1199). All are inferred.
- Evidence tags: [Official] company or agency announcement, [Reported] media reports, [Claimed] attacker or third-party claims (unverified), [Inferred] this record's judgment
- Evidence level and damage size are marked separately. Even if damage is large, if the only evidence is [Reported], it stays that way.
- The disclosure date is the earliest of the company notice, the report to authorities, and the first media report. On 2026-12-15, 5 incidents were corrected and their incident IDs changed (Hyundai Card 1206→1208, Internet Post Office 1125→1127, Yellow Umbrella 1110→1114, Lezhin Comics 1130→1203, SOOP 1206→1209). On 2026-12-16, 3 more were corrected (KEPCO 1122→1120, Happy ICT 1211→1207, Cashwalk 1101→1203: the occurrence date had been recorded as the disclosure date). Since 2026-12-30, incident IDs and filenames stay the same even when a disclosure date is corrected, so that external links do not break. Ten incidents were corrected that day, so the date in their ID differs from the disclosure date. Follow the disclosure date in the record and `index.json`.

Attack cost distribution (cumulative since 2026, domestic and game companies, incl. inferred): <!--n:cost-->Low 161, Medium 103, High 5, Unknown 243<!--/n-->
Attack techniques (same scope): <!--n:technique-->confirmed from public sources 279, undisclosed 233<!--/n-->

## List

The full list of domestic and overseas incidents is split by disclosure year: [LIST_2027_EN.md](LIST_2027_EN.md) and [LIST_2026_EN.md](LIST_2026_EN.md).

## How to Add a New Incident

1. Add a row to the report's Chapter 2 table.
2. Create `Korea/2027/INC-2027-MMDD-TARGET_KR.md` (overseas and overseas game companies: `global/2027/`) in the same format.
3. Find attack techniques in public sources and fill the "Attack Techniques" section. If none, write undisclosed and where we looked.
4. Based on the attack techniques and failed control, write 2–3 lines of prevention checkpoints.
5. Add one line each to that year's list ([LIST_2027_EN.md](LIST_2027_EN.md)) and `index.json` (with `year`), newest first.
6. Run `python3 -I scripts/make_stats.py . YYYY-MM-DD` to update STATS and the counts and record dates in README and LIST. The script fills everything between `<!--n:name-->` and `<!--/n-->`, so do not edit those parts by hand.

## License and Attribution

| Material | License |
|---|---|
| Records (`Korea/`, `global/`, `deep/`, `analysis/`), `detection/`, README, STATS, `index.json` | [CC BY 4.0](LICENSE) |
| Scripts (`scripts/`) | [MIT](scripts/LICENSE) |

Commercial use, modification and redistribution are all allowed, but **you must credit the source whenever you use this material** (the attribution condition of CC BY 4.0).

### How to Credit

Include these four items.

1. Creator: ryan1a84
2. Title and link: "Security Incident Records (per incident)", https://github.com/ryan1a84/cyber-security-incidents
3. License: CC BY 4.0
4. Changes: say so if you edited or reworked the material

Example:

```
Source: ryan1a84, "Security Incident Records (per incident)", https://github.com/ryan1a84/cyber-security-incidents (CC BY 4.0)
```

When quoting a single record, add its incident ID and file link.

```
Source: ryan1a84, "Security Incident Records (per incident)" INC-2026-0112-KYOWON, https://github.com/ryan1a84/cyber-security-incidents/blob/main/Korea/2026/INC-2026-0112-KYOWON_EN.md (CC BY 4.0)
```

If you processed the figures or redrew them as tables or charts, add `modified` at the end. For papers and reports, use the repository's [CITATION.cff](CITATION.cff) ("Cite this repository" on GitHub).

### Not Covered by the License

- Articles, notices and reports linked under "References" in each record belong to their copyright holders and are not covered by this license. Follow the original source's terms when you reproduce them.
- Company and organization names and trademarks belong to their owners.
- These records are compiled from public sources and their accuracy is not guaranteed (Section 5 of the license). Please check the evidence tags (`[Official]`, `[Reported]`, `[Claimed]`, `[Inferred]`) as well.
