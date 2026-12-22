# [Incident Record] 28\~30 universities (rERP)

> Summary: 12,000 accounts at Pusan National University, etc. Repeated queries with hijacked sessions, web shell (3.3).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1114-UNIV-RERP |
| Target | 28\~30 universities (rERP) |
| Category | Domestic |
| Occurred | 11.14 |
| Disclosed | 11.14 |
| Type | Supply chain (common solution) |
| Damage | 12,000 accounts at Pusan National University, etc. |
| Cause | Repeated queries with hijacked sessions, web shell (3.3) |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported/Inferred] |
| Record Date | 2026-12-15 |

## 1. Incident Overview (Report 3.3: chain intrusion of university research administration systems (rERP))

- A standard solution shared by many universities' industry-academic cooperation foundations became the attack target. Several universities' notices give the same attack time: November 14, 06:22.
- **Attack method [Reported]:**
  - Normal lookup functions were called repeatedly with authentication sessions and accounts that appear to have been stolen in advance (how the sessions were hijacked is undisclosed).
  - Some schools' systems kept the default limit of 500 rows per query, and the attacker collected data in bulk by querying rapidly and repeatedly while only changing the conditions. The limit setting itself was not changed.
  - The attack code showed traces of an AI-based penetration testing tool.
- **Solution and scope [Reported]:**
  - The target was reported to be Webcash (웹케시) rERP.
  - In the Daegu Haany University case, Webcash detected the attack and notified the school, which became aware of the 06:22 attack 4 hours 8 minutes later.
  - According to Ministry of Education data (released to the National Assembly), 31 schools were investigated and 68,644 accounts were leaked at 18 schools.
- **Another attack flow [Reported]:** The sequence S2W reconstructed from files leaked by the attacker.
  1. Vulnerability allowing unauthorized reading of server files
  2. Theft of the remote deployment authentication key and web server configuration files
  3. Web shell installation
  4. Browsing of accounts, permissions and OS
  5. Defacement of some pages
  At 4 schools using the university accounting information system, an internal data lookup function that required no login was abused; at one university, a test DB lookup page left on the production server was abused.
- Whether the solution developer itself was breached has not been confirmed. Sookmyung Women's University said it was notified of the incident by the developer.
- **University measures:** Blocking external access and switching to campus-network-only access, VPN, introducing second-factor authentication, resetting all passwords.

### Downstream/chain impact and follow-up notices

