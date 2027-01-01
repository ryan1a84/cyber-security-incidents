# [사고 기록] Conpet (루마니아)

> 한 줄 요약: 사내 IT·홈페이지 장애, 송유 운영은 정상. 랜섬웨어(Qilin), 침투 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0204-CONPET |
| 대상 | Conpet (루마니아) |
| 구분 | 해외 |
| 발생일 | 2.3 |
| 공개일 | 2.4 |
| 유형 | 랜섬웨어 |
| 피해 | 사내 IT·홈페이지 장애, 송유 운영은 정상 |
| 원인 | 랜섬웨어(Qilin), 침투 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 루마니아 국영 송유관 운영사 Conpet이 사내 IT와 홈페이지가 사이버 공격으로 멈췄다고 발표했습니다 [공식]. SCADA·통신 시스템은 영향이 없어 원유 수송은 정상이었고, Qilin이 약 1TB 탈취를 주장하며 여권 사본 등 샘플을 올렸습니다 [주장].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- 수요일(2.4) 보도자료에서 사내 IT 인프라와 홈페이지가 공격받았고, 운영 기술(SCADA·통신 시스템)은 영향이 없다고 밝혔습니다. [공식] ([BleepingComputer, Romanian oil pipeline operator Conpet discloses cyberattack (2026.2)](https://www.bleepingcomputer.com/news/security/romanian-oil-pipeline-operator-conpet-discloses-cyberattack-qilin-ransomware/))
- 국가 사이버보안 당국과 함께 복구 중이며, 조직범죄·테러수사국(DIICOT)에 신고하고 형사 고소했습니다. [공식] ([BleepingComputer, Romanian oil pipeline operator Conpet discloses cyberattack (2026.2)](https://www.bleepingcomputer.com/news/security/romanian-oil-pipeline-operator-conpet-discloses-cyberattack-qilin-ransomware/))
- Qilin이 유출 사이트에 Conpet을 올리고 문서 약 1TB를 빼냈다며 재무 자료·여권 사본 사진 10여 장을 공개했습니다. [주장] ([BleepingComputer, Romanian oil pipeline operator Conpet discloses cyberattack (2026.2)](https://www.bleepingcomputer.com/news/security/romanian-oil-pipeline-operator-conpet-discloses-cyberattack-qilin-ransomware/))
- 찾아본 곳: BleepingComputer 보도(Conpet 보도자료 인용), CM-Alliance 2월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 사내 IT에서 OT(SCADA)로 넘어가는 경로가 실제로 끊겨 있는지 망 분리 상태를 다시 확인합니다.
- **데이터 반출:** 여권 사본처럼 신분증이 든 문서 저장소는 대량 반출을 따로 감시합니다.

## 참고 자료

- BleepingComputer, Romanian oil pipeline operator Conpet discloses cyberattack (2026.2): https://www.bleepingcomputer.com/news/security/romanian-oil-pipeline-operator-conpet-discloses-cyberattack-qilin-ransomware/
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches, Ransomware Attacks (2026.3): https://www.cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
