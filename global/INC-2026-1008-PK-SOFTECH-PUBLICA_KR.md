# [사고 기록] PK Softech 경유 스위스 연기금(Publica 등) (스위스)

> 한 줄 요약: 연방 직원 10만 명 이상 추정(AHV 번호·급여·계좌). 연기금 SW 공급사 Akira 침해, 테스트용 실데이터 보관.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1008-PK-SOFTECH-PUBLICA |
| 대상 | PK Softech 경유 스위스 연기금(Publica 등) (스위스) |
| 구분 | 해외 |
| 발생일 | 9월 말 |
| 공개일 | 10.8 |
| 유형 | 랜섬웨어 |
| 피해 | 연방 직원 10만 명 이상 추정(AHV 번호·급여·계좌) |
| 원인 | 연기금 SW 공급사 Akira 침해, 테스트용 실데이터 보관 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 스위스 연방 연기금 Publica가 10월 8일 외부 SW 공급사 공격으로 데이터가 빠져나갔다고 공개했습니다. 공급사는 9월 말 공격을 탐지했습니다 [공식].
- 공급사는 연기금 관리 SW 업체 PK Softech이며, 취리히시 연기금(PKZH)과 베른 연기금 등 다른 고객도 영향을 조사했습니다 [보도].
- Tages-Anzeiger는 연방 직원 10만 명 이상 데이터가 담겼다고 보도했지만 공식 확인은 없습니다 [보도]. PKZH는 AHV 번호·급여·계좌(IBAN)가 포함됐다고 밝혔습니다 [보도].

## 2. 공격 기법

- 연방검찰은 랜섬웨어 조직 Akira가 데이터를 빼냈다고 밝히고 기존 Akira 수사에 이 사건을 합쳤습니다. [공식] ([watson, Von Hackern gestohlene Pensionskassen-Daten: Darum wirft der Fall neue Fragen auf (2026.11)](https://www.watson.ch/schweiz/digital/705538861-pk-softech-ag-und-publica-ransomware-attacke-wirft-neue-fragen-auf))
- PKZH는 SW 이전 테스트용으로 실제 가입자 데이터를 공급사에 보냈다고 밝혔습니다. PK Softech도 프로젝트 중 가명 처리 안 된 데이터가 테스트 시스템에 있었을 수 있다고 인정했습니다. [보도] ([watson, Von Hackern gestohlene Pensionskassen-Daten: Darum wirft der Fall neue Fragen auf (2026.11)](https://www.watson.ch/schweiz/digital/705538861-pk-softech-ag-und-publica-ransomware-attacke-wirft-neue-fragen-auf))
- Publica는 12월 15일 공급사에 보낸 테스트 데이터가 가명 처리에 그쳐 개인 식별이 가능했다고 인정했습니다. 공격자가 데이터 일부를 파괴해 유출 범위도 다 확정하지 못했습니다. [공식] ([Swiss Cybersecurity, Update: Publica räumt Fehler bei Datenanonymisierung ein (2026.12)](https://www.swisscybersecurity.net/news/2026-10-08/bundespensionskasse-publica-meldet-datenabfluss))
- 공급사에 처음 들어간 방법은 공개되지 않았습니다. [보도] ([bluewin, Data Breach Following a Cyberattack on the Federal Pension Fund (2026.10.8)](https://www.bluewin.ch/en/news/data-breach-following-a-cyberattack-on-the-federal-pension-fund-li.3628219))

## 3. 재발 방지 점검 포인트

- **테스트 데이터:** 위탁사에 넘기는 테스트 데이터는 실제로 익명화됐는지 검증한 뒤 넘깁니다.
- **위탁사 보관:** 프로젝트가 끝난 데이터의 삭제 확인을 계약과 정기 점검에 넣습니다.
- **피해 범위 파악:** 위탁사별로 어떤 데이터를 맡겼는지 목록을 미리 관리합니다.

## 참고 자료

- bluewin, Data Breach Following a Cyberattack on the Federal Pension Fund (2026.10.8): https://www.bluewin.ch/en/news/data-breach-following-a-cyberattack-on-the-federal-pension-fund-li.3628219
- watson, Von Hackern gestohlene Pensionskassen-Daten: Darum wirft der Fall neue Fragen auf (2026.11): https://www.watson.ch/schweiz/digital/705538861-pk-softech-ag-und-publica-ransomware-attacke-wirft-neue-fragen-auf
- Swiss Cybersecurity, Update: Publica räumt Fehler bei Datenanonymisierung ein (2026.12): https://www.swisscybersecurity.net/news/2026-10-08/bundespensionskasse-publica-meldet-datenabfluss

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
