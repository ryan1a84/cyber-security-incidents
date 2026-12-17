# [사고 기록] 유럽 마트·혈액원 냉장설비 조작 (프랑스 등 10개국)

> 한 줄 요약: 프랑스 약 700개 매장, 11.2 9개국 추가 피해. 인터넷에 노출된 냉장 컨트롤러를 약한 비밀번호로 원격 조작.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1012-EU-FRIDGE-CONTROLLERS |
| 대상 | 유럽 마트·혈액원 냉장설비 조작 (프랑스 등 10개국) |
| 구분 | 해외 |
| 발생일 | 10.11 |
| 공개일 | 10.12 |
| 유형 | 서비스 중단 |
| 피해 | 프랑스 약 700개 매장, 11.2 9개국 추가 피해 |
| 원인 | 인터넷 노출·약한 비밀번호 냉장 컨트롤러 원격 조작 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 자산·데이터 |
| ATT&CK 초기 침투 | T1190 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 10월 11~12일 밤 프랑스 슈퍼마켓 냉장설비 설정이 바뀌어 냉장고가 데워졌습니다. 파리 검찰은 약 700개 매장이 피해를 봤다고 밝혔습니다 [공식].
- Intermarché·Netto 300곳 이상, Coopérative U, E.Leclerc, Monoprix 등이 피해를 봤고 상품 폐기와 화재 15건 이상이 이어졌습니다 [보도].
- 11월 2일 벨기에·아일랜드·스웨덴·이탈리아 등 9개국 매장에서 2차 피해가 났고, 프랑스 혈액원 냉장설비도 노려졌습니다 [보도].
- 프랑스 정부는 이란 혁명수비대(IRGC) 산하 부대를 배후로 지목하고 3명에게 국제 체포영장을 발부했습니다 [공식].

## 2. 공격 기법

- ANSSI는 Danfoss AK-SM·AK-SC 계열 냉장 컨트롤러가 방화벽·망 분리 없이 인터넷에 바로 노출돼 있었다고 밝혔습니다. [공식] ([Le Monde Informatique, Frigos de supermarchés piratés : l'Anssi pointe des failles de sécurité élémentaires (2026.10.22)](https://www.lemondeinformatique.fr/cybersecurite-conformite/2026-10-22-frigos-de-supermarches-pirates-l-anssi-pointe-des-failles-de-securite-elementaires))
- 관리 화면은 약한 비밀번호로만 보호됐고, ANSSI는 제로데이나 고도의 공격이 아니라고 봤습니다. [공식] ([Le Monde Informatique, Frigos de supermarchés piratés : l'Anssi pointe des failles de sécurité élémentaires (2026.10.22)](https://www.lemondeinformatique.fr/cybersecurite-conformite/2026-10-22-frigos-de-supermarches-pirates-l-anssi-pointe-des-failles-de-securite-elementaires))
- 공격자는 제상(defrost) 설정을 고온으로 바꿨습니다. [보도] ([ABC News, What to know about 'unprecedented' cyberattacks on refrigerators in France (2026.11.10)](https://abcnews.com/International/unprecedented-cyberattacks-refrigerators-france/story?id=138028066))
- 2차 피해 매장들도 Danfoss 외부 냉장 제어 시스템을 썼고, 에스토니아 피해 장비는 구형 모델이었습니다. [보도] ([Euronews, Which countries in Europe have been hit by supermarket fridge cyber incidents (2026.11.3)](https://www.euronews.com/2026/11/03/which-countries-in-europe-have-been-hit-by-supermarket-fridge-cyber-incidents))

## 3. 재발 방지 점검 포인트

- **설비 원격 관리:** 냉장·공조 컨트롤러를 인터넷에서 떼고 원격 관리는 VPN·허용 IP로만 엽니다.
- **관리자 비밀번호:** 약한 비밀번호를 바꾸고, 단종 장비는 교체 계획을 세웁니다.
- **온도 경보:** 설정값 변경과 온도 이상을 별도 경보로 받아 야간에도 대응합니다.

## 참고 자료

- Le Monde Informatique, Frigos de supermarchés piratés : l'Anssi pointe des failles de sécurité élémentaires (2026.10.22): https://www.lemondeinformatique.fr/cybersecurite-conformite/2026-10-22-frigos-de-supermarches-pirates-l-anssi-pointe-des-failles-de-securite-elementaires
- Euronews, Which countries in Europe have been hit by supermarket fridge cyber incidents (2026.11.3): https://www.euronews.com/2026/11/03/which-countries-in-europe-have-been-hit-by-supermarket-fridge-cyber-incidents
- ABC News, What to know about 'unprecedented' cyberattacks on refrigerators in France (2026.11.10): https://abcnews.com/International/unprecedented-cyberattacks-refrigerators-france/story?id=138028066

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
