# [Deep Analysis] Gov24 intrusion via the Kids Portal and memory dump leak

> Incident record: [INC-2026-0929-GOV24](../../Korea/2026/INC-2026-0929-GOV24_EN.md) · Written as of 2026-12-15

| Field | Value |
|---|---|
| Impact Scale | Large (includes 36 resident registration numbers. Count is small and overall scale not confirmed) |
| Attack Cost | Low (inferred) (started from a single vulnerability in an auxiliary page. Vulnerability type undisclosed) |
| Evidence level | Medium: several outlets reported the same content from material the Ministry of the Interior and Safety (MOIS, 행안부) submitted to the National Assembly. No technical account has been published |
| Threat Actor | Unknown. No source gives grounds for attribution |

Evidence tags: [Official] announcements by the victim organization or authorities, [Reported] facts observed in press reports and security vendor reports, [Claimed] claims by attackers or third parties (unverified), [Inferred] judgments by a source or by this document. Impact scale and evidence level are recorded separately.

## 1. Key Findings

**Confirmed**
- At 17:29 on 8.17 there was an external attack targeting a security vulnerability in the "Kids Portal" (어린이포털) within Gov24 (정부24) [Official] (MOIS material submitted to the National Assembly; Newsworks and Media Watch reports).
- In this attack, 11 memory dump files and more from Gov24 servers were taken outside [Official] (same material; Digital Times).
- The leaked items estimated by MOIS are 36 resident registration numbers, 3 phone numbers and 55 Gov24 IDs and passwords [Official] (Newsworks, Media Watch).
- MOIS reported the leak to the PIPC the day after the incident (8.18) [Official] (Newsworks).
- This is the first case of Gov24 losing personal data to hacking [Reported] (Financial News: "This is the first time Gov24 has suffered a personal data leak from external hacking").
- The incident first became known on 9.29–30 through material from the office of lawmaker Jeong Chun-saeng (정춘생) [Reported] (Digital Times).

**Unconfirmed**
- The type of the Kids Portal vulnerability (file download, path manipulation, unpatched component, etc.) has not been disclosed.
- It is not known whether the memory dumps were files already on the server or ones the attacker caused to be created.
- Sources differ on whether "11" refers to the number of files or of servers (see Chapter 5 below).
- Whether the 55 IDs and passwords were plaintext or hashed has not been disclosed.
- More than a month later, the exact scale of the leak has not been confirmed [Reported] (Newsworks).
- Whether data subjects were notified individually is not mentioned in the articles [Reported] (Digital Times).
- Nothing has been disclosed about the attacker, the country of the attack IP or investigation results.

**This document's judgment**
- The core issue appears to be a structure in which an auxiliary service (Kids Portal) and the main service (Gov24) shared the same server resources. A single auxiliary page reached the main service's memory [Inferred].
- Memory dumps bypass DB access control and encryption, because plaintext resident registration numbers and passwords being processed remain in them as-is [Inferred].
- The small count is likely because the dump contained only the sessions in memory at the time of the dump. Whether the attack was repeated is the variable that determines the scale of damage [Inferred].

## 2. Timeline

- **8.17 17:29:** External attack targeting the Kids Portal vulnerability [Official] (MOIS material, Newsworks)
- **8.18:** MOIS submitted a leak report to the PIPC [Official] (Newsworks, Digital Times)
- **8.18–end of September:** The Kids Portal posted only a "system maintenance (service suspension) notice," with no leak notice or apology [Reported] (Newsworks, Digital Times)
- **9.29:** First report by Newsworks [Reported]
- **9.30:** Lawmaker Jeong made it public based on MOIS material; reported by many outlets [Reported] (Digital Times, Media Watch)
- **10.5:** Financial News reported a leak of "memory dump files from 11 servers" [Reported]

Time of awareness: since the report was filed the day after the attack, awareness came within a day [Inferred] (judged from the report date). The detection path (in-house monitoring or outside notice) has not been disclosed.

## 3. Attack Techniques

| Stage | Description | ATT&CK | Evidence |
|---|---|---|---|
| Initial access | Exploited a security vulnerability in the Kids Portal within Gov24 | T1190 | [Official] MOIS material (Newsworks) |
| Collection | Obtained 11 server memory dump files and more | T1005 | [Official] MOIS material (Digital Times) |
| Collection | The dumps contained 55 IDs and passwords | T1005 | [Official] Leaked items (Newsworks) |
| Exfiltration | Dump files taken outside | T1041 | [Inferred] Exfiltration method undisclosed |

