# [사고 기록] Fidelity Services Group (민간 보안업체, 남아프리카공화국)

> 한 줄 요약: 남아공 최대 민간 보안업체가 RansomHouse 공격 확인. 협상 결렬 후 내부 자료 공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0807-FIDELITY-SERVICES |
| 대상 | Fidelity Services Group (민간 보안업체, 남아프리카공화국) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 8.7 |
| 유형 | 랜섬웨어 |
| 피해 | 일부 시스템 침해, CEO 문서 등 내부 자료 공개 |
| 원인 | RansomHouse 침투, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Fidelity Services Group은 "일부 시스템"이 사이버 공격을 받았다고 확인하고 정보규제청에 POPIA 22조 신고를 했습니다 [공식].
- 회사는 고객·제3자 정보는 침해되지 않았다고 밝혔습니다 [공식].

## 2. 공격 기법

- RansomHouse는 7월 12일 유출 사이트에 회사를 올렸고, 협상이 안 되자 CEO 개인 문서 등 자료를 공개했습니다. [주장] ([MyBroadband, 남아공 최대 민간 보안업체 침해 (2026.8)](https://mybroadband.co.za/news/security/661700-south-africas-largest-private-security-company-suffers-data-breach.html))
- 외부 분석가는 공개 자료에 현장 근무표·출입 통제 기록·신분증이 섞여 있다고 봤으나 확인되지 않았습니다. [보도] ([MyBroadband, 남아공 최대 민간 보안업체 침해 (2026.8)](https://mybroadband.co.za/news/security/661700-south-africas-largest-private-security-company-suffers-data-breach.html))
- 회사는 대응 절차를 가동해 피해 시스템을 격리하고 외부 전문가를 불렀습니다. [공식] ([MyBroadband, 남아공 최대 민간 보안업체 침해 (2026.8)](https://mybroadband.co.za/news/security/661700-south-africas-largest-private-security-company-suffers-data-breach.html))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: MyBroadband(CEO 입장 인용), cm-alliance 8월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 경비·출입 통제 기록을 다루는 시스템은 외부 접속 장비와 관리자 계정부터 점검합니다.
- **피해 줄이기:** 출입 통제·근무표 같은 물리 보안 자료는 사무용 파일 서버와 분리 보관합니다.

## 참고 자료

- MyBroadband, South Africa's largest private security company suffers data breach (2026.8.7): https://mybroadband.co.za/news/security/661700-south-africas-largest-private-security-company-suffers-data-breach.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
