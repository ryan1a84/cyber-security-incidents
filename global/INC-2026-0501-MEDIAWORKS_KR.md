# [사고 기록] 미디어웍스 (헝가리 친정부 언론사, 헝가리)

> 한 줄 요약: World Leaks가 내부 파일 8.5TB 공개, 회사가 침해 확인. 침투 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0501-MEDIAWORKS |
| 대상 | 미디어웍스 (헝가리 친정부 언론사, 헝가리) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 5.1 |
| 유형 | 랜섬웨어 |
| 피해 | 내부 파일 8.5TB 공개(급여·계약·재무 문서) |
| 원인 | World Leaks 데이터 탈취 협박, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 헝가리 친정부 성향 언론사 미디어웍스가 World Leaks의 데이터 공개 뒤 5월 1일 침해를 확인하고 조사에 들어갔습니다 [공식]. World Leaks는 암호화 없이 데이터 탈취·협박만 하는 조직입니다 [보도].

## 2. 공격 기법

- 미디어웍스는 상당한 양의 불법 취득 데이터가 권한 없는 사람 손에 들어갔을 수 있다고 밝혔습니다. [공식] ([The Record, Ransomware group claims breach of pro-Orbán media firm (2026.05)](https://therecord.media/ransomware-group-claims-breach-of-pro-orban-media-firm))
- World Leaks는 유출 사이트에 약 8.5TB를 올렸고, 현지 매체는 급여 기록·계약서·재무제표·내부 소통 자료가 들어 있다고 전했습니다. [보도] ([The Record, Ransomware group claims breach of pro-Orbán media firm (2026.05)](https://therecord.media/ransomware-group-claims-breach-of-pro-orban-media-firm))
- World Leaks는 2025년 초 Hunters International이 이름을 바꾼 조직으로, 파일 암호화보다 데이터 탈취·협박에 집중합니다. [보도] ([The Record, Ransomware group claims breach of pro-Orbán media firm (2026.05)](https://therecord.media/ransomware-group-claims-breach-of-pro-orban-media-firm))
- 회사는 기자들에게 유출 자료를 보도하지 말라고 요청했습니다. [공식] ([The Record, Ransomware group claims breach of pro-Orbán media firm (2026.05)](https://therecord.media/ransomware-group-claims-breach-of-pro-orban-media-firm))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: The Record, Check Point Research 주간 위협 정보(5.11), CM Alliance 5월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부 접속 장비와 메일·협업 계정부터 점검합니다.
- **대량 반출:** 파일 서버·클라우드 저장소에서 TB 단위 외부 전송을 경보로 받습니다.

## 참고 자료

- The Record, Ransomware group claims breach of pro-Orbán media firm (2026.05.04): https://therecord.media/ransomware-group-claims-breach-of-pro-orban-media-firm
- Check Point Research, Threat Intelligence News (May 11, 2026) (2026.05.11): https://research.checkpoint.com/wp-content/uploads/2026/05/Threat_Intelligence_News_2026-05-11.pdf
- CM Alliance, Biggest Cyber Attacks, Data Breaches & Ransomware Attacks of May 2026 (2026.06): https://cm-alliance.com/cybersecurity-blog/biggest-cyber-attacks-data-breaches-ransomware-attacks-of-may-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
