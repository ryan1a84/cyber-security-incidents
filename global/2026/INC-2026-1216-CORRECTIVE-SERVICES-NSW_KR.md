# [사고 기록] 뉴사우스웨일스주 교정국 (Just Connect 면회 예약, 호주)

> 한 줄 요약: 전·현 수용자 고유 기록 약 55만 건(사람 수 아님). 면회 예약 시스템 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1216-CORRECTIVE-SERVICES-NSW |
| 대상 | 뉴사우스웨일스주 교정국 (Just Connect 면회 예약, 호주) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.16 |
| 유형 | 정보 유출 |
| 피해 | 전·현 수용자 고유 기록 약 55만 건(사람 수 아님) |
| 원인 | 면회 예약 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 주 정부가 12.16 교정시설 면회 예약 시스템 Just Connect를 통해 전·현 수용자 정보가 무단 접근됐다고 발표했습니다. [공식]
- 고유 기록 약 55만 건이 영향을 받았을 수 있습니다. 한 사람이 번호를 여러 개 가질 수 있어 사람 수는 아닙니다. 면회객·피해자·직원 정보는 포함되지 않았습니다. [공식]
- 주 정부는 중대 사이버 사고로 선포했고, 문제가 된 기능을 끈 채 시스템을 다시 열었습니다. [공식]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([NSW Government, Corrective Services NSW cyber security update (2026.12)](https://www.nsw.gov.au/ministerial-releases/corrective-services-nsw-cyber-security-update))
- 찾아본 곳: NSW Government, The Nightly.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 면회 예약처럼 외부에 열린 화면이 수용자 원장 전체를 조회할 수 없도록 연동 범위를 줄입니다.
- **수용자 번호 조회 제한:** 한 계정이나 IP가 수용자 번호를 연속으로 조회하면 자동으로 막습니다.

## 참고 자료

- NSW Government, Corrective Services NSW cyber security update (2026.12.16): https://www.nsw.gov.au/ministerial-releases/corrective-services-nsw-cyber-security-update
- The Nightly, Listed: every Aussie company targeted by hacks (2026.12): https://thenightly.com.au/australia/listed-every-aussie-company-targeted-by-hacks-c-23282109

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
