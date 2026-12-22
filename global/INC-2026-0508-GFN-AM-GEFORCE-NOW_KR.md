# [사고 기록] GFN.am (지포스 나우 아르메니아 운영사, 아르메니아)

> 한 줄 요약: 클라우드 게임 지포스 나우 아르메니아 회원 정보 유출. 제휴 운영사 침해.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0508-GFN-AM-GEFORCE-NOW |
| 대상 | GFN.am (지포스 나우 아르메니아 운영사, 아르메니아) |
| 구분 | 해외 게임사 |
| 발생일 | 3.20~3.26 |
| 공개일 | 5.8 |
| 유형 | - |
| 피해 | 이름·이메일·전화번호·생년월일, 규모 미공개 |
| 원인 | 지역 제휴 운영사 인프라 침해 |
| 피해 규모 | - |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 클라우드 게임 지포스 나우(GeForce NOW): 엔비디아는 자사 서비스 영향은 없고 아르메니아 제휴 운영사(GFN.am) 시스템에 한정된 사고라고 밝혔습니다 [공식]. 침투 방법은 공개되지 않았습니다.

## 2. 공격 기법

- GFN.am은 3월 20~26일 보안 사고가 있었다고 확인했고, 3월 9일 이후 가입자는 영향이 없다고 했습니다. [공식] ([BleepingComputer, NVIDIA confirms GeForce NOW data breach affecting Armenian users (2026.05.08)](https://www.bleepingcomputer.com/news/security/nvidia-confirms-geforce-now-data-breach-affecting-armenian-users/))
- 유출 항목은 이름(구글 계정 가입자), 이메일, 전화번호(통신사 가입자), 생년월일, 사용자명이며 비밀번호는 빠졌습니다. [공식] ([BleepingComputer, NVIDIA confirms GeForce NOW data breach affecting Armenian users (2026.05.08)](https://www.bleepingcomputer.com/news/security/nvidia-confirms-geforce-now-data-breach-affecting-armenian-users/))
- 엔비디아는 자사 운영 서비스 영향은 없고 GeForce NOW 얼라이언스 제휴사 시스템 문제라고 했습니다. [공식] ([BleepingComputer, NVIDIA confirms GeForce NOW data breach affecting Armenian users (2026.05.08)](https://www.bleepingcomputer.com/news/security/nvidia-confirms-geforce-now-data-breach-affecting-armenian-users/))
- 해킹 포럼에서 ShinyHunters 이름으로 '수백만 건'을 10만 달러에 판다는 글이 올라왔지만 사칭으로 보입니다. [주장] ([BleepingComputer, NVIDIA confirms GeForce NOW data breach affecting Armenian users (2026.05.08)](https://www.bleepingcomputer.com/news/security/nvidia-confirms-geforce-now-data-breach-affecting-armenian-users/))

## 3. 재발 방지 점검 포인트

- **지역 퍼블리싱·운영 제휴사:** 회원 DB를 가진 해외 운영사의 접근 통제와 침해 통보 기한을 계약으로 점검합니다.
- **회원 정보 최소화:** 제휴사에 넘기는 회원 항목에서 생년월일·전화번호처럼 꼭 필요하지 않은 값을 뺍니다.

## 참고 자료

- BleepingComputer, NVIDIA confirms GeForce NOW data breach affecting Armenian users (2026.05.08): https://www.bleepingcomputer.com/news/security/nvidia-confirms-geforce-now-data-breach-affecting-armenian-users/
- Privacy Guides, Data Breach Roundup (May 8 - 14, 2026) (2026.05.16): https://www.privacyguides.org/news/2026/05/16/data-breach-roundup-may-8-14-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장 게임 표
