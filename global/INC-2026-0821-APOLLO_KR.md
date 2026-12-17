# [사고 기록] 아폴로 글로벌 매니지먼트 (사모펀드, 미국)

> 한 줄 요약: 이름·생년월일·주소·SSN 유출(인원 미공개). 사회공학으로 클라우드 플랫폼 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0821-APOLLO |
| 대상 | 아폴로 글로벌 매니지먼트 (사모펀드, 미국) |
| 구분 | 해외 |
| 발생일 | 7.6~7.10 |
| 공개일 | 8.21 |
| 유형 | 정보 유출 |
| 피해 | 이름·생년월일·주소·SSN 유출(인원 미공개) |
| 원인 | 사회공학으로 클라우드 플랫폼 접근 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 운용자산 약 1조 달러 규모 아폴로가 캘리포니아 법무장관 신고에서 '사회공학 사고'로 일부 클라우드 플랫폼이 뚫려 SSN 등이 유출됐다고 밝혔습니다 [공식]. 같은 시기 금융사를 노린 보이스피싱(vishing) 캠페인(UNC6671)이 이어졌습니다 [보도].

## 2. 공격 기법

- 7월 6일~10일 '일부 클라우드 플랫폼'에 무단 접근이 있었고, 8월 12일 유출 데이터 범위를 확정했습니다. [공식] ([The Register, $1T investment giant Apollo breached after social engineering attack (2026.08)](https://www.theregister.com/cyber-crime/2026/08/24/1t-investment-giant-apollo-breached-after-social-engineering-attack/5291609))
- 유출 항목은 이름·생년월일·연락처·집 주소·SSN이며 피해 인원은 밝히지 않았습니다. [공식] ([TechCrunch, Private equity firm Apollo confirms data breach amid hacking wave targeting financial giants (2026.08)](https://techcrunch.com/2026/08/21/private-equity-firm-apollo-confirms-data-breach-amid-hacking-wave-targeting-financial-giants/))
- 구글이 추적하는 UNC6671은 헬프데스크를 사칭해 직원에게 전화하고 가짜 로그인 페이지로 비밀번호·MFA 코드를 입력하게 하며, 로이터는 아폴로도 표적이었다고 보도했습니다. [보도] ([TechCrunch, Private equity firm Apollo confirms data breach amid hacking wave targeting financial giants (2026.08)](https://techcrunch.com/2026/08/21/private-equity-firm-apollo-confirms-data-breach-amid-hacking-wave-targeting-financial-giants/))
- 아폴로는 공격 그룹을 특정하지 않았습니다. [보도] ([The Register, $1T investment giant Apollo breached after social engineering attack (2026.08)](https://www.theregister.com/cyber-crime/2026/08/24/1t-investment-giant-apollo-breached-after-social-engineering-attack/5291609))

## 3. 재발 방지 점검 포인트

- **헬프데스크·MFA:** 전화 요청에 의한 MFA 재등록·비밀번호 초기화는 별도 채널로 본인 확인하고, 피싱 저항형 MFA(FIDO2)로 바꿉니다.
- **SaaS 세션:** 새 기기·새 위치에서의 SSO 로그인 직후 대량 내보내기를 탐지합니다.
- **피해 줄이기:** 클라우드 HR·인사 데이터의 SSN 필드 조회 권한을 최소화합니다.

## 참고 자료

- TechCrunch, Private equity firm Apollo confirms data breach amid hacking wave targeting financial giants (2026.08.21): https://techcrunch.com/2026/08/21/private-equity-firm-apollo-confirms-data-breach-amid-hacking-wave-targeting-financial-giants/
- The Register, $1T investment giant Apollo breached after social engineering attack (2026.08.24): https://www.theregister.com/cyber-crime/2026/08/24/1t-investment-giant-apollo-breached-after-social-engineering-attack/5291609

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