- 11.14: The Research & Industry-Academic Cooperation Foundation of Hankuk University of Foreign Studies also confirmed signs of unauthorized external access and leakage on its research fund management system (rERP) server, stopped the system from 1 p.m., and said it deleted the intrusion files, abnormal schedulers and vulnerable application. Leaked items and scale were not disclosed. [Reported]
- 11.15: The Industry-Academic Cooperation Foundation of Daegu Haany University also announced that its integrated research administration system (RERP) was attacked at 6:22 a.m. on the 14th and 1,281 records of staff numbers, student numbers, names, department names and sign-up dates (30 including dates of birth) were leaked. It became aware at 10:30 the same day through notification from Webcash. [Official/Reported]
- 11.16: Pusan National University announced that a hacker stole log information from the research fund management system server around 06:22 on the 14th and about 500 records of staff numbers, names, department names and sign-up dates were leaked, but the Ministry of Education count (reported 12.2) was 12,170 accounts, about 24 times more. [Official/Reported]
- 11.16: The Industry-Academic Cooperation Foundation of Sookmyung Women's University also announced a leak of integrated research administration system user information, saying it was notified of the intrusion by the system manufacturer at 10:12 p.m. on the 14th. The initial notice said 1,226 records; the Ministry of Education count (reported 12.2) is 1,284 accounts. [Official/Reported]
- 11.16: The Industry-Academic Cooperation Foundation of Hankyong National University also announced a leak of 772 records (name, ID, department, sign-up information) due to an intrusion through a web vulnerability in the research fund management system. The attacker forged or altered some files and created unauthorized files. [Official]
- 11.16: The Industry-Academic Cooperation Foundation of Hannam University also posted a 'Notice of temporary suspension of the research fund integrated management system (rERP) service and security incident'. It did not disclose whether data was leaked or the scale. [Reported]
- 11.16: The Industry-Academic Cooperation Foundation of Hallym University also announced that an unauthorized outsider accessed the server of the outsourced management company for its integrated research administration system (rERP) and 947 records (83 including dates of birth) were leaked. It occurred around 4 a.m. on 11.14 and was detected around 11:14 a.m. on 11.15. [Reported]
- 11.16: The Industry-Academic Cooperation Foundation of Korea Maritime & Ocean University also announced a leak of 1,359 records due to the rERP intrusion. On the same day the foundations of Hallym University, Sookmyung Women's University and Hankyong National University also announced their leak counts. [Reported]
- 11.17: The Industry-Academic Cooperation Foundation of Dong-eui University also announced that a server related to its research fund management system was hacked externally and information on 530 people, including staff numbers, names, departments, positions, titles, employment status and dates of birth, was leaked. The Ministry of Education count is 1,402 accounts. [Reported]
- 11.17: It was reported that Kumoh National Institute of Technology also became aware of the hacking of its integrated research fund management system on 11.15, notified staff via the staff messenger, and is checking with the operator whether data was leaked. [Reported]
- 11.24: Kongju National University was also included in the list of 28 universities in the ac.kr.zip file published by 'KimJEN' (김젠), the attacker behind the chain rERP hacks. The original text of the foundation's leak notification (user information of the Webcash integrated research fund management system) could not be confirmed. [Reported]
- 11.26: It was reported that the Industry-Academic Cooperation Foundation of Kyungnam University also leaked about 1,000 records (1,202) of staff and student IDs, names, departments and employee numbers from its integrated research administration system, and blocked access, notified individuals and reported to the Ministry of Education and KISA. [Reported]
- 12.2: The Industry-Academic Cooperation Foundation of Incheon National University also said 500 records including students' and staff members' names and student (employee) numbers were leaked through hacking via a security vulnerability in the research fund management system distributed by an outside company (the Ministry of Education count is also 500 accounts). It decided to replace the server, restart it for internal-network use only, and introduce OTP second-factor authentication. [Reported]
- 12.2: It was reported that, according to Ministry of Education data, Chungnam National University also leaked 7,331 accounts, the largest after Inje University and Pusan National University. [Reported]
- 12.2: The Ministry of Education count (released by the office of lawmaker Joo Jin-woo, 주진우) confirmed that Choonhae College of Health Sciences also leaked 430 accounts. The leaked system and items were not disclosed. [Reported]
- 12.2: The Ministry of Education count (released by the office of lawmaker Joo Jin-woo) confirmed that Yong In University also leaked 2,088 accounts. The leaked system and items were not disclosed. [Reported]
- 12.8: Suncheon Jeil College announced the results of its root-cause investigation and completion of measures for the leak of names, resident registration numbers, login IDs and stored password-related values of 430 staff using its accounting system (456 accounts according to the Ministry of Education's 12.2 National Assembly data). It was confirmed after the Ministry of Education Cyber Safety Center notified it on 11.15 of data circulating on Telegram. [Reported]

## 2. Attack Techniques

- 'KimJEN' (김젠) claimed the university hacks on forums and Telegram from November 12 to 17. [Claimed] ([Byline Network (바이라인네트워크), S2W: signs of attack on research administration systems (2026.11.19)](https://byline.network/2026/11/19-688/))
- The attacker logged in to servers with the stolen remote deployment authentication key and then installed a web shell. [Inferred] ([Byline Network, S2W: signs of attack on research administration systems (2026.11.19)](https://byline.network/2026/11/19-688/))
- KimJEN denied using ARTEX, but S2W raised the possibility that it was used. [Inferred] ([Byline Network, S2W: signs of attack on research administration systems (2026.11.19)](https://byline.network/2026/11/19-688/))
- Hallym University said the rERP outsourced company's server was hacked and it deleted unauthorized files and abnormal schedulers. [Official] ([Dailysecu (데일리시큐), Aftermath of chain hacking of 30-plus universities (2026.11.28)](https://www.dailysecu.com/news/articleView.html?idxno=209822))
- Gachon University announced it was unauthorized access exploiting a web application vulnerability. [Official] ([Dailysecu, Aftermath of chain hacking of 30-plus universities (2026.11.28)](https://www.dailysecu.com/news/articleView.html?idxno=209822))
- Pusan National University said log information from the research fund management server was stolen. [Official] ([Dailysecu, Aftermath of chain hacking of 30-plus universities (2026.11.28)](https://www.dailysecu.com/news/articleView.html?idxno=209822))

## 3. Prevention Checkpoints

- **No-login lookups:** Remove lookup functions usable without login and test DB pages.
- **Remote deployment keys:** Prevent the remote deployment authentication key from giving direct access to production servers. (based on inferred path)
- **Repeated queries:** Cut off a session that repeatedly queries 500 rows at a time while only changing conditions.

## References

- Boannews (보안뉴스), Chain hacking of 28 universities (2026.11.17): https://www.boannews.com/news/articleView.html?idxno=147326
- Dailysecu, Aftermath of chain hacking of 30-plus universities (2026.11.28): https://www.dailysecu.com/news/articleView.html?idxno=209822
- Byline Network, S2W analysis of university chain hacking (2026.11.19): https://byline.network/2026/11/19-688/
- Dailymedi (데일리메디), University hospitals breached from the start of 2026… ransomware fears (2026.1.29): https://www.dailymedi.com/news/news_view.php?wr_id=933417
- Dailysecu, [Exclusive] Chain hacking of university industry-academic cooperation foundations spreads… Hallym, Sookmyung, Hankyong National, Hannam, Hankuk University of Foreign Studies and others leak personal information, research administration systems hacked (2026.11.16): https://www.dailysecu.com/news/articleView.html?idxno=209552
- Dailysecu, [Exclusive] Kangwon National University and Daegu Haany University foundations hacked simultaneously… note the identical intrusion time of 6:22 a.m. (2026.11.16): https://www.dailysecu.com/news/articleView.html?idxno=209539
- Nocut News (노컷뉴스), Successive hacking attacks on universities… three universities in Daegu-Gyeongbuk also breached (2026.11.17): https://www.nocutnews.co.kr/news/6607973
- Maeil Shinmun (매일신문), About 70,000 accounts hacked at 18 universities including Inje, Pusan National and Chungnam National… 24-fold gap between Pusan National's notice and Ministry of Education count (2026.12.2): https://www.imaeil.com/page/view/2026120214424239566
- Maeil Shinmun, About 70,000 accounts hacked at 18 universities including Inje, Pusan National and Chungnam National (2026.12.2): https://www.imaeil.com/page/view/2026120214424239566
- Hankyong National University Industry-Academic Cooperation Foundation, Notice of personal information leak and damage relief (2026.11.16): https://www.hknu.ac.kr/bbs/sanhak/350/100097/artclView.do
- Dailysecu, Dong-eui University research fund management system hacked… personal information of 530 people leaked (2026.11.17): https://www.dailysecu.com/news/articleView.html?idxno=209566
- Yonhap News (연합뉴스) (reprinted by Korean Center), PPP lawmaker Joo Jin-woo: "Information on 68,000 accounts leaked at 18 universities including Pusan National" (2026.12.2): https://www.koreancenter.or.kr/news/articleView.html?idxno=1448344
- Boannews, The fallout of the 'rERP' hack?... a crisis for the whole industry-academia-research sector, targeting universities as the weak link (2026.11.24): https://www.boannews.com/news/articleView.html?idxno=147469
- KNN, Kyungnam University system hacked, about 1,000 personal records leaked (2026.11.26): https://news.knn.co.kr/news/article/194987
- Dailysecu, [Exclusive] "Webcash server hacked"... Incheon National University also urgently blocks research administration system: https://www.dailysecu.com/news/articleView.html?idxno=209540
- Kyeonggi Ilbo (경기일보), 500 personal records of Incheon National University students and staff leaked… research fund management system hacked (2026.12.2): https://www.kyeonggi.com/article/20261202580521
- Maeil Shinmun, About 70,000 accounts hacked at 18 universities including Inje, Pusan National and Chungnam National… (Roundup) (2026.12.2): https://www.imaeil.com/page/view/2026120214424239566
- Dailysecu, Suncheon Jeil College announces results of root-cause investigation into personal information leak and completion of measures (2026.12.9): https://www.dailysecu.com/news/articleView.html?idxno=210097

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
