# [사고 기록] Hargreaves Lansdown (영국)

> 한 줄 요약: 고객 이름·생년월일·NI 번호·잔고 유출, 220만 고객에 안내. 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1209-HARGREAVES-LANSDOWN |
| 대상 | Hargreaves Lansdown (영국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.9 |
| 유형 | 정보 유출 |
| 피해 | 고객 이름·생년월일·NI 번호·잔고 유출, 220만 고객에 안내 |
| 원인 | 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 영국 투자 플랫폼 Hargreaves Lansdown이 제3자가 일부 고객 데이터를 가져갔다고 220만 고객에게 알렸습니다 [공식].
- 실제 피해 인원은 밝히지 않았습니다 [보도]. 고객 자금과 투자는 안전하다고 했습니다 [공식].

## 2. 공격 기법

- 유출 항목은 이름, 생년월일, 국민보험(NI) 번호, 연락처, 계좌 잔고입니다. [공식] ([Yahoo Finance UK, Hargreaves Lansdown cyber attack sees 'some client data obtained' (2026.12)](https://uk.finance.yahoo.com/news/hargreaves-lansdown-cyber-attack-sees-160500883.html))
- 은행 계좌, 신분증 사본, 비밀번호·보안번호는 빠져나가지 않았다고 했습니다. [공식] ([Yahoo Finance UK, Hargreaves Lansdown cyber attack sees 'some client data obtained' (2026.12)](https://uk.finance.yahoo.com/news/hargreaves-lansdown-cyber-attack-sees-160500883.html))
- 침투 방법·취약점 종류는 미공개입니다. 찾아본 곳: Yahoo Finance UK, SC Media, 보안 매체 검색. [보도] ([SC Media, Hargreaves Lansdown discloses data breach affecting customer information (2026.12)](https://www.scworld.com/brief/hargreaves-lansdown-discloses-data-breach-affecting-customer-information))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** NI 번호·잔고를 함께 조회할 수 있는 내부 시스템과 계정 권한부터 점검합니다.
- **2차 피해:** 유출 정보를 쓴 사칭 연락에 대비해 고객 안내와 출금 확인 절차를 강화합니다.

## 참고 자료

- Yahoo Finance UK, Hargreaves Lansdown cyber attack sees 'some client data obtained' (2026.12.9): https://uk.finance.yahoo.com/news/hargreaves-lansdown-cyber-attack-sees-160500883.html
- SC Media, Hargreaves Lansdown discloses data breach affecting customer information (2026.12.10): https://www.scworld.com/brief/hargreaves-lansdown-discloses-data-breach-affecting-customer-information

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
