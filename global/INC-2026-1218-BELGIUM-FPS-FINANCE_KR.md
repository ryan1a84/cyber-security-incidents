# [사고 기록] 벨기에 연방 재무부(FPS Finance, 국세 행정, 벨기에)

> 한 줄 요약: 약 60만 명 이름·우편번호, 2만 7천 명 주소·계좌. 보유한 등록번호로 대량 조회, 2020년 파일도 유출.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1218-BELGIUM-FPS-FINANCE |
| 대상 | 벨기에 연방 재무부(FPS Finance, 국세 행정, 벨기에) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.18 |
| 유형 | 정보 유출 |
| 피해 | 약 60만 명 이름·우편번호, 2만 7천 명 주소·계좌 |
| 원인 | 보유한 등록번호로 대량 조회, 2020년 파일도 유출 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 인증·인가 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 벨기에 연방 재무부가 사이버 공격으로 약 60만 명의 이름과 우편번호가 유출됐다고 밝혔습니다. [보도]
- 이 가운데 2만 7천 명은 2020년 파일이 함께 유출돼 주소와 계좌번호까지 노출됐습니다. [보도]
- 공격은 탐지 뒤 차단했고 당사자에게 개별 통지합니다. [보도]

## 2. 공격 기법

- 공격자는 이미 갖고 있던 이름·국가등록번호를 넣어 연결된 이름과 우편번호를 받아냈습니다. [보도] ([TaxLive, Gegevens van 600.000 Belgen op straat na hack bij fiscus (2026.12)](https://www.taxlive.nl/nl/documenten/nieuws/gegevens-van-600000-belgen-op-straat-na-hack-bij-fiscus/))
- 조회 화면에서 대량 요청을 막지 못한 것으로 보입니다. [추정] ([TaxLive, Gegevens van 600.000 Belgen op straat na hack bij fiscus (2026.12)](https://www.taxlive.nl/nl/documenten/nieuws/gegevens-van-600000-belgen-op-straat-na-hack-bij-fiscus/))
- 찾아본 곳: TaxLive.

## 3. 재발 방지 점검 포인트

- **대량 조회 차단:** 조회 화면·API에 계정별 호출 한도와 순차 조회 탐지를 걸어 자동 수집을 막습니다.
- **오래된 데이터 삭제:** 탈퇴·계약 종료 고객 자료는 보유 기한을 정해 자동으로 지웁니다.
- **공공 등록부 접근 관리:** 제휴 기관 인증서와 계정으로 하는 조회도 건수 한도와 이용 목적 확인을 둡니다.

## 참고 자료

- TaxLive, Gegevens van 600.000 Belgen op straat na hack bij fiscus (2026.12.21): https://www.taxlive.nl/nl/documenten/nieuws/gegevens-van-600000-belgen-op-straat-na-hack-bij-fiscus/
- DH, Le SPF Finances victime d'une cyberattaque (2026.12.18): https://www.dhnet.be/dernieres-depeches/2026/12/18/le-spf-finances-victime-dune-cyberattaque-3PQO6GI2A5H5FODECHTESSC4Q4/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
