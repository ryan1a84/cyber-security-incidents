# [사고 기록] 프랑스 국민의회 (홈페이지·총선 사이트, 프랑스)

> 한 줄 요약: 홈페이지 2곳 첫 화면 변조, 사이트 중단, 유출은 미확인. 외부인이 홈페이지 첫 화면 교체, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1230-FRANCE-ASSEMBLEE |
| 대상 | 프랑스 국민의회 (홈페이지·총선 사이트, 프랑스) |
| 구분 | 해외 |
| 발생일 | 12.29 |
| 공개일 | 12.30 |
| 유형 | 웹 변조 |
| 피해 | 홈페이지 2곳 첫 화면 변조, 사이트 중단, 유출은 미확인 |
| 원인 | 외부인이 홈페이지 첫 화면 교체, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-31 |

## 1. 사건 개요

- 12.29 밤~12.30: assemblee-nationale.fr과 elections-legislatives.fr 첫 화면이 '0xRuby' 서명이 든 검은 화면으로 바뀌었습니다. [보도]
- 오전 8시께 점검 화면으로 바꿨습니다. 파리 검찰 사이버 부서가 수사합니다. [보도]
- 같은 인물이 재정총국 지적도 자료 8,100만 건을 빼냈다고 주장합니다. 별건 기록 INC-2026-1228-FRANCE-CADASTRE. [주장]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. 자료 유출 보도가 있으나 의회는 확인하지 않았습니다. [보도] ([LCP, 국민의회 홈페이지 공격 수사 착수 (2026.12.30)](https://lcp.fr/actualites/le-site-internet-de-l-assemblee-nationale-victime-d-une-cyberattaque-une-enquete-a-ete))
- 찾아본 곳: LCP, Ouest-France.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 같은 관리 체계를 쓰는 사이트를 함께 점검합니다. 이번에는 두 곳이 같이 뚫렸습니다.
- **변조 감시:** 첫 화면 해시를 밖에서 5분마다 확인합니다.

## 참고 자료

- LCP, 국민의회 홈페이지 공격 수사 착수 (2026.12.30): https://lcp.fr/actualites/le-site-internet-de-l-assemblee-nationale-victime-d-une-cyberattaque-une-enquete-a-ete
- Ouest-France, 국민의회 홈페이지 차단 (2026.12.30): https://www.ouest-france.fr/politique/institutions/assemblee-nationale/le-site-internet-de-lassemblee-nationale-debranche-apres-une-cyberattaque-15893060-0456-11f2-a857-f1736a6d7287

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
