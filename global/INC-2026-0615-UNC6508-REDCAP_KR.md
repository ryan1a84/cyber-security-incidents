# [사고 기록] 중국 연계 UNC6508의 REDCap 연구 서버 침해 (미국·캐나다)

> 한 줄 요약: 북미 의료 연구기관 여러 곳 REDCap 서버에 전용 백도어. 2년 넘게 잠복하며 로그인 정보·메일 탈취.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0615-UNC6508-REDCAP |
| 대상 | 중국 연계 UNC6508의 REDCap 연구 서버 침해 (미국·캐나다) |
| 구분 | 해외 |
| 발생일 | 2023.9 |
| 공개일 | 6.15 |
| 유형 | 정보 유출 |
| 피해 | 연구기관 여러 곳 로그인 정보·연구 메일 탈취 |
| 원인 | 구버전 REDCap 노출 추정, 초기 경로 미확정 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 구글 위협 인텔리전스 그룹(GTIG)이 중국 연계 조직 UNC6508이 북미 의료 연구기관의 REDCap 서버를 장기간 장악한 사실을 공개했습니다 [공식].
- 첫 피해 기관은 2023년 9월 뚫렸고 2025년 11월까지 활동이 이어졌습니다. 구글은 미국·캐나다의 여러 피해 기관에 알렸습니다 [공식].
- 신약·임상시험부터 공중보건 정책, 군 대비태세 연구까지 다루는 기관들이라 연구 정보 탈취가 목적으로 보입니다 [보도].

## 2. 공격 기법

- 정확한 초기 침투 경로는 확인하지 못했지만, UNC6508이 오래된 취약 버전 REDCap을 훑는 정황이 잡혔습니다. [보도] ([BleepingComputer, Chinese hackers breach REDCap servers, steal medical research (2026.6)](https://www.bleepingcomputer.com/news/security/chinese-hackers-breach-redcap-servers-steal-medical-research/))
- 전용 도구 InfiniteRed는 지속성 유지·업데이트 모듈, REDCap 로그인 페이지 계정 수집기, HTTP 쿠키로 명령을 받는 백도어로 구성되고 서버 시스템 파일을 변조해 숨었습니다. [공식] ([BleepingComputer, Chinese hackers breach REDCap servers, steal medical research (2026.6)](https://www.bleepingcomputer.com/news/security/chinese-hackers-breach-redcap-servers-steal-medical-research/))
- 메일 시스템에 악성 '콘텐츠 규정 준수 규칙'을 만들어 의료·첨단기술·군사 키워드가 든 메일을 외부 주소로 숨은 참조 발송했습니다. [공식] ([BleepingComputer, Chinese hackers breach REDCap servers, steal medical research (2026.6)](https://www.bleepingcomputer.com/news/security/chinese-hackers-breach-redcap-servers-steal-medical-research/))
- 피해 기관 이름과 수는 밝히지 않았습니다. [보도] ([BleepingComputer, Chinese hackers breach REDCap servers, steal medical research (2026.6)](https://www.bleepingcomputer.com/news/security/chinese-hackers-breach-redcap-servers-steal-medical-research/))

## 3. 재발 방지 점검 포인트

- **연구용 웹 서비스:** REDCap처럼 연구실이 따로 운영하는 서버도 자산 목록에 넣고 최신 버전으로 올리거나 내립니다 (추정 경로 기준).
- **서버 파일 무결성:** 웹 애플리케이션 시스템 파일 변경을 무결성 검사로 잡습니다.
- **메일 규칙 감사:** 전달·숨은 참조 규칙 생성은 관리자 감사 로그로 경보를 겁니다.

## 참고 자료

- BleepingComputer, Chinese hackers breach REDCap servers, steal medical research (2026.6.15): https://www.bleepingcomputer.com/news/security/chinese-hackers-breach-redcap-servers-steal-medical-research/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
