# [사고 기록] Stryker (미국)

> 한 줄 요약: 전 세계 Microsoft 환경 마비, 주문·생산·출하 중단. 관리자 계정 탈취 후 Intune 원격 초기화로 단말 삭제(보도).

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0311-STRYKER |
| 대상 | Stryker (미국) |
| 구분 | 해외 |
| 발생일 | 3.11 |
| 공개일 | 3.11 |
| 유형 | 서비스 중단 |
| 피해 | 관리 단말 대량 원격 초기화, 주문·생산·출하 중단 |
| 원인 | 탈취한 관리자 계정으로 Intune 원격 초기화 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 의료기기 업체 Stryker가 3월 11일 사내 Microsoft 환경이 사이버 공격으로 전 세계적으로 멈췄다고 밝히고 SEC 8-K를 냈습니다 [공식].
- 주문 처리·생산·출하가 멈춰 수기 주문으로 버텼고, 3월 23일에야 주요 생산 라인이 순차 재가동됐습니다 [공식].
- 이란 정보부(MOIS) 연계로 알려진 Handala가 범행을 주장했고, CISA는 3월 18일 엔드포인트 관리 시스템 강화 경보를 냈습니다 [보도].

## 2. 공격 기법

- 3월 11일 새벽 회사가 관리하던 Windows·모바일 단말이 원격으로 초기화됐다는 직원 증언이 나왔고, Entra 로그인 페이지도 변조됐습니다. [보도] ([BleepingComputer, Medtech giant Stryker offline after Iran-linked wiper malware attack (2026.3)](https://www.bleepingcomputer.com/news/security/medtech-giant-stryker-offline-after-iran-linked-wiper-malware-attack/amp/))
- 공격자는 기존 관리자 계정을 탈취한 뒤 새 전역 관리자(Global Administrator) 계정을 만들고 Intune 기본 기능인 원격 초기화(wipe) 명령을 쓴 것으로 전해졌습니다. [보도] ([BleepingComputer, CISA warns businesses to secure Microsoft Intune systems after Stryker breach (2026.3)](https://www.bleepingcomputer.com/news/security/cisa-warns-businesses-to-secure-microsoft-intune-systems-after-stryker-breach/amp/))
- 처음 관리자 계정을 어떻게 손에 넣었는지는 공개되지 않았습니다. [보도] ([BleepingComputer, CISA warns businesses to secure Microsoft Intune systems after Stryker breach (2026.3)](https://www.bleepingcomputer.com/news/security/cisa-warns-businesses-to-secure-microsoft-intune-systems-after-stryker-breach/amp/))
- 회사는 사내 Microsoft 환경에 한정된 사고이고 랜섬웨어는 아니라고 했으며, Unit 42 조사에서 명령 실행과 흔적 은폐에 쓰인 악성 파일을 찾았다고 밝혔습니다. [공식] ([Stryker, Customer Updates: Stryker Network Disruption (3.11~3.23 공지) (2026.3)](https://www.stryker.com/de/en/about/news/a-message-to-our-customers-03-2026.html))
- Handala는 50TB 반출과 단말 20만 대 초기화를 주장했지만 확인되지 않았습니다. [주장] ([BleepingComputer, Medtech giant Stryker offline after Iran-linked wiper malware attack (2026.3)](https://www.bleepingcomputer.com/news/security/medtech-giant-stryker-offline-after-iran-linked-wiper-malware-attack/amp/))
- CISA·Microsoft는 Intune 역할 기반 접근 제어(RBAC) 최소 권한, 조건부 접근·MFA, 초기화 같은 민감 작업의 다중 관리자 승인을 권고했습니다. [보도] ([BleepingComputer, CISA warns businesses to secure Microsoft Intune systems after Stryker breach (2026.3)](https://www.bleepingcomputer.com/news/security/cisa-warns-businesses-to-secure-microsoft-intune-systems-after-stryker-breach/amp/))

## 3. 재발 방지 점검 포인트

- **MDM 관리자 계정:** Intune·MDM 전역 관리자 수를 줄이고 피싱 방지 MFA와 조건부 접근을 겁니다 (추정 경로 기준).
- **대량 원격 초기화:** 초기화·RBAC 변경에 다중 관리자 승인을 켜고, 새 전역 관리자 생성과 대량 wipe 명령을 즉시 경보로 올립니다.
- **업무 연속성:** 주문·생산 시스템이 사내 ID·MDM 장애와 함께 멈추지 않도록 수기 절차와 분리된 복구 계정을 준비합니다.

## 참고 자료

- Stryker, Customer Updates: Stryker Network Disruption (3.11~3.23 공지) (2026.3): https://www.stryker.com/de/en/about/news/a-message-to-our-customers-03-2026.html
- BleepingComputer, Medtech giant Stryker offline after Iran-linked wiper malware attack (2026.3.11): https://www.bleepingcomputer.com/news/security/medtech-giant-stryker-offline-after-iran-linked-wiper-malware-attack/amp/
- BleepingComputer, CISA warns businesses to secure Microsoft Intune systems after Stryker breach (2026.3.19): https://www.bleepingcomputer.com/news/security/cisa-warns-businesses-to-secure-microsoft-intune-systems-after-stryker-breach/amp/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
