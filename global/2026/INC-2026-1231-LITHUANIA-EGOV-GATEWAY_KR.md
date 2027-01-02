# [사고 기록] 리투아니아 전자정부 게이트웨이 VIISP (디지털솔루션청, 리투아니아)

> 한 줄 요약: 개인·법인 290만 건, 이름·생년월일·개인식별번호, 일부 계좌·연락처. 지질조사국 망을 뚫고 기관 간 연계로 침입.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1231-LITHUANIA-EGOV-GATEWAY |
| 대상 | 리투아니아 전자정부 게이트웨이 VIISP (디지털솔루션청, 리투아니아) |
| 구분 | 해외 |
| 발생일 | 12.31 |
| 공개일 | 12.31 |
| 유형 | 정보 유출 |
| 피해 | 개인·법인 290만 건, 이름·생년월일·개인식별번호, 일부 계좌·연락처 |
| 원인 | 지질조사국 망을 뚫고 기관 간 연계로 침입 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-02 |

## 1. 사건 개요

- 12.31: 30분 안팎의 공격으로 자료가 나갔습니다. 당일 밤 침입을 공개했습니다. [보도]
- 2027.1.1: 290만 건 유출을 확인했습니다. 비밀번호는 포함되지 않습니다. [보도]
- 이민 정보 시스템에도 대량 조회가 들어와 일부 외국인 식별번호가 노출됐을 수 있습니다. [보도]
- 이틀 전 사회보험기금 사고(INC-2026-1231-LITHUANIA-SODRA)와의 관련성은 발표되지 않았습니다. [보도]

## 2. 공격 기법

- 공격자는 지질조사국 망에 먼저 들어간 뒤 기존 자료 연계 통로로 게이트웨이에 닿았습니다. [보도] ([BreachNews, Lithuania Confirms Hackers Stole Data on 2.9 Million E-Government Users (2027.1.1)](https://breachnews.com/breaches/lithuania-e-government-data-breach/))
- 명령이 빠르게 만들어지고 실행돼 당국은 AI 도구 사용을 의심합니다. 첫 취약점은 미공개입니다. [보도] ([HOL, Lithuania e-government gateway breach (2027.1.1)](https://hol.org/blog/lithuania-viisp-gateway-breach))
- 찾아본 곳: BreachNews, HOL, GSC Flashpoint.

## 3. 재발 방지 점검 포인트

- **기관 연계:** 연계 기관마다 조회할 수 있는 항목과 시간당 건수를 정하고 넘으면 끊습니다.
- **작은 기관:** 보안이 약한 연계 기관을 전체 시스템의 입구로 보고 같은 기준으로 점검합니다.

## 참고 자료

- BreachNews, Lithuania Confirms Hackers Stole Data on 2.9 Million E-Government Users (2027.1.1): https://breachnews.com/breaches/lithuania-e-government-data-breach/
- HOL, Lithuania e-government gateway breach (2027.1.1): https://hol.org/blog/lithuania-viisp-gateway-breach
- GSC Flashpoint, Lithuania E-Government Gateway Hacked (2027.1.1): https://www.gscentre.eu/post/flashpoint-lithuania-egov-gateway-breach-2026-12-31

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
