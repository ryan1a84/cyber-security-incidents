# [사고 기록] 타타 일렉트로닉스 (인도)

> 한 줄 요약: 일부 시스템 침해 확인, World Leaks가 630GB 공개 주장. 애플·테슬라 협력사, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0623-TATA-ELECTRONICS |
| 대상 | 타타 일렉트로닉스 (인도) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 6.23 |
| 유형 | 정보 유출 |
| 피해 | 일부 시스템 침해, 630GB 공개 주장 |
| 원인 | 침투 경로 미공개, 금전 요구 정황 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 애플 아이폰과 테슬라 부품을 만드는 인도 타타 일렉트로닉스가 일부 시스템 침해를 확인했습니다 [공식].
- World Leaks는 20만 개 넘는 파일, 630GB를 다크웹에 올렸다고 주장했고 로이터는 진위를 확인하지 못했습니다 [주장].
- 회사는 사업 운영에는 영향이 없다고 했습니다. 고객사 설계 자료가 협력사에서 새는 구조라 공급망 쪽 파급이 큽니다 [추정].

## 2. 공격 기법

- 타타 일렉트로닉스는 "몇 주 전 일부 시스템에서 사이버 보안 사고를 확인했고 즉시 대응 절차를 가동했다"고 밝혔습니다. [공식] ([Insurance Journal(Reuters), India's Tata Electronics hit by cyber breach claiming to expose Apple, Tesla IP secrets (2026.6)](https://www.insurancejournal.com/news/international/2026/06/23/874942.htm))
- 연구자 한 명은 데이터가 적어도 6월 10일부터 다크웹에서 내려받을 수 있었다고 했습니다. [보도] ([Insurance Journal(Reuters), India's Tata Electronics hit by cyber breach claiming to expose Apple, Tesla IP secrets (2026.6)](https://www.insurancejournal.com/news/international/2026/06/23/874942.htm))
- 소식통은 몸값 요구가 있었다고 했지만 회사는 답하지 않았습니다. [보도] ([Insurance Journal(Reuters), India's Tata Electronics hit by cyber breach claiming to expose Apple, Tesla IP secrets (2026.6)](https://www.insurancejournal.com/news/international/2026/06/23/874942.htm))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: Reuters(Insurance Journal 전재), CNBC(열람 실패), cm-alliance 6월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 고객사 설계 자료가 모이는 파일 서버·PLM의 외부 접근 경로와 계정을 먼저 점검합니다.
- **대량 반출 탐지:** 수백 GB 단위 외부 전송을 DLP·방화벽에서 따로 경보로 겁니다.

## 참고 자료

- Insurance Journal(Reuters), India's Tata Electronics hit by cyber breach claiming to expose Apple, Tesla IP secrets (2026.6.23): https://www.insurancejournal.com/news/international/2026/06/23/874942.htm

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
