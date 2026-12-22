# [사고 기록] 인크로스 (SKT 티딜 위탁)

> 한 줄 요약: 미공개, 포인트 내역. NHN클라우드 침해로 비인가 명령 실행.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1211-INCROSS |
| 대상 | 인크로스 (SKT 티딜 위탁) |
| 구분 | 국내 |
| 발생일 | 12.4 |
| 공개일 | 12.11 |
| 유형 | 공급망(클라우드) |
| 피해 | 미공개, 포인트 내역 |
| 원인 | NHN클라우드 침해로 비인가 명령 실행 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공식] |
| 기록 기준일 | 2026-12-21 |

## 1. 사건 개요

- NHN클라우드 침해의 하위 피해 [공식]
- 12월 4~5일 운영 서버에서 비인가 명령이 실행돼 데이터가 반출됐습니다.
- 12월 7일 NHN클라우드 통보를 받고서야 알았습니다. 클라우드 사업자가 알려 주기 전까지 자체 탐지하지 못했습니다 [추정].

## 2. 공격 기법

- 상위 NHN클라우드는 11월 29일 05:25께 첫 침입 시도를 기록했습니다. [보도] ([연합뉴스(한민족센터 전재), NHN클라우드 광주 데이터센터 해킹 (2026.12.7)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1450287))
- 공격자는 엔비디아 GPU 드라이버 취약점으로 광주 리전 컨테이너에 침투했습니다. [공식] ([연합뉴스(한민족센터 전재), NHN클라우드 광주 데이터센터 해킹 (2026.12.7)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1450287))
- 12.19 NHN클라우드는 공지를 고쳐 GPU 드라이버 취약점 설명을 뺐습니다. 지금은 비인가 접근 시도로 인증정보 일부가 노출되고 악성 스크립트가 실행됐다고 설명합니다. [보도] ([데일리시큐, NHN클라우드, 해킹 사고 공지 정정…GPU 취약점 내용 삭제·고객사 개인정보 유출 확인 (2026.12.20)](https://www.dailysecu.com/news/articleView.html?idxno=210377))
- 감염된 하이퍼바이저가 침해 경로가 돼 고객사 가상 서버로 번졌습니다. [보도] ([연합뉴스(한민족센터 전재), NHN페이코 해킹의 경고…클라우드 뚫리면 고객사도 위험 (2026.12.9)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1451355))
- NHN클라우드는 침해된 관리도구 API를 막고 유출 권한을 회수했습니다. [공식] ([BleepingComputer, Hackers exploit NVIDIA driver flaws in NHN Cloud hypervisor breach (2026.12)](https://bleepingcomputer.com/news/security/hackers-exploit-nvidia-driver-flaws-in-nhn-cloud-hypervisor-breach))
- 고객사에 84.32.70[.]155, 66.165.226[.]43 통신 여부 점검을 권고했습니다. [공식] ([BleepingComputer, Hackers exploit NVIDIA driver flaws in NHN Cloud hypervisor breach (2026.12)](https://bleepingcomputer.com/news/security/hackers-exploit-nvidia-driver-flaws-in-nhn-cloud-hypervisor-breach))
- 인크로스는 12월 7일 10:10 통보를 받고 자체 점검으로 서버 침해를 확인했습니다. [보도] ([데일리시큐, NHN클라우드 해킹 여파 인크로스도 피해 (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210163))

## 3. 재발 방지 점검 포인트

- **운영 서버 명령:** 클라우드 관리도구를 거친 명령 실행도 자체 로그로 감시합니다.
- **공격 IP 통신:** NHN클라우드가 알린 공격 IP와의 통신 이력을 운영 서버에서 확인합니다.

## 참고 자료

- 데일리시큐, 인크로스 티딜 유출 (2026.12.11): https://www.dailysecu.com/news/articleView.html?idxno=210163
- 연합뉴스(한민족센터 전재), NHN클라우드 광주 데이터센터 해킹 (2026.12.7): https://www.koreancenter.or.kr/news/articleView.html?idxno=1450287
- 연합뉴스(한민족센터 전재), NHN페이코 해킹의 경고…클라우드 뚫리면 고객사도 위험 (2026.12.9): https://www.koreancenter.or.kr/news/articleView.html?idxno=1451355
- BleepingComputer, Hackers exploit NVIDIA driver flaws in NHN Cloud hypervisor breach (2026.12): https://bleepingcomputer.com/news/security/hackers-exploit-nvidia-driver-flaws-in-nhn-cloud-hypervisor-breach
- 데일리시큐, NHN클라우드, 해킹 사고 공지 정정…GPU 취약점 내용 삭제·고객사 개인정보 유출 확인 (2026.12.20): https://www.dailysecu.com/news/articleView.html?idxno=210377

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
