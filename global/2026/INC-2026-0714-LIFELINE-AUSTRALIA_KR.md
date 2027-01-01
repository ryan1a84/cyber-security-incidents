# [사고 기록] 라이프라인 오스트레일리아 (Lifeline, 호주)

> 한 줄 요약: 호주 위기상담 단체 직원·자원봉사자 정보 유출. 해커 "2019"가 1만 건 이상 무료 공개, 상담자 정보는 무사.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0714-LIFELINE-AUSTRALIA |
| 대상 | 라이프라인 오스트레일리아 (Lifeline, 호주) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.14 |
| 유형 | 정보 유출 |
| 피해 | 직원·자원봉사자 이름·연락처·생년월일 유출 |
| 원인 | 내부 데이터 무단 접근(해커 "2019"), 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 호주 위기상담 단체 라이프라인이 7월 12일 다크웹 게시를 알게 됐고, 직원·자원봉사자 정보 일부에 무단 접근이 있었다고 확인했습니다 [공식].
- 도움을 구한 상담자 데이터와 금융 정보는 피해가 없었다고 밝혔습니다. 게시 데이터 일부는 조작된 것으로 봤습니다.

## 2. 공격 기법

- "일부 직원·자원봉사자 정보에 권한 없는 자가 접근했다"고 확인했습니다. 어느 시스템인지는 밝히지 않았습니다. [공식] ([Cyber Daily, Lifeline Australia confirms staff data compromised following hacking claims (2026.07)](https://www.cyberdaily.au/security/13894-data-breach-lifeline-australia-confirms-staff-data-compromised-following-hacking-claims))
- 해커 "2019"가 7월 11일 포럼에 1만 건 넘는 기록(이름·이메일·생년월일·전화번호 등)을 무료로 올렸습니다. [주장] ([Cyber Daily, Lifeline Australia confirms staff data compromised following hacking claims (2026.07)](https://www.cyberdaily.au/security/13894-data-breach-lifeline-australia-confirms-staff-data-compromised-following-hacking-claims))
- 같은 해커는 2026년 초부터 호주 기관을 노렸고, 비슷한 시기 Hot Toner Australia도 피해를 봤다고 보도됐습니다. [보도] ([Cyber Daily, Lifeline Australia confirms staff data compromised following hacking claims (2026.07)](https://www.cyberdaily.au/security/13894-data-breach-lifeline-australia-confirms-staff-data-compromised-following-hacking-claims))
- 찾아본 곳: Cyber Daily, BlackFog 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 자원봉사자 관리처럼 외부 인력이 쓰는 시스템의 계정과 외부 노출 여부를 점검합니다.
- **후속 사기:** 유출 대상 직원·자원봉사자에게 사칭 연락 주의를 바로 알립니다.

## 참고 자료

- Cyber Daily, Lifeline Australia confirms staff data compromised following hacking claims (2026.7.14): https://www.cyberdaily.au/security/13894-data-breach-lifeline-australia-confirms-staff-data-compromised-following-hacking-claims
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
