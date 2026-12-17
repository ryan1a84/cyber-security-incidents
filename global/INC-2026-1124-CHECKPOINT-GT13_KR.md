# [사고 기록] Check Point 관리서버 장악 GT13 (17개국)

> 한 줄 요약: 관리서버 24대, 17개국 22개 조직. 7월 공개된 관리서버 인증 우회(CVE-2026-16232) 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1124-CHECKPOINT-GT13 |
| 대상 | Check Point 관리서버 장악 GT13 (17개국) |
| 구분 | 해외 |
| 발생일 | 10.17~11.2 (관찰 기간) |
| 공개일 | 11.24 |
| 유형 | 침해 캠페인 |
| 피해 | 관리서버 24대, 17개국 22개 조직 |
| 원인 | 7월 공개된 관리서버 인증 우회(CVE-2026-16232) 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- GreyNoise가 10월 17일~11월 2일 GT13으로 부르는 공격을 관찰했고 11월 24일 보도됐습니다 [보도].
- 정부·금융·에너지·교통·광업·제조 등 17개국 22개 조직의 Check Point 관리서버 24대가 장악됐습니다 [보도].

## 2. 공격 기법

- 공격자는 7월 Check Point가 악용 중이라고 알린 SmartConsole 인증 우회(CVE-2026-16232)를 썼고, 공개 Metasploit 모듈을 고쳐 썼습니다. [공식] ([BleepingComputer, Hackers compromise Check Point servers in 22 organizations (2026.11.24)](https://bleepingcomputer.com/news/security/hackers-compromise-check-point-servers-in-22-organizations))
- 방화벽 DB·자격증명·설정·내부 CA 파일을 훔쳤고, 보안 정책을 내려 방화벽 보호를 끈 사례도 있었습니다. [보도] ([BleepingComputer, Hackers compromise Check Point servers in 22 organizations (2026.11.24)](https://bleepingcomputer.com/news/security/hackers-compromise-check-point-servers-in-22-organizations))
- 뚫린 Check Point 장비와 ExpressVPN 출구 노드 등 99개 IP에서 공격이 왔습니다. [보도] ([BleepingComputer, Hackers compromise Check Point servers in 22 organizations (2026.11.24)](https://bleepingcomputer.com/news/security/hackers-compromise-check-point-servers-in-22-organizations))
- GreyNoise는 AI 공격 도구 사용을 의심했지만 확인되지 않았습니다. [추정] ([BleepingComputer, Hackers compromise Check Point servers in 22 organizations (2026.11.24)](https://bleepingcomputer.com/news/security/hackers-compromise-check-point-servers-in-22-organizations))
- 최초 침투가 이 취약점이었는지, 피해 서버가 패치 전이었는지는 기사에 명시되지 않았습니다. [보도] ([BleepingComputer, Hackers compromise Check Point servers in 22 organizations (2026.11.24)](https://bleepingcomputer.com/news/security/hackers-compromise-check-point-servers-in-22-organizations))

## 3. 재발 방지 점검 포인트

- **관리서버 패치:** CVE-2026-16232 패치·보호 조치를 적용하고 관리 포트를 외부에서 막습니다. (추정 경로 기준)
- **관리 행위 감시:** 정책 언로드·새 인증서 발급 같은 관리 작업을 즉시 알립니다.
- **자격증명 교체:** 관리서버가 의심되면 방화벽·CA 자격증명을 모두 바꿉니다.

## 참고 자료

- BleepingComputer, Hackers compromise Check Point servers in 22 organizations (2026.11.24): https://bleepingcomputer.com/news/security/hackers-compromise-check-point-servers-in-22-organizations

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