- It was reported that the dumps "may contain personal data or account information being processed at the time" [Reported] (Media Watch).
- The 1365 Volunteer Portal, another site run by MOIS, had log files stolen through a file download vulnerability in May [Reported] (report 3.8). Whether the Gov24 case involves the same class of vulnerability has not been confirmed [Inferred].
- No source specified ATT&CK techniques. T1190, T1005 and T1041 in the table are all this document's mappings.
- The account information in the dumps belongs to web app users, so it was not mapped to T1003 (OS Credential Dumping) [Inferred].

## 4. Threat Actor

- There is no official announcement or report on the actor, motive or country.
- No source gives grounds for attribution, so this document does not attribute either.

## 5. Impact

- MOIS estimate: 36 resident registration numbers, 3 phone numbers, 55 IDs and passwords [Official] (Newsworks, Media Watch)
- Financial News listed only resident registration numbers, IDs and passwords, and wrote that MOIS "determined they may have leaked" [Reported]. Other outlets wrote that they were "confirmed to have leaked" [Reported] (Media Watch).
- Difference in "11" wording: Newsworks, Media Watch and Digital Times say "11 memory dump files," while Financial News says "memory dump files from 11 servers" [Reported]. If it was 11 servers, the scope of impact is much wider [Inferred].
- MOIS personal data incidents in the same period: 1,233 people exposed due to a source code error (fine of 273 million KRW), contact details of 3,828 people exposed on Gongyu Nuri (공유누리) [Reported] (Media Watch).
- The "Large" impact scale follows the incident record criterion (includes resident registration numbers). However, since MOIS wording is "possibility," "Medium" is also possible under the report's criterion (lower by one level if only a possibility is confirmed) [Inferred].

Differences from the incident record:
- The statement in Chapter 2 of the incident record that "on September 21 the PIPC requested material on the leak circumstances from MOIS" is likely not about the Gov24 case. The Media Watch original places this sentence right after the paragraph on the 1365 Volunteer Portal and says "September 21, about 4 months after the incident." Newsworks explicitly says "September 21, four months after the 1365 Portal incident" [Reported].
- Report 4.2 cites Gov24 as an example of the "authentication/authorization of externally exposed features" type, but the 4.5 classification table and the incident record give the failed control as "Patching (inferred)." Since the vulnerability type is undisclosed, neither has a basis [Inferred].

## 6. Detection and Prevention Recommendations

**Development**
- Disable memory dump generation on production servers by default. If needed, store dumps encrypted on a separate isolated path.
- Ensure diagnostic dumps, heap dumps and log files cannot be accessed from the web root or download paths.
- Clear resident registration numbers and passwords from memory right after processing, and mask them so they do not remain in logs or dumps.
- Validate file download and path parameters on auxiliary portals using an allowlist.

**Operations**
- Separate auxiliary services such as the Kids Portal from the main service at the server and WAS instance level.
- Alert when large files (.dmp, .hprof, core) are created on a server or sent outside.
- Immediately check all sites horizontally for the cause of incidents at sites of the same ministry (such as 1365).
- Separately from the leak report, post a leak notice where data subjects can see it. A maintenance notice alone is not notification.

**Management**
- Give auxiliary services the same vulnerability assessment cycle and responsible owner as the main service.
- Do not leave incident disclosure to material submitted to the National Assembly; have a procedure for the organization to disclose the circumstances and scale first.

## 7. Sources

- Newsworks (뉴스웍스), "Gov24" breached by hacking… damage scale "in the dark" despite resident registration number leak (2026.9.29): https://www.newsworks.co.kr/news/articleView.html?idxno=855049
- Digital Times (디지털타임스) (reprinted by Daum), "Gov24" breached by hacking… resident registration numbers and other personal data leaked (2026.9.30): https://v.daum.net/v/20260930050144966
- Media Watch (미디어워치) (Inssight), Gov24's first hack… scale of personal data leak still "in the dark" (2026.9.30): https://mediawatch.kr/mobile/article.html?no=261208
- Financial News (파이낸셜뉴스), Gov24 hacking per lawmaker Jeong Chun-saeng's material (2026.10.5): https://www.fnnews.com/news/202610050600345685
- Report: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.2, 4.5
