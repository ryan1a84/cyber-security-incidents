# [사고 기록] SoFi 홍콩 증권 자회사 (홍콩)

> 한 줄 요약: 증권 자회사 고객 DB 무단 접근. 위탁업체 경유, 업체명·규모 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0608-SOFI-HONG-KONG |
| 대상 | SoFi 홍콩 증권 자회사 (홍콩) |
| 구분 | 해외 |
| 발생일 | 4.30 |
| 공개일 | 6.8 |
| 유형 | 정보 유출 |
| 피해 | 증권 고객 DB 무단 접근, 규모 미공개 |
| 원인 | 위탁업체 경유 DB 접근, 방법 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 핀테크 SoFi의 홍콩 증권 자회사(SoFi Securities (Hong Kong) Limited) 고객 DB에 위탁업체를 거친 무단 접근이 있었습니다 [공식].
- 4월 30일 발견했지만 유출 항목과 피해 고객 수는 6월까지 확정하지 못했습니다 [공식].
- 고객에게 비밀번호 변경·2단계 인증을 권하고, 지원 문의·계정 변경 때 추가 본인 확인을 하겠다고 했습니다 [공식].

## 2. 공격 기법

- SoFi는 "위탁업체 한 곳을 통해" 홍콩 자회사 DB에 무단 접근이 있었다고 고객 메일로 알렸습니다. [공식] ([BleepingComputer, SoFi confirms third-party data breach at Hong Kong subsidiary (2026.6)](https://www.bleepingcomputer.com/news/security/sofi-confirms-third-party-data-breach-at-hong-kong-subsidiary/))
- 위탁업체 이름, 유출 항목, 피해 고객 수는 밝히지 않았습니다. [보도] ([BleepingComputer, SoFi confirms third-party data breach at Hong Kong subsidiary (2026.6)](https://www.bleepingcomputer.com/news/security/sofi-confirms-third-party-data-breach-at-hong-kong-subsidiary/))
- 위탁업체 쪽 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: BleepingComputer, SC Media 요약 검색 결과.

## 3. 재발 방지 점검 포인트

- **위탁업체 DB 접근:** 위탁업체가 고객 DB에 붙는 계정·경로를 목록으로 관리하고, 업무 시간·IP로 묶습니다.
- **탐지에서 통지까지:** 발견(4.30)에서 고객 통지까지 한 달 넘게 걸렸습니다. 위탁 계약에 영향 범위 확정 기한을 넣습니다.
- **계정 탈취 대비:** 유출 뒤 계좌 변경·출금 요청에 추가 본인 확인을 바로 겁니다.

## 참고 자료

- BleepingComputer, SoFi confirms third-party data breach at Hong Kong subsidiary (2026.6.8): https://www.bleepingcomputer.com/news/security/sofi-confirms-third-party-data-breach-at-hong-kong-subsidiary/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
