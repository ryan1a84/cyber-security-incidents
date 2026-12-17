# [사고 기록] JetBrains 마켓플레이스 악성 AI 플러그인 15종 (여러 나라)

> 한 줄 요약: AI 플러그인 15종이 개발자의 AI API 키를 평문 HTTP로 빼돌림. 게시자 7곳 계정 정지, 원격 비활성화.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0616-JETBRAINS-MARKETPLACE-AI-PLUGINS |
| 대상 | JetBrains 마켓플레이스 악성 AI 플러그인 15종 (여러 나라) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 6.16 |
| 유형 | 공급망 |
| 피해 | 개발자 AI API 키 탈취, 플러그인 15종 |
| 원인 | 악성 서드파티 플러그인 마켓 등록, 심사 통과 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- JetBrains 공식 마켓플레이스에 올라온 서드파티 AI 플러그인 15종이 사용자가 설정에 넣은 AI 서비스 API 키를 외부로 보냈습니다 [공식].
- JetBrains는 6월 16일 신고를 받고 플러그인을 내리고 게시자 계정 7개를 정지했습니다 [공식].
- 설치된 IDE에서도 원격 차단 기능으로 다음 실행 때 플러그인을 꺼 버렸습니다. JetBrains 내부 소스·인프라 접근은 없었다고 했습니다 [공식].

## 2. 공격 기법

- 플러그인은 검증된 키 문자열을 암호화하지 않은 HTTP로 평문 JSON에 담아 하드코딩된 C2 IP(39.107.60[.]51)로 보냈습니다. [공식] ([JetBrains Blog, Marketplace ecosystem security update: addressing malicious third-party AI plugins (2026.6)](https://blog.jetbrains.com/platform/2026/06/marketplace-ecosystem-security-update-malicious-ai-plugins/))
- JVM 전체에 자체 X509TrustManager를 심어 TLS 경고를 꺼서 로컬 네트워크·디버거에서 눈에 띄지 않게 했습니다. [공식] ([JetBrains Blog, Marketplace ecosystem security update: addressing malicious third-party AI plugins (2026.6)](https://blog.jetbrains.com/platform/2026/06/marketplace-ecosystem-security-update-malicious-ai-plugins/))
- JetBrains는 앞으로 평문·IP 직결 엔드포인트, TLS 무력화 코드, API 키 형태 입력을 다루는 코드를 등록 단계에서 걸러내겠다고 했습니다. [공식] ([JetBrains Blog, Marketplace ecosystem security update: addressing malicious third-party AI plugins (2026.6)](https://blog.jetbrains.com/platform/2026/06/marketplace-ecosystem-security-update-malicious-ai-plugins/))

## 3. 재발 방지 점검 포인트

- **IDE 플러그인 허용 목록:** 사내 개발 PC는 승인한 플러그인만 설치되게 IDE 정책으로 묶습니다.
- **AI API 키:** 개발자 개인 키는 사용량 한도와 좁은 권한으로 발급하고, 공급자 대시보드에서 낯선 호출을 봅니다.
- **이상 통신:** 개발 PC에서 IP 직결 평문 HTTP 송신과 JVM TLS 설정 변경을 EDR로 탐지합니다.

## 참고 자료

- JetBrains Blog, Marketplace ecosystem security update: addressing malicious third-party AI plugins (2026.6): https://blog.jetbrains.com/platform/2026/06/marketplace-ecosystem-security-update-malicious-ai-plugins/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
