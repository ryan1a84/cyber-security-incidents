# [사고 기록] Woolworths (유통, 호주)

> 한 줄 요약: 고객 약 1,400만 명분 DB 접근(실제 규모 확인 중). 고객 DB 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1204-WOOLWORTHS |
| 대상 | Woolworths (유통, 호주) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.4 |
| 유형 | 정보 유출 |
| 피해 | 고객 약 1,400만 명분 DB 접근(실제 규모 확인 중) |
| 원인 | 고객 DB 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 12월 4일(금) 고객 DB 무단 접근을 공개했습니다. 이 DB엔 호주 고객 약 1,400만 명 정보가 있고 실제 피해 인원은 확인 중입니다 [공식].
- 이름·생년월일·주소·이메일·전화번호·Everyday Rewards 카드번호가 들어 있고 카드·계좌·비밀번호·신분증은 아니라고 했습니다 [공식].
- 포인트 보호를 위해 Everyday Rewards 앱·웹을 내리고 해당 DB를 오프라인으로 돌렸습니다. 매장·온라인 판매는 정상이었습니다 [보도].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([BankInfoSecurity, Woolworths Hack Puts 14 Million Customer Records at Risk (2026.12.4)](https://www.bankinfosecurity.com/woolworths-hack-puts-14-million-customer-records-at-risk-a-33612))
- 공식 발표 이틀 전부터 Everyday Rewards 앱 장애를 겪었다는 이용자 글이 있었습니다. [보도] ([BankInfoSecurity, Woolworths Hack Puts 14 Million Customer Records at Risk (2026.12.4)](https://www.bankinfosecurity.com/woolworths-hack-puts-14-million-customer-records-at-risk-a-33612))
- 공격자는 특정되지 않았습니다. [보도] ([BankInfoSecurity, Woolworths Hack Puts 14 Million Customer Records at Risk (2026.12.4)](https://www.bankinfosecurity.com/woolworths-hack-puts-14-million-customer-records-at-risk-a-33612))
- 찾아본 곳: Woolworths 발표를 다룬 BankInfoSecurity 보도.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 회원 DB에 붙는 앱·API와 내부 계정의 접근 기록부터 점검합니다.
- **포인트 계정:** 대량 조회·포인트 이동을 잡는 이상 탐지를 둡니다.

## 참고 자료

- BankInfoSecurity, Woolworths Hack Puts 14 Million Customer Records at Risk (2026.12.4): https://www.bankinfosecurity.com/woolworths-hack-puts-14-million-customer-records-at-risk-a-33612

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
