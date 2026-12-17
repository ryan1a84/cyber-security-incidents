# [사고 기록] 마쓰다 (일본)

> 한 줄 요약: 부품 창고 관리 시스템 취약점 악용, 임직원·협력사 692건. 고객 정보 없음.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0319-MAZDA |
| 대상 | 마쓰다 (일본) |
| 구분 | 해외 |
| 발생일 | 2025.12 |
| 공개일 | 3.19 |
| 유형 | 정보 유출 |
| 피해 | 임직원·협력사 692건 ID·이름·이메일 |
| 원인 | 태국 조달 부품 창고 관리 시스템 취약점 악용 |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 마쓰다가 3월 19일 태국 조달 부품 창고 업무에 쓰던 관리 시스템에 불법 접근 흔적을 발표했습니다 [공식].
- 2025년 12월 중순 외부 불법 접근을 알아챘고, 고객 정보는 그 시스템에 없었습니다 [보도].

## 2. 공격 기법

- 공격자가 창고 관리 시스템의 취약점을 악용했다고 보도됐습니다. 제품명·취약점 번호는 공개되지 않았습니다. [보도] ([ScanNetSecurity, 마쓰다 태국 조달 부품 창고 관리 시스템 취약점 악용 불법 접근 (2026.3)](https://scan.netsecurity.ne.jp/article/2026/03/31/54943.html))
- 유출 항목은 사용자 ID·이름·이메일·회사명·협력사 ID 692건입니다. [보도] ([BleepingComputer, Mazda discloses security breach exposing employee and partner data (2026.3)](https://www.bleepingcomputer.com/news/security/mazda-discloses-security-breach-exposing-employee-and-partner-data/))
- 회사는 현재까지 악성코드 감염이나 랜섬웨어는 확인되지 않았다고 밝혔습니다. [공식] ([BleepingComputer, Mazda discloses security breach exposing employee and partner data (2026.3)](https://www.bleepingcomputer.com/news/security/mazda-discloses-security-breach-exposing-employee-and-partner-data/))

## 3. 재발 방지 점검 포인트

- **해외 거점 시스템:** 해외 조달·물류용 관리 시스템도 본사 자산 목록에 올려 같은 패치 주기로 관리합니다 (추정 경로 기준).
- **외부 노출 점검:** 협력사가 쓰는 웹 시스템의 인터넷 노출 여부와 알려진 취약점을 정기적으로 스캔합니다.

## 참고 자료

- ScanNetSecurity, 마쓰다 태국 조달 부품 창고 관리 시스템 취약점 악용 불법 접근 (2026.3.31): https://scan.netsecurity.ne.jp/article/2026/03/31/54943.html
- BleepingComputer, Mazda discloses security breach exposing employee and partner data (2026.3.23): https://www.bleepingcomputer.com/news/security/mazda-discloses-security-breach-exposing-employee-and-partner-data/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
