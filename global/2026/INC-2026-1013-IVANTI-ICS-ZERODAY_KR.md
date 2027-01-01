# [사고 기록] Ivanti Connect Secure 제로데이 (여러 나라)

> 한 줄 요약: 피해 고객 소수(수 미공개), AD 자격증명 탈취. 제로데이 3개 체인으로 최신 패치 VPN 장비도 뚫림.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1013-IVANTI-ICS-ZERODAY |
| 대상 | Ivanti Connect Secure 제로데이 (여러 나라) |
| 구분 | 해외 |
| 발생일 | 10.1 |
| 공개일 | 10.13 |
| 유형 | 침해 캠페인 |
| 피해 | 피해 고객 소수(수 미공개), AD 자격증명 탈취 |
| 원인 | 인증 우회·파일 쓰기·권한 상승 체인, 최신 패치 장비도 뚫림 |
| 피해 규모 | 중간 |
| 공격 비용 | 높음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- Volexity가 10월 13일 Ivanti Connect Secure 제로데이 3개를 엮은 공격을 공개했고, Ivanti는 같은 날 CVE-2026-104935 패치를 냈습니다 [보도].
- 당시 최신 패치를 적용한 장비(22.8R2.4)도 뚫렸고, Ivanti는 피해 고객이 소수라고 밝혔습니다 [공식].
- CISA는 KEV에 등록하고 연방기관에 10월 16일까지 조치와 포렌식 점검을 지시했습니다 [공식].

## 2. 공격 기법

- welcome.cgi 인증 우회, wu.cgi 경쟁 조건 파일 쓰기, dsinvoked 브로커의 DSCache 설정 신뢰 문제를 엮어 root 권한을 얻었습니다. [보도] ([Volexity, A Series of Unauthenticated Events: Chained Exploitation of Ivanti Connect Secure Zero-Days (2026.10.13)](https://www.volexity.com/blog/2026/10/13/a-series-of-unauthenticated-events-chained-exploitation-of-ivanti-connect-secure-zero-days/))
- 인증 우회·파일 쓰기는 CVE-2026-104935, 권한 상승은 CVE-2026-111357입니다. 함께 악용된 파일 업로드 결함 CVE-2026-118527까지 25.1.1.3·22.8R2.6에서 고쳤고, 10월 13일 패치(25.1.1.2·22.8R2.5)만으로는 부족합니다. CISA는 뒤의 두 건을 10월 30일 KEV에 올렸습니다. [보도] ([SecurityWeek, Ivanti Patches Two More Zero-Days Exploited in Connect Secure Attack Chain (2026.11.2)](https://www.securityweek.com/ivanti-patches-two-more-zero-days-exploited-in-connect-secure-attack-chain/amp/))
- Ivanti는 일부 취약점을 7월 25.1.3.0에서 고쳤지만 나머지 지원 버전에 백포트하던 중 악용이 일어났다고 밝혔습니다. [공식] ([Help Net Security, Attackers chained three Ivanti zero-days to gain root on fully patched VPN appliances (2026.10.14)](https://www.helpnetsecurity.com/2026/10/14/ivanti-zero-days-gain-root-patched-vpn-appliances/))
- 공격자(UTA0576)는 장비에 저장된 LDAP 도메인 자격증명을 빼낸 뒤 AD 서비스 계정으로 LAPS 비밀번호·BitLocker 복구 키를 찾고 Kerberoasting·패스워드 스프레이를 했습니다. [보도] ([Volexity, A Series of Unauthenticated Events: Chained Exploitation of Ivanti Connect Secure Zero-Days (2026.10.13)](https://www.volexity.com/blog/2026/10/13/a-series-of-unauthenticated-events-chained-exploitation-of-ivanti-connect-secure-zero-days/))
- 감사·디버그 로그를 조작해 흔적을 지웠고, Volexity는 Ivanti 무결성 검사 도구로 못 잡을 수 있다고 경고했습니다. [보도] ([Help Net Security, Attackers chained three Ivanti zero-days to gain root on fully patched VPN appliances (2026.10.14)](https://www.helpnetsecurity.com/2026/10/14/ivanti-zero-days-gain-root-patched-vpn-appliances/))

## 3. 재발 방지 점검 포인트

- **VPN 장비:** 25.1.1.3·22.8R2.6 이상인지 확인하고, 패치와 함께 외부 무결성 점검·포렌식을 병행합니다.
- **장비 연동 계정:** VPN 장비에 연결된 AD 서비스 계정 권한을 줄이고 정기적으로 바꿉니다.
- **로그 외부 보관:** 장비 로그를 실시간으로 밖에 보내 조작에 대비합니다.

## 참고 자료

- Volexity, A Series of Unauthenticated Events: Chained Exploitation of Ivanti Connect Secure Zero-Days (2026.10.13): https://www.volexity.com/blog/2026/10/13/a-series-of-unauthenticated-events-chained-exploitation-of-ivanti-connect-secure-zero-days/
- Help Net Security, Attackers chained three Ivanti zero-days to gain root on fully patched VPN appliances (2026.10.14): https://www.helpnetsecurity.com/2026/10/14/ivanti-zero-days-gain-root-patched-vpn-appliances/
- SecurityWeek, Ivanti Patches Two More Zero-Days Exploited in Connect Secure Attack Chain (2026.11.2): https://www.securityweek.com/ivanti-patches-two-more-zero-days-exploited-in-connect-secure-attack-chain/amp/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
