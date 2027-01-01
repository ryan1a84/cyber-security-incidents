# [사고 기록] GL.iNet GoodCloud 원격관리 (여러 나라)

> 한 줄 요약: 연결 라우터·KVM 다수 악성코드(장비 수 미공개). 벤더 클라우드 메시지 권한 설정 오류로 고객 장비에 악성코드 배포.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1120-GLINET-GOODCLOUD |
| 대상 | GL.iNet GoodCloud 원격관리 (여러 나라) |
| 구분 | 해외 |
| 발생일 | 미공개 (11.20 인지) |
| 공개일 | 11.20 |
| 유형 | 공급망 |
| 피해 | 연결 라우터·KVM 다수 악성코드(장비 수 미공개) |
| 원인 | 벤더 클라우드 메시지 권한 설정 오류로 고객 장비에 악성코드 배포 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 (추정) |
| ATT&CK 초기 침투 | T1199 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- GL.iNet이 11월 20일 원격관리 클라우드 GoodCloud를 거친 무단 접근을 확인하고 보안 공지를 냈습니다 [공식].
- GoodCloud에 연결된 라우터·KVM 일부에 악성코드가 설치됐고, 영향 장비 수는 아직 파악 중입니다 [공식].
- 점검 업체 RemoteToHome은 라우터 약 200대를 살펴 대부분이 이번 공격이나 2025.9 무렵부터 있던 백도어에 감염된 정황을 봤습니다 [보도].

## 2. 공격 기법

- GoodCloud의 MQTT(EMQX) 메시지 권한 설정 오류로 한 클라이언트가 다른 사용자 장비에 관리 메시지를 보낼 수 있었습니다. [공식] ([GL.iNet, 2026-11-20 GL.iNet Security Notice - GoodCloud / KVM / Routers (2026.11.20)](https://forum.gl-inet.com/t/2026-11-20-gl-inet-security-notice-goodcloud-kvm-routers/73056))
- 공격자는 이 경로로 연결 장비에 악성코드를 설치했고, 회사는 11월 20일 경로를 막았습니다. [공식] ([GL.iNet, 2026-11-20 GL.iNet Security Notice - GoodCloud / KVM / Routers (2026.11.20)](https://forum.gl-inet.com/t/2026-11-20-gl-inet-security-notice-goodcloud-kvm-routers/73056))
- RemoteToHome은 GoodCloud 소프트웨어가 클라우드 메시지의 명령을 검증 없이 실행했다고 분석했습니다. [보도] ([SecurityWeek, GL.iNet Routers, KVMs Compromised via Remote Management Service Flaw (2026.11)](https://securityweek.com/gl-inet-routers-kvms-compromised-via-remote-management-service-flaw))

## 3. 재발 방지 점검 포인트

- **원격관리 클라우드:** 쓰지 않는 장비는 벤더 클라우드 연결을 끄고, 쓰면 장비별 권한 분리를 확인합니다.
- **감염 장비:** 보안 펌웨어를 설정 없이 다시 설치하고 장비에 있던 비밀번호·키를 모두 바꿉니다.
- **KVM:** KVM에 연결된 PC도 감염 여부를 함께 봅니다.

## 참고 자료

- GL.iNet, 2026-11-20 GL.iNet Security Notice - GoodCloud / KVM / Routers (2026.11.20): https://forum.gl-inet.com/t/2026-11-20-gl-inet-security-notice-goodcloud-kvm-routers/73056
- SecurityWeek, GL.iNet Routers, KVMs Compromised via Remote Management Service Flaw (2026.11): https://securityweek.com/gl-inet-routers-kvms-compromised-via-remote-management-service-flaw

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
