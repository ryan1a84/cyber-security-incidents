# [사고 기록] FortiGate 600여 대 AI 활용 대량 침투 (55개국)

> 한 줄 요약: 55개국 FortiGate 600여 대 장악, AD 자격증명 탈취. 노출된 관리 포트와 단일 인증 약한 비밀번호.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0220-FORTIGATE-AI |
| 대상 | FortiGate 600여 대 AI 활용 대량 침투 (55개국) |
| 구분 | 해외 |
| 발생일 | 1.11 |
| 공개일 | 2.20 |
| 유형 | 계정 탈취 |
| 피해 | 55개국 FortiGate 600여 대 장악, AD 자격증명 탈취 |
| 원인 | 노출된 관리 포트와 단일 인증 약한 비밀번호 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 아마존 위협 인텔리전스가 러시아어권 금전 목적 공격자가 상용 생성형 AI로 공격을 자동화해 5주 만에 55개국 FortiGate 600여 대를 장악했다고 공개했습니다 [공식]. 취약점이 아니라 노출된 관리 포트와 약한 비밀번호가 뚫렸습니다 [공식].

## 2. 공격 기법

- 1월 11일~2월 18일 443·8443·10443·4443 관리 포트를 스캔하고 흔히 재사용되는 비밀번호로 로그인했으며, FortiGate 취약점 악용은 없었습니다. [공식] ([AWS Security Blog, AI-augmented threat actor accesses FortiGate devices at scale (2026.2)](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale))
- 빼낸 설정 파일에서 VPN·관리자 자격증명과 망 구성을 얻었습니다. [공식] ([AWS Security Blog, AI-augmented threat actor accesses FortiGate devices at scale (2026.2)](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale))
- 내부망에서 Meterpreter·mimikatz로 DCSync를 해 NTLM 해시와 일부는 도메인 자격증명 DB 전체를 빼냈습니다. [공식] ([AWS Security Blog, AI-augmented threat actor accesses FortiGate devices at scale (2026.2)](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale))
- 랜섬웨어 전 단계로 보이는 Veeam 백업 서버 공격도 했고, 단단한 대상을 만나면 바로 다른 곳으로 옮겨 갔습니다. [공식] ([AWS Security Blog, AI-augmented threat actor accesses FortiGate devices at scale (2026.2)](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale))
- 최소 2곳의 상용 LLM으로 공격 계획·도구 개발·명령 생성을 했으며, 기술 수준이 낮은 공격자가 AI로 규모를 키운 사례로 평가됐습니다. [공식] ([AWS Security Blog, AI-augmented threat actor accesses FortiGate devices at scale (2026.2)](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale))

## 3. 재발 방지 점검 포인트

- **관리 포트:** 방화벽 관리 인터페이스를 인터넷에서 닫고, 관리자 계정에 MFA를 겁니다.
- **더 일찍 잡기:** 관리 포트 로그인 실패 급증과 설정 백업 다운로드를 탐지합니다.
- **피해 줄이기:** 방화벽 설정에 든 VPN·관리자 비밀번호를 정기적으로 바꾸고 백업 서버를 도메인과 분리합니다.

## 참고 자료

- AWS Security Blog, AI-augmented threat actor accesses FortiGate devices at scale (2026.2): https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
