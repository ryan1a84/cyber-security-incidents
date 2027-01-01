# [사고 기록] AZ Monica 병원 (벨기에)

> 한 줄 요약: 전 서버 차단, 예정 수술 취소·중환자 7명 이송. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0113-AZ-MONICA |
| 대상 | AZ Monica 병원 (벨기에) |
| 구분 | 해외 |
| 발생일 | 1.13 |
| 공개일 | 1.13 |
| 유형 | 서비스 중단 |
| 피해 | 전 서버 차단, 예정 수술 취소, 중환자 7명 이송 |
| 원인 | 사이버 공격, 경로·유형 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 벨기에 안트베르펜의 AZ Monica 병원(안트베르펜·데우르너 캠퍼스)이 1월 13일 사이버 공격을 받아 모든 서버를 끊었습니다 [보도]. 예정 수술을 모두 취소하고 응급실을 축소 운영했습니다.

## 2. 공격 기법

- 오전 6시 32분 시스템 피해를 확인하고 모든 서버를 선제 차단했습니다. [보도] ([BleepingComputer, Belgian hospital AZ Monica shuts down servers after cyberattack (2026.1)](https://www.bleepingcomputer.com/news/security/belgian-hospital-az-monica-shuts-down-servers-after-cyberattack/amp/))
- 예정 시술을 모두 취소하고 응급실을 축소 운영했으며, 응급·중환자 이송팀(MUG·PIT)이 멈췄습니다. [보도] ([BleepingComputer, Belgian hospital AZ Monica shuts down servers after cyberattack (2026.1)](https://www.bleepingcomputer.com/news/security/belgian-hospital-az-monica-shuts-down-servers-after-cyberattack/amp/))
- 중환자 7명을 적십자 도움을 받아 다른 병원으로 옮겼고, 접수는 종이로 처리했습니다. [보도] ([BleepingComputer, Belgian hospital AZ Monica shuts down servers after cyberattack (2026.1)](https://www.bleepingcomputer.com/news/security/belgian-hospital-az-monica-shuts-down-servers-after-cyberattack/amp/))
- 현지 매체는 몸값 요구가 있었다고 보도했지만, 병원과 검찰은 확인하지 않았습니다. [보도] ([BleepingComputer, Belgian hospital AZ Monica shuts down servers after cyberattack (2026.1)](https://www.bleepingcomputer.com/news/security/belgian-hospital-az-monica-shuts-down-servers-after-cyberattack/amp/))
- 침투 방법·취약점 종류는 미공개. 찾아본 곳: BleepingComputer, CERT-EU Cyber Brief 26-02, cm-alliance 1월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 원격 접속(VPN)·외부 노출 서버와 관리자 계정부터 점검합니다.
- **수기 운영 전환:** 전산 중단 때 접수·처방·이송을 이어갈 수기 절차를 정기 훈련합니다.

## 참고 자료

- BleepingComputer, Belgian hospital AZ Monica shuts down servers after cyberattack (2026.1): https://www.bleepingcomputer.com/news/security/belgian-hospital-az-monica-shuts-down-servers-after-cyberattack/amp/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
