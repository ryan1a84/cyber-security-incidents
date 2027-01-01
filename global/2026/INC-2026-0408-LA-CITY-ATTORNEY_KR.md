# [사고 기록] LA 시 검찰청 (LAPD 문서, 미국)

> 한 줄 요약: LAPD 인사·내사·증거 문서 7.7TB 유출. 제3자 도구 무단 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0408-LA-CITY-ATTORNEY |
| 대상 | LA 시 검찰청 (LAPD 문서, 미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 4.8 |
| 유형 | 정보 유출 |
| 피해 | LAPD 문서 7.7TB·33.7만 파일 유출 |
| 원인 | 제3자 도구 무단 접근 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- LA 시 검찰청이 쓰던 제3자 도구가 뚫려 LAPD 경찰관 인사 파일·내사 기록·증거개시 문서가 대량 유출됐습니다 [공식·보도]. 데이터 협박 그룹 World Leaks가 공개했다가 내렸습니다 [보도].

## 2. 공격 기법

- 시 검찰청 대변인은 '제3자 도구'에 무단 접근이 있었다고 밝혔고, 도구 이름은 공개하지 않았습니다. [공식] ([TechCrunch, Hackers steal and leak sensitive LAPD police documents (2026.4.8)](https://techcrunch.com/2026/04/08/hackers-steal-and-leak-sensitive-lapd-police-documents/))
- LAPD는 자체 시스템이 아니라 시 검찰청의 디지털 저장 시스템이 털렸다고 했습니다. [공식] ([TechCrunch, Hackers steal and leak sensitive LAPD police documents (2026.4.8)](https://techcrunch.com/2026/04/08/hackers-steal-and-leak-sensitive-lapd-police-documents/))
- 7.7TB, 33만 7천여 파일이 유출됐고 원본 고소장의 증인 이름·의료 정보가 담겼을 수 있습니다. [보도] ([TechCrunch, Hackers steal and leak sensitive LAPD police documents (2026.4.8)](https://techcrunch.com/2026/04/08/hackers-steal-and-leak-sensitive-lapd-police-documents/))
- World Leaks(Hunters International 후신)가 범행 주체로 지목됐습니다. [보도] ([Privacy Guides, Data Breach Roundup (Apr 3 - 9, 2026) (2026.4.12)](https://www.privacyguides.org/news/2026/04/12/data-breach-roundup-apr-3-9-2026/))

## 3. 재발 방지 점검 포인트

- **외부 문서 도구:** 사건 문서를 올리는 제3자 저장·공유 도구 계정에 2단계 인증과 접속 IP 제한을 겁니다. (추정 경로 기준)
- **대량 반출:** 문서 저장소의 대량 다운로드를 탐지하고, 보존 기간이 지난 민감 문서는 지웁니다.

## 참고 자료

- TechCrunch, Hackers steal and leak sensitive LAPD police documents (2026.4.8): https://techcrunch.com/2026/04/08/hackers-steal-and-leak-sensitive-lapd-police-documents/
- Privacy Guides, Data Breach Roundup (Apr 3 - 9, 2026) (2026.4.12): https://www.privacyguides.org/news/2026/04/12/data-breach-roundup-apr-3-9-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
