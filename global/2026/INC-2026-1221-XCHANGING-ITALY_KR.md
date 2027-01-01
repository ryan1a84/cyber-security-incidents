# [사고 기록] Xchanging Italy (금융사 공용 IT 업체, DXC 자회사, 이탈리아)

> 한 줄 요약: 금융사 약 30곳 고객 이름·세금번호·주소·신분증 정보, 인원 미공개. 규제 보고용 문서 교환 시스템에서 파일 무단 복사.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1221-XCHANGING-ITALY |
| 대상 | Xchanging Italy (금융사 공용 IT 업체, DXC 자회사, 이탈리아) |
| 구분 | 해외 |
| 발생일 | 9.30 |
| 공개일 | 12.21 |
| 유형 | 공급망(위탁사) |
| 피해 | 금융사 약 30곳 고객 이름·세금번호·주소·신분증 정보, 인원 미공개 |
| 원인 | 규제 보고용 문서 교환 시스템에서 파일 무단 복사 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-31 |

## 1. 사건 개요

- 9.30~10.02: 문서 교환 시스템에서 파일이 복사됐습니다. [보도]
- 12.21: 삭소 SIM이 전·현 고객에게 공지했습니다. 계좌와 로그인 정보는 영향이 없습니다. [보도]
- 12.30 로이터: 도이체방크 이탈리아와 유리존도 피해를 봤습니다. 유리존은 펀드 보유 정보가 나갔습니다. 당국과의 협의로 통지가 석 달 가까이 늦었습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. DXC와 도이체방크는 답하지 않았습니다. [보도] ([Reuters(KELO), Cyberattack on IT provider affects dozens of Italian financial firms (2026.12.30)](https://kelo.com/2026/12/30/exclusive-cyberattack-on-it-provider-affects-dozens-of-italian-financial-firms-sources-say/))
- 찾아본 곳: 로이터, 데일리시큐.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 규제 보고 파일은 제출이 끝나면 교환 시스템에서 바로 지웁니다.
- **옛 고객:** 거래가 끝난 고객의 신분증 정보가 위탁사에 남았는지 확인합니다.

## 참고 자료

- Reuters(KELO), Cyberattack on IT provider affects dozens of Italian financial firms (2026.12.30): https://kelo.com/2026/12/30/exclusive-cyberattack-on-it-provider-affects-dozens-of-italian-financial-firms-sources-say/
- 데일리시큐, 이탈리아 금융권 IT 위탁사 해킹 (2026.12.31): https://www.dailysecu.com/news/articleView.html?idxno=210621

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
