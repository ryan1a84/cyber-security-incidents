# [사고 기록] 노보 노디스크 (덴마크)

> 한 줄 요약: 임상시험 환자 가명 정보·의료인 연락처 유출, 일부 시스템 중단. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0611-NOVO-NORDISK |
| 대상 | 노보 노디스크 (덴마크) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 6.11 |
| 유형 | 정보 유출 |
| 피해 | 임상시험 환자 가명 정보·의료인 연락처, 일부 시스템 중단 |
| 원인 | 내부 IT 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 위고비·오젬픽 제조사 노보 노디스크의 내부 시스템에서 임상시험 자료가 외부로 복사됐습니다 [공식].
- 일부 내부 시스템을 내렸지만 핵심 사업은 정상이라고 밝혔습니다 [공식].
- FulcrumSec이 2,500만 달러를 요구했다고 주장했지만 회사는 응하지 않았습니다 [주장].

## 2. 공격 기법

- 6월 11일 내부 IT 시스템에서 일부 임상시험 환자 정보가 외부로 무단 복사됐다고 밝혔습니다. [공식] ([The Star(Reuters), Novo Nordisk flags patient data breach from some clinical trials in cyberattack (2026.6)](https://www.thestar.com.my/tech/tech-news/2026/06/11/novo-nordisk-hit-by-cyber-incident-probes-data-breach))
- 환자 정보는 환자 ID·출생연도·성별·바이오마커·건강·면역원성 데이터 같은 가명 정보입니다. [공식] ([SecurityAffairs, Novo Nordisk confirms data theft: what attackers took and what they didn't (2026.6)](https://securityaffairs.com/193650/security/novo-nordisk-confirms-data-theft-what-attackers-took-and-what-they-didnt.html))
- 의료인 정보는 가명 처리되지 않았고 이름·면허번호·이메일·전화·WhatsApp·근무지가 포함됩니다. [공식] ([BleepingComputer, Pharmaceutical giant Novo Nordisk discloses security breach (2026.6)](https://bleepingcomputer.com/news/security/pharmaceutical-giant-novo-nordisk-discloses-security-breach))
- 일부 내부 시스템을 오프라인으로 내렸고 단계적으로 복구 중입니다. [공식] ([SecurityAffairs, Novo Nordisk confirms data theft: what attackers took and what they didn't (2026.6)](https://securityaffairs.com/193650/security/novo-nordisk-confirms-data-theft-what-attackers-took-and-what-they-didnt.html))
- 6월 16일 FulcrumSec이 1TB 넘게 훔쳤고 2,500만 달러를 요구했다가 거절당했다고 주장했습니다. 두 달 넘게 내부에 있었다고도 했습니다. [주장] ([The Star(Reuters), Hacking group claims major hack of Novo Nordisk and attempted $25 million extortion (2026.6)](https://www.thestar.com.my/tech/tech-news/2026/06/17/hacking-group-claims-major-hack-of-novo-nordisk-and-attempted-25-million-extortion))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: 노보 노디스크 발표(Reuters 인용), BleepingComputer, SecurityAffairs, cm-alliance 2026년 6월 사고 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 임상 데이터 저장소에서 외부로 나가는 대량 복사를 막는 반출 통제부터 점검합니다.
- **장기 체류:** 두 달 체류 주장이 있으므로 내부 계정의 비정상 장기 접근 이력을 다시 훑습니다.

## 참고 자료

- The Star(Reuters), Novo Nordisk flags patient data breach from some clinical trials in cyberattack (2026.6.11): https://www.thestar.com.my/tech/tech-news/2026/06/11/novo-nordisk-hit-by-cyber-incident-probes-data-breach
- BleepingComputer, Pharmaceutical giant Novo Nordisk discloses security breach (2026.6.12): https://bleepingcomputer.com/news/security/pharmaceutical-giant-novo-nordisk-discloses-security-breach
- SecurityAffairs, Novo Nordisk confirms data theft: what attackers took and what they didn't (2026.6.15): https://securityaffairs.com/193650/security/novo-nordisk-confirms-data-theft-what-attackers-took-and-what-they-didnt.html
- The Star(Reuters), Hacking group claims major hack of Novo Nordisk and attempted $25 million extortion (2026.6.17): https://www.thestar.com.my/tech/tech-news/2026/06/17/hacking-group-claims-major-hack-of-novo-nordisk-and-attempted-25-million-extortion

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
