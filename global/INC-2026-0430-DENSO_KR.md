# [사고 기록] 덴소 (이탈리아·모로코 그룹사, 일본)

> 한 줄 요약: 이탈리아·모로코 그룹사 망에 불법 접근, 정보 유출 가능성. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0430-DENSO |
| 대상 | 덴소 (이탈리아·모로코 그룹사, 일본) |
| 구분 | 해외 |
| 발생일 | 3.28 |
| 공개일 | 4.30 |
| 유형 | 정보 유출 |
| 피해 | 그룹사 네트워크 침해, 내부·거래처 정보 유출 가능성 |
| 원인 | 제3자 불법 접근, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 일본 자동차 부품사 덴소가 이탈리아·모로코 그룹사 네트워크에 제3자가 불법 접근했다고 공지했습니다 [공식]. 생산·납품에 큰 영향은 확인되지 않았고, Qilin이 공격을 주장했습니다 [주장].

## 2. 공격 기법

- 3월 28일 무단 접근을 인지해 대응 조직을 꾸리고 외부 전문가와 차단·조사에 나섰습니다. [공식] ([DENSO, Notice of Unauthorized Access to Group Company (2026.4.30)](https://www.denso.com/global/en/news/newsroom/2026/20260430-g01/))
- 덴소 관련 정보와 거래처 정보 일부가 빠져나갔을 가능성을 배제할 수 없다고 밝혔습니다. [공식] ([DENSO, Notice of Unauthorized Access to Group Company (2026.4.30)](https://www.denso.com/global/en/news/newsroom/2026/20260430-g01/))
- Qilin 랜섬웨어 그룹이 공격을 주장했습니다. [주장] ([BlackFog, The State of Ransomware: April 2026 (2026.4 정리)](https://blackfog.com/the-state-of-ransomware-april-2026))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: 덴소 공지, BlackFog 4월 랜섬웨어 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 해외 그룹사의 외부 노출 장비와 원격접속 계정부터 점검합니다.
- **피해 줄이기:** 해외 법인 망과 본사·생산망 사이 접근을 최소화합니다.

## 참고 자료

- DENSO, Notice of Unauthorized Access to Group Company (2026.4.30): https://www.denso.com/global/en/news/newsroom/2026/20260430-g01/
- BlackFog, The State of Ransomware: April 2026 (2026.4 정리): https://blackfog.com/the-state-of-ransomware-april-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
