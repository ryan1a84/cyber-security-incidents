# [사고 기록] DoorDash (배달 플랫폼, 미국)

> 한 줄 요약: 이름·이메일·전화·배달 주소, 배달원 일부 정보. AI 자동화 도구로 시스템 취약점 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1203-DOORDASH |
| 대상 | DoorDash (배달 플랫폼, 미국) |
| 구분 | 해외 |
| 발생일 | 10.22~11.25 탐색 |
| 공개일 | 12.3 |
| 유형 | 정보 유출 |
| 피해 | 이름·이메일·전화·배달 주소, 배달원 일부 정보 |
| 원인 | AI 자동화 도구로 시스템 취약점 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 배달 플랫폼 DoorDash가 AI 자동화 도구를 쓴 공격으로 사용자 정보가 유출됐다고 알렸습니다 [공식].
- 회사는 피해 인원을 밝히지 않았지만 HIBP가 고유 이메일 2.74억 개를 받아 진짜 데이터로 확인했다는 보도가 나왔습니다 [보도].

## 2. 공격 기법

- 공격자가 자동화된 AI 도구로 취약점을 악용해 회사 시스템에 접근했다고 사고 FAQ에서 밝혔습니다. 취약점 종류는 미공개입니다. [공식] ([BleepingComputer, DoorDash discloses data breach caused by AI-powered cyberattack (2026.12)](https://www.bleepingcomputer.com/news/security/doordash-discloses-data-breach-caused-by-ai-powered-cyberattack/))
- 10월 22일~11월 25일 취약점 탐색이 있었고, 최초 접근 시점과 체류 기간은 공개하지 않았습니다. [공식] ([BleepingComputer, DoorDash discloses data breach caused by AI-powered cyberattack (2026.12)](https://www.bleepingcomputer.com/news/security/doordash-discloses-data-breach-caused-by-ai-powered-cyberattack/))
- 노출 정보는 대부분 이름·이메일·전화번호·배달 주소이고, 일부 배달원(Dasher)은 배달 건수·첫 배달일·추천 보너스 금액까지 나갔습니다. 비밀번호·카드·계좌 전체 번호는 빠졌습니다. [공식] ([BleepingComputer, DoorDash discloses data breach caused by AI-powered cyberattack (2026.12)](https://www.bleepingcomputer.com/news/security/doordash-discloses-data-breach-caused-by-ai-powered-cyberattack/))
- 12월 4일 The Cabal이 범행을 주장하며 샘플 690만 행을 올렸고, HIBP가 고유 이메일 2.74억 개를 확인했다고 보도됐습니다. [보도] ([Privacy Guides, Data Breach Roundup (Dec 4 - 10, 2026) (2026.12)](https://privacyguides.org/news/2026/12/11/data-breach-roundup-dec-4-10-2026))

## 3. 재발 방지 점검 포인트

- **AI 자동 탐색:** 외부 노출 서비스의 대량 탐색 트래픽을 레이트 리밋·WAF로 걸러내고 탐색 패턴을 탐지 룰로 만듭니다. (추정 경로 기준)
- **취약점 관리:** 외부 노출 자산을 상시 스캔해 공격자보다 먼저 취약점을 찾아 고칩니다. (추정 경로 기준)
- **연락처 대량 반출:** 고객·배달원 연락처 DB의 대량 조회·반출을 탐지합니다.

## 참고 자료

- BleepingComputer, DoorDash discloses data breach caused by AI-powered cyberattack (2026.12.3): https://www.bleepingcomputer.com/news/security/doordash-discloses-data-breach-caused-by-ai-powered-cyberattack/
- Privacy Guides, Data Breach Roundup (Dec 4 - 10, 2026) (2026.12.11): https://privacyguides.org/news/2026/12/11/data-breach-roundup-dec-4-10-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
