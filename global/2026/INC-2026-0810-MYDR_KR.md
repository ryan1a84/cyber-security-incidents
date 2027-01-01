# [사고 기록] MyDr (전자의무기록 플랫폼, 폴란드)

> 한 줄 요약: 약 1,880만 명 PESEL·진료·처방 정보 유출. XXE 원격 코드 실행 후 GitHub 키·AWS 접근 주장.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0810-MYDR |
| 대상 | MyDr (전자의무기록 플랫폼, 폴란드) |
| 구분 | 해외 |
| 발생일 | 8.6 이전 |
| 공개일 | 8.10 |
| 유형 | 정보 유출 |
| 피해 | 약 1,880만 명 PESEL·진료·처방 정보 유출 |
| 원인 | XXE 원격 코드 실행 후 GitHub 키·AWS 접근 주장 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1190 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 의료기관 1만 2천 곳이 쓰는 전자의무기록 플랫폼 MyDr EDM에서 폴란드 인구 절반 규모(약 1,880만 명)의 정보가 빠져나갔습니다 [공식]. 디지털부 장관이 확인했고 사이버범죄 전담청이 수사에 들어갔습니다 [공식].

## 2. 공격 기법

- 보안 매체 Zaufana Trzecia Strona가 8월 10일 처음 보도했고, 디지털부는 12일 공지했습니다. [보도] ([Notes from Poland, Poland hit by theft of 19 million patients' data from medical platform (2026.08)](https://notesfrompoland.com/2026/08/13/poland-hit-by-theft-of-19-million-patients-data-from-medical-platform/))
- 당국은 늦어도 8월 6일까지 신원 미상인이 인터넷을 통해 MyDr IT 시스템에 무단 접근했다고 밝혔습니다. [공식] ([GovInfoSecurity, Hack on Med Software Firm Hits Half of Poland's Population (2026.08)](https://www.govinfosecurity.com/hack-on-med-software-firm-hits-half-polands-population-a-32580))
- 공격자는 PKCS#12 인증서 처리의 XXE 취약점으로 원격 코드를 실행하고, GitHub API 키로 소스코드를 얻은 뒤 AWS 인프라에 닿았다고 주장했으며 ZTS는 이를 일부 검증했다고 했습니다. [주장] ([GovInfoSecurity, Hack on Med Software Firm Hits Half of Poland's Population (2026.08)](https://www.govinfosecurity.com/hack-on-med-software-firm-hits-half-polands-population-a-32580))
- 유출 항목은 PESEL(주민번호급)·이름·연락처·진료 기록·처방 정보 등 약 2.5TB이며, 회사는 원인 특정이 이르다고 했습니다. [보도] ([GovInfoSecurity, Hack on Med Software Firm Hits Half of Poland's Population (2026.08)](https://www.govinfosecurity.com/hack-on-med-software-firm-hits-half-polands-population-a-32580))

## 3. 재발 방지 점검 포인트

- **파일 파서:** 인증서·XML 업로드 처리에서 외부 엔티티(XXE)를 끄고 업로드 기능을 별도 격리 환경에서 돌립니다. (추정 경로 기준)
- **개발 키:** 앱 서버·저장소에 남은 장기 GitHub·AWS 키를 없애고 단기 자격증명과 MFA를 강제합니다.
- **피해 줄이기:** 주민번호급 식별번호는 진료 데이터와 분리 암호화하고 대량 조회를 탐지합니다.

## 참고 자료

- Notes from Poland, Poland hit by theft of 19 million patients' data from medical platform (2026.08.13): https://notesfrompoland.com/2026/08/13/poland-hit-by-theft-of-19-million-patients-data-from-medical-platform/
- GovInfoSecurity, Hack on Med Software Firm Hits Half of Poland's Population (2026.08.17): https://www.govinfosecurity.com/hack-on-med-software-firm-hits-half-polands-population-a-32580

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
