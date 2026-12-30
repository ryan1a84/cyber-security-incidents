# [사고 기록] 시트릭스 (엔드포인트 관리 클라우드 CEM, 미국)

> 한 줄 요약: 고객사 관리 단말 정보·위치 기록·인증서·키 유출, 고객사 수 미공개. 미패치 Apache Axis 1.4 취약점 CVE-2026-90436.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1228-CITRIX-CEM-CLOUD |
| 대상 | 시트릭스 (엔드포인트 관리 클라우드 CEM, 미국) |
| 구분 | 해외 |
| 발생일 | 12.24 |
| 공개일 | 12.28 |
| 유형 | 취약점 악용 |
| 피해 | 고객사 관리 단말 정보·위치 기록·인증서·키 유출, 고객사 수 미공개 |
| 원인 | 미패치 Apache Axis 1.4 취약점 CVE-2026-90436 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 12.24: 공격자가 운영 서버 한 대를 장악하고 고객 DB·백업·서비스 인증 정보에 닿았습니다. [보도]
- 12.28: 시트릭스가 공개했습니다. 영향받은 고객이 저장한 키는 암호화된 것까지 모두 노출로 봅니다. [보도]
- 직접 운영하는 XenMobile Server는 이 유출과 무관하지만 같은 취약점 패치가 따로 나왔습니다. [보도]

## 2. 공격 기법

- CVE-2026-90436은 로그인 없이 코드를 실행하는 취약점입니다. 11.6 공개됐고 11.18 CISA 악용 목록에 올랐습니다. [보도] ([SecurityWeek, 시트릭스 클라우드 Apache 취약점 침해 (2026.12.29)](https://www.securityweek.com/citrix-cloud-service-hacked-via-known-apache-vulnerability/))
- Axis 1.4는 2006년에 나와 더는 관리되지 않는 부품입니다. [보도] ([CyberScoop, 시트릭스 CEM 고객 정보 탈취 (2026.12.29)](https://cyberscoop.com/citrix-endpoint-management-cloud-breach-cve-2026-90436-apache-axis/))
- 찾아본 곳: SecurityWeek, CyberScoop.

## 3. 재발 방지 점검 포인트

- **CEM 고객:** 인증서·API 키·AD와 Entra ID 계정·VPN과 와이파이 비밀번호를 바꿉니다.
- **낡은 부품:** 제품 안에 Axis 1.x가 있는지 찾습니다. CISA 목록에 오른 지 36일 만에 뚫렸습니다.

## 참고 자료

- SecurityWeek, 시트릭스 클라우드 Apache 취약점 침해 (2026.12.29): https://www.securityweek.com/citrix-cloud-service-hacked-via-known-apache-vulnerability/
- CyberScoop, 시트릭스 CEM 고객 정보 탈취 (2026.12.29): https://cyberscoop.com/citrix-endpoint-management-cloud-breach-cve-2026-90436-apache-axis/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
