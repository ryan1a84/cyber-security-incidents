# [사고 기록] 데몬 툴즈 설치 파일 변조 (AVB Disc Soft, 여러 나라)

> 한 줄 요약: 공식 사이트의 정식 서명 설치 파일에 백도어. 100여 개국 수천 건 감염 시도.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0505-DAEMON-TOOLS |
| 대상 | 데몬 툴즈 설치 파일 변조 (AVB Disc Soft, 여러 나라) |
| 구분 | 해외 |
| 발생일 | 4.8 (변조 시작) |
| 공개일 | 5.5 |
| 유형 | 공급망 |
| 피해 | 정식 서명 설치 파일에 백도어, 100여 개국 감염 시도 |
| 원인 | 공식 배포 사이트 설치 파일 변조 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 디스크 가상화 도구 데몬 툴즈(DAEMON Tools)의 공식 설치 파일이 4월 8일부터 변조돼 배포된 사실이 5월 5일 카스퍼스키 분석으로 공개됐습니다 [보도]. 소프트웨어 벤더 한 곳을 거쳐 100여 개국 사용자가 감염 시도를 받은 공급망 사고입니다 [추정].

## 2. 공격 기법

- 12.5.0.2421~12.5.0.2434 버전 설치 파일이 공식 사이트에서 정식 개발사 서명을 단 채 배포됐습니다. [보도] ([Securelist(Kaspersky), DAEMON Tools backdoor (2026.05.05)](https://securelist.com/tr/daemon-tools-backdoor/119654/))
- 변조된 바이너리는 시작 시 실행돼 타이포스쿼팅 C2 도메인에 접속하고, 응답으로 받은 셸 명령을 실행합니다. [보도] ([Securelist(Kaspersky), DAEMON Tools backdoor (2026.05.05)](https://securelist.com/tr/daemon-tools-backdoor/119654/))
- 수천 건의 감염 시도가 100개 넘는 나라에서 나왔고, 약 10%가 기업·기관 PC였습니다. [보도] ([Securelist(Kaspersky), DAEMON Tools backdoor (2026.05.05)](https://securelist.com/tr/daemon-tools-backdoor/119654/))
- 추가 백도어는 정부·과학·제조·유통 조직 10여 대에만 골라 내려보냈습니다. [보도] ([Securelist(Kaspersky), DAEMON Tools backdoor (2026.05.05)](https://securelist.com/tr/daemon-tools-backdoor/119654/))
- 중국어 흔적이 나왔지만 특정 그룹으로 귀속하지는 않았습니다. [보도] ([Securelist(Kaspersky), DAEMON Tools backdoor (2026.05.05)](https://securelist.com/tr/daemon-tools-backdoor/119654/))
- 빌드·배포 환경이 어떻게 뚫렸는지는 공개되지 않았습니다. [추정] ([Securelist(Kaspersky), DAEMON Tools backdoor (2026.05.05)](https://securelist.com/tr/daemon-tools-backdoor/119654/))

## 3. 재발 방지 점검 포인트

- **외부 소프트웨어 반입:** 서명만 믿지 말고 새 버전 설치 파일의 해시·행위를 격리 환경에서 확인합니다.
- **아웃바운드 통제:** 업무 PC에서 처음 보는 도메인으로 나가는 연결을 탐지합니다.
- **배포하는 쪽이라면:** 빌드 서버와 코드 서명 키를 분리하고 배포본 해시를 따로 공개합니다.

## 참고 자료

- Securelist(Kaspersky), DAEMON Tools backdoor (2026.05.05): https://securelist.com/tr/daemon-tools-backdoor/119654/
- CERT-EU, Cyber Brief 26-06 - May 2026 (2026.06): https://cert.europa.eu/publications/threat-intelligence/cb26-06/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
