# [사고 기록] Bits of Gold (가상자산 중개, 이스라엘)

> 한 줄 요약: 고객 약 20만 명 신분증번호·계좌 정보 유출. 외부 데이터 분석 서비스 침해.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0816-BITS-OF-GOLD |
| 대상 | Bits of Gold (가상자산 중개, 이스라엘) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 8.16 |
| 유형 | 정보 유출 |
| 피해 | 고객 약 20만 명 신분증번호·계좌 정보 유출 |
| 원인 | 외부 데이터 분석 서비스 침해 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 이스라엘 최대 가상자산 중개사 Bits of Gold가 외부 데이터 분석 서비스 침해로 고객 약 20만 명의 정보가 노출됐다고 밝혔습니다 [공식]. 자산·개인키는 영향이 없다고 했습니다.

## 2. 공격 기법

- 공격자가 회사가 쓰는 외부(제3자) 데이터 분석 네트워크에 무단 접근했고, 회사는 접근을 막고 해당 시스템을 데이터 원천과 끊었습니다. [공식] ([CoinDesk, Israel's largest crypto broker Bits of Gold hit by data breach affecting 200,000 customers (2026.08)](https://www.coindesk.com/tech/2026/08/17/israel-s-largest-crypto-broker-bits-of-gold-hit-by-data-breach-affecting-200-000-customers))
- 노출 항목은 이름·주민등록번호급 신분증번호·이메일·전화·IP·은행 계좌·공개 지갑 주소이며, 신분증 사본·비밀번호·개인키는 빠졌다고 했습니다. [공식] ([CoinDesk, Israel's largest crypto broker Bits of Gold hit by data breach affecting 200,000 customers (2026.08)](https://www.coindesk.com/tech/2026/08/17/israel-s-largest-crypto-broker-bits-of-gold-hit-by-data-breach-affecting-200-000-customers))
- 회사는 초기 조사상 다른 회사들도 함께 당한 더 큰 국제 사고의 일부로 보인다고 밝혔습니다. [공식] ([CoinDesk, Israel's largest crypto broker Bits of Gold hit by data breach affecting 200,000 customers (2026.08)](https://www.coindesk.com/tech/2026/08/17/israel-s-largest-crypto-broker-bits-of-gold-hit-by-data-breach-affecting-200-000-customers))
- 분석 서비스 업체 이름과 그 업체가 뚫린 방법은 밝히지 않았습니다. [보도] ([CoinDesk, Israel's largest crypto broker Bits of Gold hit by data breach affecting 200,000 customers (2026.08)](https://www.coindesk.com/tech/2026/08/17/israel-s-largest-crypto-broker-bits-of-gold-hit-by-data-breach-affecting-200-000-customers))

## 3. 재발 방지 점검 포인트

- **분석 서비스 연동:** 외부 분석 도구로 보내는 고객 데이터에서 신분증번호·계좌는 빼거나 가명 처리합니다.
- **위탁사 접근:** 분석 업체 계정·토큰의 접근 범위와 조회량을 모니터링하고, 이상 시 바로 연동을 끊는 절차를 둡니다.
- **피해 줄이기:** 유출 고객 대상 피싱·사칭 공지를 먼저 냅니다.

## 참고 자료

- CoinDesk, Israel's largest crypto broker Bits of Gold hit by data breach affecting 200,000 customers (2026.08.17): https://www.coindesk.com/tech/2026/08/17/israel-s-largest-crypto-broker-bits-of-gold-hit-by-data-breach-affecting-200-000-customers

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
