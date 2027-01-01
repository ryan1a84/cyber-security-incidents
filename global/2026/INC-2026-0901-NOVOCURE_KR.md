# [사고 기록] Novocure (미국)

> 한 줄 요약: 종양 치료기기 업체 Novocure가 8-K로 정보시스템 무단 접근을 공시. 환자 ID 1,400여 건 등 유출, 치료기기는 영향 없음, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0901-NOVOCURE |
| 대상 | Novocure (미국) |
| 구분 | 해외 |
| 발생일 | 8월 중순 |
| 공개일 | 9.1 |
| 유형 | 정보 유출 |
| 피해 | 미 환자 1,400여 건 내부 환자 ID, 50명 미만 식별정보 |
| 원인 | 정보시스템 무단 접근, 침투 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Novocure는 종양치료장(TTFields) 기기를 만드는 의료기기 업체입니다. 9월 1일 8-K(Item 8.01)로 8월 중순 자회사를 통해 일부 정보시스템 무단 접근을 알아챘다고 공시했습니다 [공식].
- 유출은 이름 없는 미국 환자 내부 ID 1,400여 건, 미 서부 환자 50명 미만의 식별정보, 의료진·직원 연락처입니다. 치료기기 접근은 없었고 시스템도 정상 가동 중이라고 했습니다 [공식].

## 2. 공격 기법

- 8월 중순 자회사를 통해 무단 접근을 알아챘고, 일부 정보시스템에 권한 없는 접근이 있었다고 밝혔습니다. [공식] ([NovoCure, Form 8-K (Item 8.01) (2026.9)](https://www.sec.gov/Archives/edgar/data/1645113/000164511326000065/nvcr-20260901.htm))
- 중대성이 확인되면 Item 1.05로 정정 공시하겠다고 했고, 운영·재무 영향은 현재로선 크지 않다고 봤습니다. [공식] ([NovoCure, Form 8-K (Item 8.01) (2026.9)](https://www.sec.gov/Archives/edgar/data/1645113/000164511326000065/nvcr-20260901.htm))
- ShinyHunters 소행으로 알려졌다는 정리가 있으나 회사는 공격 주체를 밝히지 않았습니다. [보도] ([CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10)](https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026))
- 침투 방법·취약점 종류는 미공개. 찾아본 곳: SEC 8-K, CM Alliance 9월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 환자 ID와 식별정보를 담은 시스템의 외부 접근 경로와 자회사 계정 권한을 점검합니다.
- **자회사 연계:** 자회사·본사 사이 계정과 데이터 연동을 한곳에서 감시합니다.

## 참고 자료

- NovoCure, Form 8-K (Item 8.01) (2026.9.1): https://www.sec.gov/Archives/edgar/data/1645113/000164511326000065/nvcr-20260901.htm
- CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
