# [사고 기록] N-able N-central 4EverAble2Shell (여러 나라)

> 한 줄 요약: N-central 서버 21대 이상(7개국). PoC 공개 직후 악용, 최신 핫픽스도 뚫림.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1112-NABLE-NCENTRAL |
| 대상 | N-able N-central 4EverAble2Shell (여러 나라) |
| 구분 | 해외 |
| 발생일 | 11.12 |
| 공개일 | 11.12 |
| 유형 | 취약점 대량 악용 |
| 피해 | N-central 서버 21대 이상(7개국) |
| 원인 | PoC 공개 직후 악용, 최신 핫픽스도 뚫림 |
| 피해 규모 | 중간 |
| 공격 비용 | 높음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 11월 12일 연구자가 N-central 공격 체인 4EverAble2Shell PoC를 공개했고, 같은 날 08:30 UTC부터 탐색, 09:16 UTC부터 실제 공격이 시작됐습니다 [보도].
- Huntback 기준 미국·캐나다·남아공·영국·독일·프랑스·스웨덴의 운영 서버 21대 이상이 뚫렸고, 19대는 최신 핫픽스(HF2) 상태였습니다 [보도].

## 2. 공격 기법

- Apache Axis 취약점(CVE-2026-90436)과 N-central 권한 상승 결함을 엮은 체인입니다. [보도] ([BleepingComputer, New N-able 4EverAble2Shell zero-day exploited hours after PoC released (2026.11.12)](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/))
- 'nable' 서비스 계정으로 명령을 실행한 뒤 특권 헬퍼와 심볼릭 링크로 root를 얻었습니다. [보도] ([BleepingComputer, New N-able 4EverAble2Shell zero-day exploited hours after PoC released (2026.11.12)](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/))
- 쉘 스크립트로 XMRig 모네로 채굴기를 설치했습니다. 관리 고객사로 번질 수 있는 위치지만 확인된 건 채굴이었습니다. [보도] ([BleepingComputer, New N-able 4EverAble2Shell zero-day exploited hours after PoC released (2026.11.12)](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/))
- N-able은 일부 기능 제한·Intune 연동 중지 등 임시 조치만 냈고 추가 수정은 개발 중이었습니다. [공식] ([BleepingComputer, New N-able 4EverAble2Shell zero-day exploited hours after PoC released (2026.11.12)](https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/))

## 3. 재발 방지 점검 포인트

- **RMM 노출:** N-central 관리 서버를 인터넷에서 직접 닿지 않게 하고 레거시 API를 꺼 둡니다.
- **채굴·root 탐지:** 관리 서버의 CPU 급증과 새 root 프로세스를 탐지합니다.
- **고객사 보호:** RMM 서버가 의심되면 고객사로 나가는 스크립트 배포를 멈춥니다.

## 참고 자료

- BleepingComputer, New N-able 4EverAble2Shell zero-day exploited hours after PoC released (2026.11.12): https://www.bleepingcomputer.com/news/security/new-n-able-4everable2shell-zero-day-exploited-hours-after-poc-released/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
