# [사고 기록] Radware (Cloud WAF 관리 API, 이스라엘)

> 한 줄 요약: 고객 연락처, 일부 고객 로그 전송용 클라우드 키. 인증 없이 인터넷에 열린 내부 Cloud WAF 관리 API.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1124-RADWARE-CLOUD-WAF |
| 대상 | Radware (Cloud WAF 관리 API, 이스라엘) |
| 구분 | 해외 |
| 발생일 | 11.19 |
| 공개일 | 11.24 |
| 유형 | 정보 유출 |
| 피해 | 고객 연락처, 일부 고객 로그 전송용 클라우드 키 |
| 원인 | 인증 없이 인터넷에 열린 내부 Cloud WAF 관리 API |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 보안 업체 Radware가 내부 Cloud WAF 관리 API 무단 접근을 고객에게 알렸습니다 [공식].
- 고객 연락처와, 일부 AppSec 고객의 로그 전송용 AWS S3 키·Azure Blob 키·SFTP 자격증명이 노출됐습니다 [공식].

## 2. 공격 기법

- 관리 API가 인증 없이 인터넷에서 닿았고, 11월 19일 첫 무단 접근 후 약 10시간 만에 탐지했습니다. [공식] ([BleepingComputer, Radware discloses breach exposing customer cloud access keys (2026.11)](https://www.bleepingcomputer.com/news/security/radware-discloses-breach-exposing-customer-cloud-access-keys/))
- 출발지 IP와 API를 막고 내부 계정 자격증명을 모두 바꿨습니다. [공식] ([BleepingComputer, Radware discloses breach exposing customer cloud access keys (2026.11)](https://www.bleepingcomputer.com/news/security/radware-discloses-breach-exposing-customer-cloud-access-keys/))
- 일부 고객은 낯선 IP가 로그 버킷에 접근했다는 AWS 경보를 받았다고 했습니다. [보도] ([BleepingComputer, Radware discloses breach exposing customer cloud access keys (2026.11)](https://www.bleepingcomputer.com/news/security/radware-discloses-breach-exposing-customer-cloud-access-keys/))

## 3. 재발 방지 점검 포인트

- **관리 API:** 내부 관리 API는 인증과 사내망 제한 없이 외부에 열리지 않게 배포 단계에서 막습니다.
- **고객 키:** 고객 클라우드 키는 쓰기 전용·버킷 한정 권한으로 받고 암호화해 둡니다.
- **고객 통지:** 노출 시 키 교체와 접근 로그 확인 범위를 바로 안내합니다.

## 참고 자료

- BleepingComputer, Radware discloses breach exposing customer cloud access keys (2026.11.24): https://www.bleepingcomputer.com/news/security/radware-discloses-breach-exposing-customer-cloud-access-keys/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
