# [사고 기록] Norad 보조금 신청 포털 (노르웨이)

> 한 줄 요약: 사용자 2만여 명(1.25만 조직) 영향, 3곳 신청서 노출. 사용자 계정 몇 개 탈취로 신청 포털 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1103-NORAD-GRANT-PORTAL |
| 대상 | Norad 보조금 신청 포털 (노르웨이) |
| 구분 | 해외 |
| 발생일 | 미공개 (10.30 탐지) |
| 공개일 | 11.3 |
| 유형 | 정보 유출 |
| 피해 | 사용자 2만여 명(1.25만 조직) 영향, 3곳 신청서 노출 |
| 원인 | 사용자 계정 몇 개 탈취로 신청 포털 접근 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 노르웨이 개발협력청(Norad)이 외교부와 함께 쓰는 보조금 신청 포털 침해를 공개했습니다 [공식].
- 사용자 2만여 명(1만 2,500개 조직)이 영향권에 있고, 최소 3개 조직의 신청서와 첨부 자료가 노출됐습니다 [보도].

## 2. 공격 기법

- 공격자는 사용자 계정 몇 개를 탈취해 신청 포털에 들어왔습니다. [공식] ([BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11)](https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310))
- 10월 30일 탐지했고, 피해자는 대부분 노르웨이 밖 신청 기관입니다. [보도] ([BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11)](https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310))
- 노르웨이 국가보안청(NSM)은 최근 다른 공격과 비슷한 특징이 있다고 했지만 배후는 밝히지 않았습니다. [보도] ([BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11)](https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310))

## 3. 재발 방지 점검 포인트

- **포털 계정:** 외부 신청자 계정에도 MFA를 걸고 탈취 계정 로그인을 막습니다.
- **조회 범위:** 한 계정이 다른 조직 신청서를 볼 수 없는지 권한을 점검합니다.
- **이상 접속:** 새 지역·새 단말 로그인 뒤 대량 열람을 경보로 묶습니다.

## 참고 자료

- BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11.5): https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
