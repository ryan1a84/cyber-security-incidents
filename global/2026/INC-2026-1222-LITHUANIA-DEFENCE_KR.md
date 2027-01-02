# [사고 기록] 리투아니아 국방부·군 (이메일 서버, 정부 기관 등 16곳 연쇄, 리투아니아)

> 한 줄 요약: 업무 메일·비밀 아닌 문서 접근, 공공기관 포함 16곳 피해. 마이크로소프트 .NET 취약점 NemesIIS 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1222-LITHUANIA-DEFENCE |
| 대상 | 리투아니아 국방부·군 (이메일 서버, 정부 기관 등 16곳 연쇄, 리투아니아) |
| 구분 | 해외 |
| 발생일 | 12월 중순 |
| 공개일 | 12.22 |
| 유형 | 취약점 악용 |
| 피해 | 업무 메일·비밀 아닌 문서 접근, 공공기관 포함 16곳 피해 |
| 원인 | 마이크로소프트 .NET 취약점 NemesIIS 악용 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-02 |

## 1. 사건 개요

- 12월 중순: 국방부와 군의 공개 메일 서버가 침해됐습니다. 직원 업무 메일이 접근됐습니다. [보도]
- 12.22: 국방장관이 인정했습니다. 비밀 정보는 나가지 않았다고 했습니다. [보도]
- 같은 취약점으로 16곳이 당했습니다. 빌뉴스 병원 첸트로 폴리클리니카와 문화유산청 피해가 컸습니다. [보도]
- 매체에 따라 공공기관 수가 9곳과 11곳으로 다릅니다. [보도]

## 2. 공격 기법

- 국가사이버보안센터는 CVE-2026-142748(NemesIIS) 악용과 연결했습니다. [보도] ([UNITED24 Media, Hackers Breach Lithuania's Defense Ministry Email Servers (2026.12.22)](https://united24media.com/world/hackers-breach-lithuanias-defense-ministry-and-military-email-servers-in-broad-cyberattack-25474))
- 국방 쪽에서는 휴대전화 관리 플랫폼도 관련됐습니다. [보도] ([Bernama, Cyber Incidents Linked To Microsoft Vulnerability Hit Lithuanian Defence Servers (2026.12.23)](https://www.bernama.com/en/world/news.php?id=2651380))
- 찾아본 곳: UNITED24 Media, Bernama. LRT 원문은 열리지 않음.

## 3. 재발 방지 점검 포인트

- **NemesIIS 패치:** 12.8 .NET 업데이트를 넣고 재부팅합니다. 늦었다면 웹셸을 찾습니다.
- **메일 서버:** 외부에 열린 메일 웹 화면은 VPN 뒤로 옮깁니다.

## 참고 자료

- UNITED24 Media, Hackers Breach Lithuania's Defense Ministry Email Servers (2026.12.22): https://united24media.com/world/hackers-breach-lithuanias-defense-ministry-and-military-email-servers-in-broad-cyberattack-25474
- Bernama, Cyber Incidents Linked To Microsoft Vulnerability Hit Lithuanian Defence Servers (2026.12.23): https://www.bernama.com/en/world/news.php?id=2651380

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
