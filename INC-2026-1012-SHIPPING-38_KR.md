# [사고 기록] 해운·항만 38개사

> 한 줄 요약: 요구액 약 12억 달러. 해운 소프트웨어 업체 경유 추정.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1012-SHIPPING-38 |
| 대상 | 해운·항만 38개사 |
| 구분 | 국내 |
| 발생일 | 10.12 |
| 공개일 | 10.12 |
| 유형 | 랜섬웨어·협박 |
| 피해 | 요구액 약 12억 달러 |
| 원인 | 해운 소프트웨어 업체 경유 추정 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 (추정) |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 (추정) |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [추정] |
| 기록 기준일 | 2026-12-15 |

## 1. 사건 개요

- 공급사 한 곳의 고객 지원용 데이터 보관소(아카이브)가 털렸다는 분석이 유력 [보도·추정]
- 21곳 이상이 같은 해운 소프트웨어 업체 고객입니다.
- N0n이 주로 쓰는 인포스틸러 감염 기록만으로는 설명되지 않는 기업이 많습니다.
- 업체는 침해를 확인하지 않았습니다.

## 2. 상세 분석 (3.5 랜섬웨어 (제조·해운·의료))

- **LG에너지솔루션:** 확산 차단을 위해 선제적으로 망을 끊으면서 글로벌 생산이 약 87시간 멈췄습니다. 상세는 3.7에 따로 정리했습니다.
- **해운·항만:** N0n이 38개사를 한꺼번에 게시했고, 21곳 이상이 같은 해운 소프트웨어 업체 고객이라 단일 공급사 경유가 유력하게 거론됩니다(미확인). 이 그룹은 인포스틸러로 탈취한 계정으로 침투하는 사례가 많다고 알려졌습니다.
- **의료기관 136곳:** 의료정보시스템 유지보수 업체 한 곳을 통해 고객 병원이 연쇄 감염됐습니다. 원격 유지보수 경로가 그대로 공격 경로가 된 사례입니다.
- 과기정통부는 서비스형 랜섬웨어(RaaS)와 초기 접근 브로커(IAB)가 분업하면서, 탈취 계정·원격 접속 권한을 사서 공격하는 구조가 자리 잡았다고 밝혔습니다.

## 3. 공격 기법

- 의심 공급사는 사이버로지텍이며 표본 파일 85개 중 7개가 그 제품명을 담고 있습니다. [추정] ([Safeguard, n0n Maritime Extortion Claims: 38 Firms (2026.10.24)](https://safeguard.sh/resources/blog/n0n-maritime-extortion-38-companies-cyberlogitec))
- 언급된 제품은 OPUS Terminal·ALLEGRO·OPUS Bulk·CARA·OPUS D&D입니다. [주장] ([Safeguard, n0n Maritime Extortion Claims: 38 Firms (2026.10.24)](https://safeguard.sh/resources/blog/n0n-maritime-extortion-38-companies-cyberlogitec))
- SOCRadar 조사 결과 인포스틸러 로그와 일치하는 계정이 없는 피해사가 많았습니다. [보도] ([SOCRadar, n0n Group Puts Dozens of Global Ports and Shipping on Its Leak Site (2026.10.13)](https://socradar.io/blog/n0n-group-global-ports-shipping-leak/))
- 건당 60MB~2.4GB, 18~774개 파일로 단일 애플리케이션 저장소 규모에 맞습니다. [추정] ([SOCRadar, n0n Group Puts Dozens of Global Ports and Shipping on Its Leak Site (2026.10.13)](https://socradar.io/blog/n0n-group-global-ports-shipping-leak/))
- N0n은 암호화 없이 데이터 탈취 후 협박하며, 협상방 입장료로 10%를 요구합니다. [주장] ([SOCRadar, n0n Group Puts Dozens of Global Ports and Shipping on Its Leak Site (2026.10.13)](https://socradar.io/blog/n0n-group-global-ports-shipping-leak/))
- 사이버로지텍은 고객사 관계만 확인하고 침해 여부는 확인하지 않았습니다. [보도] ([Safeguard(데일리로그 인용), n0n Maritime Extortion Claims (2026.10.24)](https://safeguard.sh/resources/blog/n0n-maritime-extortion-38-companies-cyberlogitec))

## 4. 재발 방지 점검 포인트

- **공급사 지원 자료:** 고객지원용으로 해운 소프트웨어 공급사에 넘긴 데이터를 목록화합니다. (추정 경로 기준)
- **유출 게시:** 협박 그룹 유출 사이트에 자사명이 오르는지 상시 확인합니다.

## 참고 자료

- Cyprus Shipping News, n0n 38개 해운사 (2026.10.20): https://cyprusshippingnews.com/2026/10/20/non-cyber-extortion-incident-involving-38-maritime-companies-likely-traces-back-to-a-single-vendor/
- Safeguard, n0n Maritime Extortion Claims: 38 Firms (2026.10.24): https://safeguard.sh/resources/blog/n0n-maritime-extortion-38-companies-cyberlogitec
- SOCRadar, n0n Group Puts Dozens of Global Ports and Shipping on Its Leak Site (2026.10.13): https://socradar.io/blog/n0n-group-global-ports-shipping-leak/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
