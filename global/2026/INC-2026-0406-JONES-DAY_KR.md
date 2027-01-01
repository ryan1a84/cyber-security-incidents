# [사고 기록] Jones Day (로펌, 미국)

> 한 줄 요약: 피싱으로 침투, 고객 약 10곳 관련 과거 파일 유출. 1,300만 달러 요구.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0406-JONES-DAY |
| 대상 | Jones Day (로펌, 미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 4.6 |
| 유형 | 데이터 탈취 협박 |
| 피해 | 고객 약 10곳 관련 과거 파일 일부 유출 |
| 원인 | 피싱 침투 후 Silent Ransom Group 협박 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 대형 로펌 Jones Day가 피싱 공격으로 제한적인 침해가 있었다고 확인했습니다 [보도]. 고객 약 10곳과 관련된 오래된 파일이 빠져나갔고, Silent Ransom Group이 1,300만 달러를 요구했습니다 [보도].

## 2. 공격 기법

- 4월 6일 Jones Day가 피싱 공격에 따른 제한적 침해를 확인했다는 보도가 나왔습니다. [보도] ([BlackFog, The State of Ransomware: April 2026 (2026.4 정리)](https://blackfog.com/the-state-of-ransomware-april-2026))
- 유출 범위는 고객 약 10곳과 관련된 과거 파일 일부로, 공격 그룹은 1,300만 달러를 요구했습니다. [보도] ([BlackFog, The State of Ransomware: April 2026 (2026.4 정리)](https://blackfog.com/the-state-of-ransomware-april-2026))
- 파일 암호화 없이 자료를 빼낸 뒤 협박하는 방식이었습니다. [추정] ([BlackFog, The State of Ransomware: April 2026 (2026.4 정리)](https://blackfog.com/the-state-of-ransomware-april-2026))

## 3. 재발 방지 점검 포인트

- **피싱 대응:** 직원 대상 피싱·콜백 피싱 훈련과 원격접속 도구 설치 차단을 함께 둡니다. (추정 경로 기준)
- **문서 저장소:** 종결 사건 파일은 별도 보관소로 옮겨 접근을 줄이고, 대량 다운로드를 탐지합니다.

## 참고 자료

- BlackFog, The State of Ransomware: April 2026 (2026.4 정리): https://blackfog.com/the-state-of-ransomware-april-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
