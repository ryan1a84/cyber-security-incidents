# [사고 기록] 프랑스 내무부 (업무용 휴대전화 관리 시스템 HESPERIS, 프랑스)

> 한 줄 요약: 행정 직원 업무 메일함 접근, 범위 조사 중. 휴대전화 관리 시스템에 악성 접속, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1224-FRANCE-INTERIOR-HESPERIS |
| 대상 | 프랑스 내무부 (업무용 휴대전화 관리 시스템 HESPERIS, 프랑스) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.24 |
| 유형 | 무단 접근 |
| 피해 | 행정 직원 업무 메일함 접근, 범위 조사 중 |
| 원인 | 휴대전화 관리 시스템에 악성 접속, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 프랑스 내무부가 12.24 업무용 휴대전화 관리 시스템 HESPERIS에 악성 접속이 있었다고 밝혔습니다. 국가사이버보안청(ANSSI)이 먼저 알려 왔습니다. [공식]
- 이 접속으로 메일함을 볼 수 있었습니다. 대상 기기는 대부분 행정 직원용이고, 경찰·헌병 작전 장비는 영향이 없다고 설명했습니다. [공식]
- 시스템을 끄고 해당 계정의 인증서를 모두 교체했습니다. 파리 검찰이 수사에 들어갔고 개인정보 감독기관(CNIL)에도 알렸습니다. [공식]

## 2. 공격 기법

- 공격자는 휴대전화 관리 시스템을 거쳐 직원 메일함에 접근했습니다. [공식] ([Ministère de l'Intérieur, Découverte de connexions suspectes malveillantes à destination du système d'information de gestion (2026.12)](https://www.interieur.gouv.fr/actualites/communiques-de-presse/decouverte-de-connexions-suspectes-malveillantes-a-destination-du-systeme-dinformation-de-gestion))
- 시스템 침투 방법과 열람된 데이터 범위는 조사 중으로, 미공개입니다. [공식] ([Ministère de l'Intérieur, Découverte de connexions suspectes malveillantes à destination du système d'information de gestion (2026.12)](https://www.interieur.gouv.fr/actualites/communiques-de-presse/decouverte-de-connexions-suspectes-malveillantes-a-destination-du-systeme-dinformation-de-gestion))
- 찾아본 곳: 내무부 보도자료, La Libre(Belga). 르몽드·프랑스24 기사는 열지 못함.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 경로가 나오기 전까지 휴대전화 관리(MDM) 서버의 관리 화면을 외부에서 닫고 최신 패치 여부를 확인합니다.
- **메일 접근 분리:** MDM이 뚫려도 메일함이 바로 열리지 않게, 메일 접속에는 별도 인증과 기기 확인을 요구합니다.
- **인증서 일괄 교체:** MDM이 발급한 인증서를 한 번에 폐기하고 다시 발급하는 절차를 미리 연습합니다.

## 참고 자료

- Ministère de l'Intérieur, Découverte de connexions suspectes malveillantes à destination du système d'information de gestion (2026.12.24): https://www.interieur.gouv.fr/actualites/communiques-de-presse/decouverte-de-connexions-suspectes-malveillantes-a-destination-du-systeme-dinformation-de-gestion
- La Libre(Belga), France: le ministère de l'Intérieur cible d'une nouvelle cyberattaque (2026.12.24): https://www.lalibre.be/dernieres-depeches/2026/12/24/france-le-ministere-de-linterieur-cible-dune-nouvelle-cyberattaque-UNU34UHTTVDRTFDXDPJRZXFO4M/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
