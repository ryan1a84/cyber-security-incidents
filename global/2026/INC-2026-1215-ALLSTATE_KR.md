# [사고 기록] Allstate (손해보험, 미국)

> 한 줄 요약: 11.23부터 전국 고객·대리점 시스템 장애, 유출 여부 조사 중. AI를 쓴 것으로 보이는 공격, 차단 조치로 서비스 중단.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1215-ALLSTATE |
| 대상 | Allstate (손해보험, 미국) |
| 구분 | 해외 |
| 발생일 | 11.18 탐지 |
| 공개일 | 12.15 |
| 유형 | 서비스 중단 |
| 피해 | 11.23부터 전국 고객·대리점 시스템 장애, 유출 여부 조사 중 |
| 원인 | AI를 쓴 것으로 보이는 공격, 차단 조치로 서비스 중단 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 가용성 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- Allstate가 11월 18일 이상 활동을 탐지했고, 11월 23일부터 전국에서 고객 응대·대리점 지원·신규 계약 업무가 멈췄습니다. 회사는 12월 15일 공시에서 사이버 공격이 원인이라고 처음 밝혔습니다. [보도]
- 서비스는 12월 초 상당 부분 복구됐지만 대리점은 이후에도 문제를 호소했습니다. 정보 유출 여부는 밝히지 않았습니다. [보도]

## 2. 공격 기법

- 회사는 AI를 쓴 공격으로 본다고 했지만 AI가 어떤 역할을 했는지는 설명하지 않았습니다. [공식] ([미국 증권거래위원회, Allstate Corp Form 8-K (2026.12)](https://www.sec.gov/Archives/edgar/data/899051/000089905126000166/all-20261215.htm))
- 장애는 공격을 막으려고 시스템을 차단한 조치에서 비롯됐습니다. [공식] ([미국 증권거래위원회, Allstate Corp Form 8-K (2026.12)](https://www.sec.gov/Archives/edgar/data/899051/000089905126000166/all-20261215.htm))
- 침투 방법·취약점 종류는 미공개입니다. [공식] ([미국 증권거래위원회, Allstate Corp Form 8-K (2026.12)](https://www.sec.gov/Archives/edgar/data/899051/000089905126000166/all-20261215.htm))
- 찾아본 곳: Allstate 공시, SecurityWeek, TechCrunch, Help Net Security.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 경로가 공개되지 않았으므로 차단 이후의 업무 지속 계획부터 점검합니다.
- **구역별 차단:** 전체를 내리지 않고도 침해 구간만 끊을 수 있게 견적·결제·메일 시스템을 구역으로 나눕니다.
- **대체 접수 수단:** 핵심 시스템이 몇 주 멈춰도 청구 접수와 결제가 되는 대체 절차를 연습합니다.

## 참고 자료

- 미국 증권거래위원회, Allstate Corp Form 8-K (2026.12.15): https://www.sec.gov/Archives/edgar/data/899051/000089905126000166/all-20261215.htm
- SecurityWeek, Cyberattack Wave Hits US Insurers as MetLife, Athene, Allstate Disclose Incidents (2026.12.16): https://www.securityweek.com/cyberattack-wave-hits-us-insurers-as-metlife-athene-allstate-come-forward/
- TechCrunch, Allstate finally admits massive tech outage was caused by AI-driven cyberattacks (2026.12.15): https://techcrunch.com/2026/12/15/allstate-finally-admits-massive-tech-outage-was-caused-by-ai-driven-cyberattacks/
- Help Net Security, Allstate blames AI-driven cyberattacks for widespread system outages (2026.12.16): https://www.helpnetsecurity.com/2026/12/16/allstate-ai-driven-cyberattacks-outage/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
