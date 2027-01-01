# [Incident Record] Douzone Bizon (더존비즈온)

> Summary: Under investigation. Employee VPN account, backup solution zero-day.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1015-DOUZONE |
| Target | Douzone Bizon |
| Category | Domestic |
| Occurred | 10.15~ |
| Disclosed | 10.15~ |
| Type | Supply chain (ERP) |
| Damage | Under investigation |
| Cause | Employee VPN account, backup solution zero-day |
| Impact Scale | Medium |
| Attack Cost | High |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Under investigation] |
| Record Date | 2026-12-22 |

## 1. Incident Overview

- There are two strands.

### Downstream/chain impact and follow-up notices

- 10.30: Customer National Museum Complex Integrated Operations Support Center (국립박물관단지 통합운영지원센터) also announced the possible leak of names, resident registration numbers and account numbers of other-income and business-income earners stored encrypted on Douzone Bizon's accounting backup server. [Official]
- 10.30: Customer Youngseo Medical Foundation (영서의료재단) also notified of a possible leak of business partners' names, account numbers and contact details due to the breach of Douzone Bizon's accounting backup service. It said patients' medical information was not affected because the hospital system was not involved. [Reported]
- 10.30: Customer Jungbu Power Service (중부발전서비스) also notified of a possible impact on employees' personal data in connection with the breach of Douzone Bizon's APO backup server. No actual leak was confirmed, and the items and number of people were not disclosed. [Reported]
- 10.30: Customer Chamzon Automotive (참존오토모티브) (official Bentley dealer) also announced a possible leak of customer data due to the Douzone backup service breach, demanded prevention measures from Douzone, and began reviewing its own backup and data management. [Reported]
- 10.30: Customers Changbi Education (창비교육) and publisher Changbi (창비) also announced a possible leak of author and business-partner contact data due to the Douzone Bizon backup service breach. Whether data actually leaked and which items are under investigation. [Reported]
- 10.30: Petdoc (펫닥) also announced that pre-2022 employee and business-partner data (including resident registration numbers and account numbers) that the former Hairu (하이루) left in the Douzone ERP backup (APO backup service) before the merger may have leaked. It said this is unrelated to current Petdoc and Fourpaws (포포즈) customer data. [Reported]
- 10.30: Customer Korea Ladies Professional Golf Association (한국여자프로골프협회, KLPGA) also notified of a possible leak of members' names, resident registration numbers and addresses due to the Douzone Bizon backup breach. [Reported]
- 10.30: Changbi Education announced that author and business-partner data may have been affected by the Douzone Bizon incident, and said whether data actually leaked and who is affected are under investigation. [Reported]
- 10.31: Customer Jaewon Food (재원푸드) also received notice of the Douzone Bizon APO backup service breach (10.28) and announced on its website a possible leak of employees' and franchisees' names, phone numbers, dates of birth, emails and account numbers. [Official]
- 10.31: Customer ST Unitas (에스티유니타스) also announced a possible leak of counterparties' names, account numbers and resident registration numbers in accounting data due to the Douzone Bizon backup service breach. The data was encrypted and no actual leak was confirmed. [Reported]
- 11.2: The Born Korea (더본코리아) announced a possible leak of business-partner, former and current employee, and customer-service data due to the Douzone Bizon backup service breach, and reported to KISA. [Official/Reported]
- 11.4: Telecom affiliate Withu (위드유) was also reported to have announced a possible leak of employees' names, phone numbers and account information. [Reported]
- 11.4: According to Boannews (보안뉴스)'s 11.4 status list, Kukkiwon (국기원) notified of a possible leak of names, dates of birth or resident registration numbers, contact details, addresses, account information of some other-income and business-income earners, and staff- and award-related data due to the Douzone Bizon APO backup service breach, and completed server blocking, overseas IP blocking and reporting. [Reported]
- 11.4: According to Boannews's 11.4 status list, Sunghyun Accounting Corporation (성현회계법인) notified of a possible leak of names, emails, resident registration numbers, addresses, payroll information and year-end tax settlement data due to the Douzone Bizon APO backup service breach. [Reported]
- 11.4: According to Boannews's 11.4 status list, Chuncheon Cultural Foundation (춘천문화재단) notified of a possible personal data leak due to the Douzone Bizon APO backup service breach; the leaked items were not confirmed. [Reported]
- 11.4: According to Boannews's 11.4 status list, Korea Financial Planning Association (한국재무설계협회) notified of a possible leak of some personal data stored on Douzone Bizon servers due to the Douzone Bizon APO backup service breach, and completed blocking of the server, overseas IP blocking and reporting. [Reported]
- 11.4: According to Boannews's 11.4 status list, Valex Service (발렉스서비스) notified of a possible leak of names, phone numbers, emails, business registration numbers and resident registration numbers due to the Douzone Bizon APO backup service breach. [Reported]
- 11.4: According to Boannews's 11.4 status list, Jeonbuk Culture and Tourism Foundation (전북문화관광재단) notified of a possible leak of business registration numbers, partners' account numbers, employee payroll and HR data, resident registration numbers, names, etc. due to the Douzone Bizon backup server breach, and said it would post additional notices and notify individuals once the scope is determined. [Reported]
- 11.4: According to Boannews's 11.4 status list (newly added), KEPCO ES (켑코이에스) notified of a possible leak of names, affiliations, job titles, contact details, resident registration numbers and business registration numbers due to the Douzone Bizon APO backup service breach. [Reported]
- 11.4: According to Boannews's 11.4 status list, T&S Engineering (티앤에스엔지니어링) notified of a possible leak of names, phone numbers, emails, business registration numbers, resident registration numbers and account numbers due to the Douzone Bizon APO backup service breach. [Reported]
- 11.4: According to Boannews's 11.4 status list, Korea Kin-Ball Association (한국킨볼협회) notified of a possible leak of names, contact details, emails, addresses, resident registration numbers and account information due to the Douzone Bizon Smart A 10 breach, and completed blocking of the VPN account used in the intrusion, disabling of VPN, and reporting. [Reported]
- 11.4: Customer Pantech C&I (팬택씨앤아이) was also flagged for a possible leak of employees' resident registration numbers, payroll, accounts, health information, etc. due to the APO backup service breach (Boannews status table). [Reported]
- 11.4: Customer P&S Logis (피앤에스로지스) was also flagged for a possible leak of resident registration numbers, payroll, accounts, dependents, health information, etc. due to the APO backup service breach (Boannews status table). [Reported]
- 11.4: Korea Machine Tool Manufacturers' Association (한국공작기계산업협회) was also flagged for a possible leak of names, contact details, resident registration numbers and account numbers due to the Douzone backup server breach (Boannews status table). [Reported]
- 11.4: Hanuri Reading Debate Essay (한우리독서토론논술) was also flagged for a possible leak due to the APO backup service breach and shut down the affected server and blocked overseas IPs. Items are under investigation (Boannews status table). [Reported]
- 11.6: K Auction (케이옥션) ended its use of the cloud and backup service on May 1 but received a possible-leak notice about 6 months later; the data was reported to include resident and alien registration numbers and account numbers of all employees and payees. [Reported]
- 11.6: Jeonnam Information & Culture Industry Promotion Agency (전남정보문화산업진흥원) also posted a notice of a possible personal data leak and breach on its website, and Boannews classified the cause as the Douzone Bizon APO backup service (leaked items under investigation). [Official/Reported]
- 11.6: Nowon Cultural Foundation (노원문화재단) (Library Planning Office) also announced a possible leak of staff, business-partner and income earners' resident registration numbers, contact details and some account numbers due to the backup server breach. It said library user data was not affected. [Reported]
- 11.6: Jeonbuk Content Convergence Agency (전북특별자치도 콘텐츠융합진흥원) also announced a possible leak due to the APO backup service breach. It did not disclose items or scale. [Reported]
- 11.6: KAC Airport Service (KAC공항서비스), a subsidiary of Korea Airports Corporation (한국공항공사), also notified of a possible leak of names, contact details, emails, etc. due to the APO backup service breach. The affected population and scale are undisclosed. [Reported]
- 11.10: It was reported that NongHyup Bank (농협은행) subsidiary AgileSoDA (애자일소다) also announced on its website a possible leak of iCUBE accounting and HR data (including resident registration numbers and financial, payroll and tax information) stored on Douzone Bizon servers. [Reported]
- 11.13: According to Boannews's 11.13 status list, Seoul Childcare Support Center (서울시육아종합지원센터) notified of a possible leak of names, contact details, emails, addresses, resident registration numbers and account information due to the Douzone Bizon Smart A 10-related breach. [Reported]
- 11.13: Gwangju Tourism Organization (광주관광공사) also issued a suspected-leak notice due to the Douzone Bizon service breach and said it would post again if a leak is confirmed (Boannews status table). [Reported]
- 11.13: Healthy Physical Activity Research Institute (건강한신체활동연구소) was also flagged for a possible leak of names, contact details, addresses, encrypted resident registration numbers and accounts due to the Smart A 10 breach (Boannews status table). [Reported]
- 11.13: Valex Special Logistics (발렉스특수물류) was also flagged for a possible leak of employees' HR, payroll, account and health information and business partners' contact details due to the APO backup service breach (Boannews status table). [Reported]
- 11.13: Smob Company (스몹컴퍼니) was also flagged for a possible leak of names, resident registration numbers, contact details, addresses and accounts due to the APO backup service breach (Boannews status table). [Reported]
- 11.13: Shinjin SM (신진에스엠) was also flagged for a possible leak due to the APO backup service breach. Items are unconfirmed (Boannews status table). [Reported]
- 11.13: Youngsan University Industry-Academic Cooperation Foundation (영산대학교 산학협력단) was also flagged for a possible leak of names, accounts, resident registration numbers, phone numbers and addresses due to the APO backup service breach (Boannews status table). [Reported]
- 11.13: Korea Product Safety Management Institute (한국제품안전관리원) was also flagged for a possible leak due to the APO backup service breach. Items are under review (Boannews status table). [Reported]
- 11.13: Haengbok Maru (행복마루) was also flagged for a possible leak of resident registration numbers, mobile phone numbers, account numbers, addresses and dependents' information due to the Smart A 10 breach (Boannews status table). [Reported]
- 11.13: Accounting firm Rian (리안) also reported to the PIPC a possible leak of one client company's names, resident registration numbers (last digits encrypted), mobile phone numbers, etc. due to the Smart A 10 breach (Boannews status table). [Reported]
- 11.13: THE Yeolsimhi (THE열심히) was also flagged for a possible leak of former and current employees' HR, payroll, account and resident registration numbers and dependents' information due to the APO backup service breach (Boannews status table). [Reported]
- 11.19: Gokseong-gun Future Education Foundation (곡성군미래교육재단) was newly added to Boannews's 11.19 status list as an organization with a possible leak due to the Douzone Bizon data backup service (APO) breach. Leaked items are being checked, and it completed containment and reporting to the relevant authorities. [Reported]
- 11.19: Gwangju Women's Foundation (광주여성재단) (Gwangju Women and Family Foundation, 광주여성가족재단) was added to Boannews's 11.19 status list as an organization with a possible leak due to the Douzone Bizon data backup service (APO) breach; leaked items are under investigation, and it completed containment and reporting to the relevant authorities. [Reported]
- 11.19: The Gwangju Research Institute (광주연구원) was also confirmed to have a possible leak of names, dates of birth, resident registration numbers, account numbers, income information, etc. due to the APO backup service breach (Boannews status table). [Reported]
- 11.19: Korea Electronic Certification Authority (한국전자인증) also announced a possible leak of employees' and retirees' names, resident registration numbers (last digits encrypted), mobile phone numbers, emails and account numbers due to the Smart A 10 breach (Boannews status table). [Reported]
- 11.20: Damyang-gun Cultural Foundation (담양군문화재단) also announced a possible personal data leak, saying it was notified of signs that some encrypted data was exfiltrated from Douzone Bizon's APO backup server. It did not disclose items or scale. [Reported]
- 11.20: Daewoo ST (대우에스티) also notified of a possible leak of employees' and other/business-income earners' names, resident registration numbers, contact details and addresses, and some account numbers (all encrypted), following signs of exfiltration from the Douzone Bizon backup server. [Reported]
- 11.20: Korea Nagase (한국나가세) also said it received notice of the Douzone Bizon APO backup server breach on 11.19 and notified of a possible leak of retired employees', day laborers' and business/other-income earners' resident registration numbers, payroll, account numbers, etc. [Reported]
- 11.23: ESTsecurity (이스트시큐리티), developer of ALYac (알약), also announced a possible leak of customer and partner contacts' names and contact details, some resident registration numbers and account numbers, and retirees' data due to the Douzone Bizon backup server breach. It said the data was encrypted and no actual leak was confirmed. [Reported]
- 11.23: Incheon Airport Facilities Management (인천공항시설관리) was also reported to have a possible personal data leak due to the Douzone Bizon data backup service breach and to have completed containment and reporting to the relevant authorities. Items are under investigation. [Reported]
- 11.23: Genesis Lab (제네시스랩) was also reported to have received notice of unauthorized access to the Douzone Bizon APO server, notified of a possible leak of former and current employees' names, resident registration numbers, account numbers and addresses, and reported to the relevant authorities. [Reported]
- 11.25: Hanwha Connect (한화커넥트) also announced, following an additional Douzone Bizon notice (11.23), signs of exfiltration of backup data containing employees' corporate card numbers and account numbers and business-partner contacts' resident registration numbers and contact details. Whether data actually leaked is under investigation. [Reported]
- 11.27: Seoul Public Activity Support Center (서울시공익활동지원센터) also announced a possible leak of withholding-tax subjects' (former and current staff, lecturers and advisors, meeting participants) names and resident registration numbers, retirees' IRP account numbers, etc. due to the Douzone Bizon APO backup server breach. [Reported]
- 12.3: Saebit Accounting Corporation (새빛회계법인) also announced that it was notified of a leak of data on 3 employees of an outsourced client (Yoldi Development SA Korea branch, 욜디벨로프먼트에쓰에이 한국지점) stored in the ERP, due to unauthorized access to a Douzone Bizon development server. [Official]
- 12.14: Daesung Construction (대성건설) was added to Boannews's 12.14 status list as an organization checking a possible leak due to the Douzone Bizon APO backup server breach. It said the backup data was encrypted. In the same status list, Korea Nagase and Daewoo ST (recorded 11.20) were again listed as suspected-leak organizations. [Reported]
- 12.21: The Immigration Policy Institute (이민정책연구원) also posted a notice of a possible leak of 11 items (login ID, mail ID, name, phone, mobile, rank, position, encrypted password, department, company, employee number) after Douzone Bizon told it that the institute's data was returned while an attacker attacked Douzone's groupware Bizbox Alpha, which the institute used before. Former users including retirees are covered; the number was not disclosed. The report dates the attack 6.4 and Douzone's KISA report 8.15, and does not say whether it is part of the October incident. [Reported]

