# [Deep Analysis] Leak at delivery agency sub-processor PLY (플라이) (claimed unauthenticated Firebase)

> Incident record: [INC-2026-0818-PLY](../../Korea/2026/INC-2026-0818-PLY_EN.md) · Written as of 2026-12-15

| Field | Value |
|---|---|
| Impact Scale | Large (about 330,000 records acknowledged by the company, including riders' resident registration numbers and bank accounts, downstream/chain impact on client companies) |
| Attack Cost | Low (inferred) (if the attacker's claim is true, direct queries of an unauthenticated cloud DB) |
| Evidence level | Low: damaged items and timeline confirmed by company and client notices. Intrusion path is only the attacker's claim |
| Threat Actor | Forum seller 'exfilar' (self-described attacker). No attribution beyond that |

Evidence tags: [Official] announcements by affected organizations and authorities, [Reported] observed facts from media reports and security vendor reports, [Claimed] claims by attackers or third parties (unverified), [Inferred] assessment by a source or by this document. Impact scale and evidence level are recorded separately.

## 1. Key Findings

**Confirmed**
- Around 8.14 there was unauthorized external access to PLY's system [Official] (company apology as reported by Dailysecu (데일리시큐)).
- The number of suspected leaked records identified by the company is about 330,000 [Official] (Dailysecu).
- Names, contact details, addresses, bank account information and resident registration numbers of admins and riders were included [Official] (Dailysecu).
- For some ordering customers, even building entrance passwords in order notes were leaked [Official] (Dailysecu, Topstarnews (톱스타뉴스)).
- The outsourcing structure is Yogiyo (요기요) and SSG.COM (SSG닷컴) → Barogo (바로고) (processor) → PLY (sub-processor) [Reported] (Topstarnews, Businesspost (비즈니스포스트)).
- The client companies immediately stopped sub-outsourcing to PLY [Official] (Yogiyo and SSG.COM notices, Topstarnews and Businesspost).

**Unconfirmed**
- The company did not disclose the intrusion path. It only said, "We will confirm the cause and scope of the leak through investigative authorities" [Official] (Dailysecu).
- The explanation of missing Firebase security rules is only the seller's claim [Claimed].
- The scale of 47.9 million rows (46.6GB) is also unverified. DiarioBitcoin wrote that it is unverified, saying "the seller controls what is shown" [Reported].
- Leaks of plaintext passwords, PG API keys and driver's license numbers are not in the company notice [Claimed].
- Whether write access was actually open and whether data was tampered with is unconfirmed.

**This document's assessment**
- Items acknowledged by the company (riders' resident registration numbers and bank accounts, stores' business registration numbers, customers' addresses and entrance passwords) overlap substantially with the items the seller claims [Inferred]. The data for sale is likely real PLY data.
- If the attacker's claim is correct, the attack cost is effectively zero, because the DB can be read with just the Firebase configuration values contained in the app [Inferred].
- The essence of this incident is the lack of visibility in the sub-outsourcing structure. The principals (Yogiyo and SSG.COM) could not directly see the sub-processor's security level [Inferred].

## 2. Timeline

- **8.13–14:** Attacker claims to have pulled data from the production backend [Claimed] (SOCRadar)
- **Around 8.14:** Unauthorized external access occurs [Official] (Dailysecu)
- **8.14:** Dark Web Informer reports the sale post [Reported] (DiarioBitcoin)
- **8.15:** Report of the forum sale post being reposted [Reported] (Cybersecurity News Everyday)
- **Around 8.15 19:41:** Signs of the incident confirmed via KISA email; at the same time, possible breach reported to KISA [Official] (Dailysecu; the apology says around 19:00)
- **8.17:** SOCRadar summarizes the sale claim [Reported]
- **Around 8.18 15:00:** Leak recognized, access path blocked, reported to PIPC and the police cyber investigation unit [Official] (Dailysecu)
- **Around 8.18 16:50:** PLY notifies Barogo [Reported] (Businesspost)
- **8.19:** PLY official apology [Official] (Dailysecu)
- **Around 8.20 20:00:** SSG.COM notified and becomes aware [Reported] (Businesspost)
- **8.21 18:50:** SSG.COM texts affected customers [Reported] (Businesspost)
- **Around 8.24 20:00:** Yogiyo receives details and data from Barogo [Reported] (Topstarnews)
- **8.26:** Yogiyo's operator sends notification texts [Reported] (Topstarnews)

Notification delay: it took eight days from PLY becoming aware (8.18) to Yogiyo's customer notification (8.26) [Inferred] (calculated from the timeline above). Notification was delayed once at each sub-outsourcing stage.

## 3. Attack Techniques

| Stage | Description | ATT&CK | Evidence |
|---|---|---|---|
| Reconnaissance | Check the Firebase project configuration contained in the app | T1592 | [Inferred] judged from the attacker's claim |
| Initial access | Unauthenticated access to Firebase with no security rules | T1190 | [Claimed] Cybersecurity News Everyday |
| Collection | Read Firestore and Cloud Storage data | T1530 | [Claimed] Cybersecurity News Everyday |
| Exfiltration | Extract 47.9 million rows, 46.6GB | T1530 | [Claimed] SOCRadar |
| Impact (possible) | Tamper with records and change payment paths using write access | T1565.001 | [Reported] DiarioBitcoin's risk description |

- The seller claimed Firestore and Cloud Storage were "readable and writable without authentication" [Claimed] (Cybersecurity News Everyday).
- SOCRadar summarized it as "an unauthenticated Firebase configuration with open read and write access" [Claimed]. The seller's name and Firestore/Cloud Storage do not appear in the SOCRadar post [Reported].
- DiarioBitcoin judged the sample screens to be internally consistent with a Firestore export. The JSONL format is information presented by the seller [Reported].
- Items the seller claims also include plaintext passwords, live PG API keys, card terminal credentials, push tokens and device IDs, and delivery verification photos [Claimed] (DiarioBitcoin, SOCRadar).
- The ATT&CK initial access T1190 in the incident record is also an inferred mapping. No source specified ATT&CK. T1592, T1530 and T1565.001 in the table are this document's mapping.

## 4. Threat Actor

- Overseas forum seller 'exfilar' posted the data for sale [Reported] (Dailysecu, DiarioBitcoin).
- The asking price was USD 60,000, with a preference for Monero (XMR) payment [Claimed] (DiarioBitcoin).
- The posting account appeared to have been created within the last two months [Reported] (DiarioBitcoin).
- Whether the seller is the actual intruder or a broker who received the data is unconfirmed.
- No source gave grounds for attribution to a country or group.

## 5. Impact

- Company acknowledged: about 330,000 records [Official] (Dailysecu)
- Seller claim: 47.9 million rows (46.6GB), of which 6.16 million orders [Claimed] (DiarioBitcoin, SOCRadar)
- Items acknowledged by the company [Official] (Dailysecu):
  - Admins and riders: names, contact details, addresses, bank accounts, resident registration numbers
  - Stores: names, dates of birth, business names, contact details, business registration numbers, addresses
  - Ordering customers: addresses, some contact details, some building entrance passwords
- Yogiyo customers: delivery addresses, safe numbers, some rider requests (including entrance passwords). Yogiyo said it did not pass names to PLY [Official] (Topstarnews)
- SSG.COM customers: Baro Quick delivery addresses, some entrance passwords. Around 40 affected customers [Reported] (Businesspost)
- Building entrance passwords lead not to online harm but to physical risks such as home intrusion [Inferred].

Differences from the incident record:
- The incident record and report state "8.18 report of a sale post for 47.9 million records on a dark forum". Reports of the sale post came earlier, on 8.14 (Dark Web Informer, cited by DiarioBitcoin) and 8.15 (Cybersecurity News Everyday) [Reported]. 8.18 is DiarioBitcoin's publication date.
- Of the client companies in the incident record, Shinsegae Food (신세계푸드) could not be reconfirmed in the sources opened this time. We follow the report's section 3.8 entry [Official] (report 3.8).
- Chapter 2 of the incident record cited 'Firestore and Cloud Storage' and 'exfilar' in a single source sentence. Neither appears in SOCRadar; both appear only in Cybersecurity News Everyday.

## 6. Detection and Prevention Recommendations

**Development**
- Start Firebase security rules with default deny. Do not ship in test mode (`allow read, write: if true`).
- Rules should check `request.auth` together with the document owner field. Checking only login lets users read others' documents.
- Do not keep high-risk data such as riders' resident registration numbers and bank accounts in a Firestore that clients read directly. Move it to separate storage behind a server API.
- Store passwords only as hashes, and keep PG API keys in a secrets store, not the DB.
- Turn on App Check to reduce calls from outside the official app. It does not replace rules.

**Operations**
- Automatically check Firebase rules in the deployment pipeline (stop deployment on public read/write rules).
- Regularly run checks that call the Firestore REST endpoint externally without authentication.
- On receiving a dark web sale post or KISA email, rotate keys and lock down rules the same day first, then investigate. This time it took about three days from the KISA email to blocking.

**Management**
- Principals should include in outsourcing contracts prior approval of sub-outsourcing, submission of sub-processors' security assessment results, and a 24-hour notification clause.
- Reduce the data passed to sub-processors to the minimum items needed for delivery. Have building entrance passwords deleted after delivery is completed.
- Customer notification was delayed eight days through the sub-outsourcing stages. Put in the contract a path for the principal to be notified directly of sub-processor incidents.

## 7. Sources

- Dailysecu, PLY officially confirms personal data leak… about 330,000 suspected records (2026.8.23): https://www.dailysecu.com/news/articleView.html?idxno=208155
- Topstarnews, Yogiyo: breach incident at sub-processor PLY's system (2026.8.26): https://www.topstarnews.net/news/articleView.html?idxno=16174320
- Businesspost, SSG.COM customer data also leaked through delivery app hacking (2026.8.24): https://www.businesspost.co.kr/BP?command=article_view&num=445425
- Cybersecurity News Everyday (citing DarkWebInformer), FLY allegedly dumped (2026.8.15): https://www.hendryadrian.com/?p=110103
- SOCRadar, FLY Firebase data claim (2026.8.17): https://socradar.io/blog/italy-rdweb-gbcsa-schufa-claim-fly-firebase-data/
- DiarioBitcoin, Massive data leak at FLY (Fuga de datos masiva en FLY) (2026.8.18): https://www.diariobitcoin.com/estafas/fuga-de-datos-masiva-en-fly-479-millones-de-registros-y-acceso-de-escritura-sin-proteccion/
- Report: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8 and 4.5
