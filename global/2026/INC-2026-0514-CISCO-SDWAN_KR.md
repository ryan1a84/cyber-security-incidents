# [사고 기록] 시스코 카탈리스트 SD-WAN 취약점 대량 악용 (여러 나라)

> 한 줄 요약: SD-WAN 컨트롤러 인증 우회·미패치 취약점 연계로 관리자 권한 탈취, 웹셸 설치.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0514-CISCO-SDWAN |
| 대상 | 시스코 카탈리스트 SD-WAN 취약점 대량 악용 (여러 나라) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 5.14 |
| 유형 | 취약점 악용 |
| 피해 | SD-WAN 관리 장비 관리자 권한 탈취·웹셸 설치 |
| 원인 | 인증 우회 CVE-2026-20182, 미패치 취약점 연계 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(공식)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 시스코 탈로스가 5월 14일 카탈리스트 SD-WAN 컨트롤러·매니저를 노린 공격이 널리 이어지고 있다고 경고했습니다 [공식]. 고도화된 그룹 UAT-8616의 인증 우회 악용과, 여러 그룹의 미패치 취약점 연계 악용이 함께 나타났습니다 [공식].

## 2. 공격 기법

- CVE-2026-20182는 인증 없이 원격에서 관리자 권한을 얻는 인증 우회로, UAT-8616이 악용했고 아직 범위는 제한적이라고 했습니다. [공식] ([Cisco Talos, Ongoing exploitation of Cisco Catalyst SD-WAN (2026.05.14)](https://blog.talosintelligence.com/sd-wan-ongoing-exploitation/))
- UAT-8616은 침투 뒤 SSH 키 추가, NETCONF 설정 변경, root 권한 상승을 시도했습니다. [공식] ([Cisco Talos, Ongoing exploitation of Cisco Catalyst SD-WAN (2026.05.14)](https://blog.talosintelligence.com/sd-wan-ongoing-exploitation/))
- 2월에 패치가 나온 CVE-2026-20133·20128·20122를 연계하면 인증 없이 장비에 접근할 수 있고, 미패치 장비가 대량으로 악용됐습니다. [공식] ([Cisco Talos, Ongoing exploitation of Cisco Catalyst SD-WAN (2026.05.14)](https://blog.talosintelligence.com/sd-wan-ongoing-exploitation/))
- 침투 뒤 Godzilla·Behinder 웹셸, Sliver·AdaptixC2, XMRig 채굴기를 심고 관리자 해시·JWT 키·AWS 자격증명을 노렸습니다. [공식] ([Cisco Talos, Ongoing exploitation of Cisco Catalyst SD-WAN (2026.05.14)](https://blog.talosintelligence.com/sd-wan-ongoing-exploitation/))

## 3. 재발 방지 점검 포인트

- **네트워크 관리 장비:** SD-WAN 관리 화면을 인터넷에서 떼고, 2월 보안 업데이트 적용 여부를 장비별로 확인합니다.
- **설정 변경 감시:** 관리 장비의 SSH 키 추가·NETCONF 변경을 실시간 경보로 받습니다.
- **침해 가정 점검:** 미패치 기간이 있었다면 웹셸·계정·JWT 키를 점검하고 키를 교체합니다.

## 참고 자료

- Cisco Talos, Ongoing exploitation of Cisco Catalyst SD-WAN (2026.05.14): https://blog.talosintelligence.com/sd-wan-ongoing-exploitation/
- CERT-EU, Cyber Brief 26-06 - May 2026 (2026.06): https://cert.europa.eu/publications/threat-intelligence/cb26-06/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
