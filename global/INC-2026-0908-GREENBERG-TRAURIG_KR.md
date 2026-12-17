# [사고 기록] Greenberg Traurig 로펌 (미국)

> 한 줄 요약: 미 대형 로펌 Greenberg Traurig의 고객 문서 일부가 다크웹에 올라옴. SSN 포함, 회사는 자체 시스템은 뚫리지 않았다고 밝힘.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0908-GREENBERG-TRAURIG |
| 대상 | Greenberg Traurig 로펌 (미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 9.8 |
| 유형 | 정보 유출 |
| 피해 | 고객 문서 일부 다크웹 게시, SSN 포함 |
| 원인 | 무단 행위자의 문서 접근, 경로 미공개(자체 시스템 침해는 부인) |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Greenberg Traurig는 미국 대형 로펌입니다. "무단 행위자"가 일부 문서에 접근해 다크웹에 올렸고, 영향받은 소수 고객에게 알렸다고 회사가 밝혔습니다 [공식]. 버몬트주 법무장관 신고엔 사회보장번호(SSN) 노출이 적혔습니다 [보도].
- 회사는 자사 시스템은 침해되지 않았고 업무도 정상이라고 했습니다. 문서가 어디서 새어 나갔는지는 밝히지 않았습니다 [공식].

## 2. 공격 기법

- 회사는 Reuters에 무단 행위자가 제한된 문서에 접근해 다크웹에 게시했다고 밝혔습니다. [공식] ([OODA Loop, Law firm Greenberg Traurig says limited data posted to dark web as cyber attacks mount (Reuters 인용) (2026.9)](https://oodaloop.com/briefs/cyber/law-firm-greenberg-traurig-says-limited-data-posted-to-dark-web-as-cyber-attacks-mount/))
- 같은 주 버몬트주 법무장관에 낸 신고서엔 SSN 정보가 노출됐다고 적었습니다. [보도] ([OODA Loop, Law firm Greenberg Traurig says limited data posted to dark web as cyber attacks mount (Reuters 인용) (2026.9)](https://oodaloop.com/briefs/cyber/law-firm-greenberg-traurig-says-limited-data-posted-to-dark-web-as-cyber-attacks-mount/))
- "회사 시스템은 침해되지 않았다"고 해 외부 서비스나 제3자 경유 가능성이 있지만, 경로는 확인되지 않았습니다. [추정] ([OODA Loop, Law firm Greenberg Traurig says limited data posted to dark web as cyber attacks mount (Reuters 인용) (2026.9)](https://oodaloop.com/briefs/cyber/law-firm-greenberg-traurig-says-limited-data-posted-to-dark-web-as-cyber-attacks-mount/))
- GRC Solutions는 9월 8일 공개된 데이터 탈취·협박 사고로 분류했습니다. [보도] ([GRC Solutions, Global data breaches and cyber attacks in September 2026 (2026.10)](https://grcsolutions.io/global-data-breaches-and-cyber-attacks-in-september-2026/))
- 침투 방법·취약점 종류는 미공개. 찾아본 곳: OODA Loop(Reuters 인용), GRC Solutions·CM Alliance 9월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 사건 문서가 회사 밖(협업 사이트·고객 공유 폴더·외부 업체)에 어디에 복사돼 있는지 목록부터 만듭니다.
- **외부 공유:** 고객과 공유한 데이터룸·파일 링크의 만료와 다운로드 기록을 점검합니다.

## 참고 자료

- OODA Loop, Law firm Greenberg Traurig says limited data posted to dark web as cyber attacks mount (Reuters 인용) (2026.9.11): https://oodaloop.com/briefs/cyber/law-firm-greenberg-traurig-says-limited-data-posted-to-dark-web-as-cyber-attacks-mount/
- GRC Solutions, Global data breaches and cyber attacks in September 2026 (2026.10): https://grcsolutions.io/global-data-breaches-and-cyber-attacks-in-september-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
