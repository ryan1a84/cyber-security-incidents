# [사고 기록] 인도네시아 내무부 주민등록청 Dukcapil (주민등록 시스템, 인도네시아)

> 한 줄 요약: 전국 514개 사무소 신분증·가족카드 발급 중단·제한, 유출 징후 없음. 지방 사무소의 낡은 서버 랜섬웨어 감염, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1225-INDONESIA-DUKCAPIL |
| 대상 | 인도네시아 내무부 주민등록청 Dukcapil (주민등록 시스템, 인도네시아) |
| 구분 | 해외 |
| 발생일 | 12.24 |
| 공개일 | 12.25 |
| 유형 | 랜섬웨어 |
| 피해 | 전국 514개 사무소 신분증·가족카드 발급 중단·제한, 유출 징후 없음 |
| 원인 | 지방 사무소의 낡은 서버 랜섬웨어 감염, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 12.24께: 지방 사무소의 낡은 서버와 데이터센터 보조 서버 일부가 감염됐습니다. 감염 징후는 13개 지역에서 나왔습니다. [보도]
- 12.25: 내무부가 확산을 막으려고 전국 사무소의 접속을 막았습니다. [보도]
- 12.29 16시: 514곳 중 489곳이 복구됐습니다. 초기 기록 분석에서 유출 징후는 없었습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([BreachNews, 인도네시아 주민등록 랜섬웨어 (2026.12.29)](https://breachnews.com/cyber-attacks/indonesia-civil-registry-ransomware-id-cards-birth-certificates/))
- 찾아본 곳: BreachNews, Industry.co.id.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 지방 사무소의 지원 끝난 서버를 찾아 중앙망에서 떼어 놓습니다.
- **확산 차단:** 한 지역만 끊어도 나머지가 돌아가게 망을 나눕니다. 이 건은 전국을 함께 막아야 했습니다.

## 참고 자료

- BreachNews, 인도네시아 주민등록 랜섬웨어 (2026.12.29): https://breachnews.com/cyber-attacks/indonesia-civil-registry-ransomware-id-cards-birth-certificates/
- Industry.co.id, Dukcapil 514곳 중 446곳 복구 (2026.12.29): https://www.industry.co.id/read/161390/server-dukcapil-kena-ransomware-446-dari-514-kantor-pulih-data-warga-belum-terindikasi-bocor

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