## 2. Attack Techniques

- On October 15, data on Smart A 10-related servers was accessed and viewed using an employee VPN account. [Official] ([Digital Today (디지털투데이), Douzone Bizon breach in backup service and SaaS (2026.10)](https://www.digitaltoday.co.kr/en/view/119386/douzone-bizon-breach-in-backup-service-and-saas-scope-under-review))
- The stolen VPN account and VPN function were blocked, and overseas IPs were blocked. [Official] ([iThome, Douzone Bizon breach (2026.10.28)](https://www.ithome.com.tw/news/180030))
- For APO backup, part of the encrypted backups was exfiltrated via a vulnerability in the Ahsay solution. [Official] ([Digital Today, Douzone Bizon breach in backup service and SaaS (2026.10)](https://www.digitaltoday.co.kr/en/view/119386/douzone-bizon-breach-in-backup-service-and-saas-scope-under-review))
- The company said all backups were encrypted and there were no signs that encryption keys leaked. [Official] ([iThome, Douzone Bizon breach (2026.10.28)](https://www.ithome.com.tw/news/180030))
- Huntress observed chained exploitation of AhsayCBS authentication bypass and command injection from October 7 (link to the Douzone case unconfirmed). [Official] ([Huntress, Threat Actors Exploit Critical AhsayCBS Flaws (2026.10)](https://www.huntress.com/blog/ahsaycbs-flaws-exploit))
- KISA recommended Ahsay product security updates on October 21. [Reported] ([Business Watch (비즈니스워치), Douzone Bizon breach (2026.10.26)](https://news.bizwatch.co.kr/article/mobile/2026/10/26/0014/))

## 3. Prevention Checkpoints

- **Employee VPN:** Require second-factor authentication for VPN login and block overseas access.
- **Backup solution:** Apply Ahsay security updates immediately and restrict access to the admin console.
- **Development server access:** Detect unusual server access by VPN accounts.

## References

- SBS Biz, Douzone Bizon judged a serious incident (2026.10.26): https://biz.sbs.co.kr/amp/article/20000342048
- Boannews, [Douzone Bizon Incident] Status of suspected-leak companies as of November 5 (2026.11.5): https://www.boannews.com/news/articleView.html?idxno=147045
- Business Watch, Douzone Bizon breach (detected 10.15, presumed Ahsay zero-day) (2026.10.26): https://news.bizwatch.co.kr/article/mobile/2026/10/26/0014/
- Digital Today, Douzone Bizon breach in backup service and SaaS (2026.10): https://www.digitaltoday.co.kr/en/view/119386/douzone-bizon-breach-in-backup-service-and-saas-scope-under-review
- iThome, Douzone Bizon breach (2026.10.28): https://www.ithome.com.tw/news/180030
- Huntress, Threat Actors Exploit Critical AhsayCBS Flaws (2026.10): https://www.huntress.com/blog/ahsaycbs-flaws-exploit
- Dailysecu (데일리시큐), National Museum Complex announces possible personal data leak… aftermath of Douzone Bizon hack (2026.10.31): https://www.dailysecu.com/news/articleView.html?idxno=209206
- MTN, [After the Douzone Hack ①] "Hacked at Douzone, damage borne by customers"... compensation not easy either (2026.11.4): https://news.mtn.co.kr/article/2026110313553225158
- Dailysecu, Jungbu Power Service also affected by Douzone Bizon hack… possible leak of employee personal data (2026.11.2): https://www.dailysecu.com/news/articleView.html?idxno=209238
- Digital Daily (디지털데일리), "From academies and publishers to experience programs"… red light for personal data in the education sector (2026.11.2): https://m.ddaily.co.kr/page/view/2026110210284203060
- Money Today (머니투데이) (republished by supple.kr), Publisher 'Changbi' also hit by Douzone Bizon hack… "possible data leak" (2026.10.31): https://supple.kr/news/cmvwdpg4xdo0w13pafoqtme5e
- Dailysecu, Petdoc also affected by Douzone Bizon hack… possible leak of former Hairu staff and partner personal data (2026.10.31): https://www.dailysecu.com/news/articleView.html?idxno=209211
- Dailysecu, Jaewon Food: possible leak of employee and franchisee personal data in aftermath of Douzone Bizon hack (2026.10.31): https://www.dailysecu.com/news/articleView.html?idxno=209213
- SBS Biz, Is the Paik's Coffee app OK?… The Born files suspected-leak report (2026.11.3): https://biz.sbs.co.kr/amp/article/20000343889
- Money Today Broadcasting (머니투데이방송), [After the Douzone Hack ①] "Hacked at Douzone, damage borne by customers"... compensation not easy either (2026.11.4): https://news.mtn.co.kr/article/2026110313553225158
- Boannews, [Douzone Bizon Incident] Status of suspected-leak companies (2026.11.4): https://www.boannews.com/news/articleView.html?idxno=146975
- Boannews, [Douzone Bizon Incident] Status of suspected-leak companies as of November 13... possible leaks at 13 companies and organizations (2026.11.13): https://www.boannews.com/news/articleView.html?idxno=147248
- Money Today Broadcasting, Article on spreading damage to customers from the Douzone Bizon hack (2026.11.6): https://news.mtn.co.kr/article/2026110514570439677
- Dailysecu, Jeonnam Information & Culture Industry Promotion Agency announces possible personal data leak… impact of Douzone Bizon hack (2026.11.6): https://www.dailysecu.com/news/articleView.html?idxno=209350
- Boannews, [Douzone Bizon Incident] Status of suspected-leak companies as of November 10... possible leaks at AgileSoDA and Jeonnam Information & Culture Industry Promotion Agency (2026.11.10): https://www.boannews.com/news/articleView.html?idxno=147151
- Dailysecu, Nowon Cultural Foundation announces possible leak of personal data including resident registration numbers and account numbers (2026.11.6): https://www.dailysecu.com/news/articleView.html?idxno=209349
- Dailysecu, Jeonbuk Content Convergence Agency: signs of personal data leak… impact of Douzone Bizon hack (2026.11.7): https://www.dailysecu.com/news/articleView.html?idxno=209353
- Dailysecu, KAC Airport Service notifies of possible personal data leak due to Douzone Bizon hack (2026.11.7): https://www.dailysecu.com/news/articleView.html?idxno=209352
- MTN, [Exclusive] NongHyup Bank AI subsidiary AgileSoDA possibly hit by hacking (2026.11.10): https://news.mtn.co.kr/article/2026111009485562248
- Boannews, [Douzone Bizon Incident] Status as of November 19... 4 more found including Korea Electronic Certification Authority (2026.11.19): https://www.boannews.com/news/articleView.html?idxno=147382
- Dailysecu, Damyang-gun Cultural Foundation announces possible personal data leak… aftermath of Douzone Bizon hack (2026.11.25): https://www.dailysecu.com/news/articleView.html?idxno=209711
- Dailysecu, ALYac developer ESTsecurity announces possible personal data leak (2026.11.26): https://www.dailysecu.com/news/articleView.html?idxno=209780
- Dailysecu, Hanwha Connect also concerned about data leak in aftermath of Douzone Bizon backup server hack (2026.12.1): https://www.dailysecu.com/news/articleView.html?idxno=209881
- Dailysecu, Possible personal data leak at Seoul Public Activity Support Center… aftermath of Douzone Bizon hack continues (2026.11.28): https://www.dailysecu.com/news/articleView.html?idxno=209797
- Saebit Accounting Corporation, Notice of personal data leak (2026.12.3): https://www.forvismazars.com/kr/ko/who-we-are/8/2026/4
- Boannews, [Douzone Bizon Incident] Status as of December 14... 3 suspected-leak organizations including Daesung Construction, Korea Nagase and Daewoo ST (2026.12.14): https://www.boannews.com/news/articleView.html?idxno=147979
- Dailysecu (데일리시큐), Immigration Policy Institute hit by Douzone Bizon groupware hack… possible leak of 11 items of personal data (2026.12.22): https://www.dailysecu.com/news/articleView.html?idxno=210418

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
