# [사고 기록] 기아 (기아샵)

> 한 줄 요약: 약 90만 명(보도), 차대번호 포함. 쇼핑몰 솔루션 클라우드 설비 경유.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1211-KIA-SHOP |
| 대상 | 기아 (기아샵) |
| 구분 | 국내 |
| 발생일 | 12.4 |
| 공개일 | 12.11 |
| 유형 | 공급망(클라우드) |
| 피해 | 약 90만 명(보도), 차대번호 포함 |
| 원인 | 쇼핑몰 솔루션 클라우드 설비 경유 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-21 |

## 1. 사건 개요

- NHN클라우드 침해의 하위 피해로 보도된 건 [공식·보도]
- 12월 4일 저녁 침입 후 DB를 약 1분 만에 추출했고, 밤사이 8시간가량 외부로 보냈습니다 [공식].
- 12월 6일 밤 클라우드 사업자가 알렸고, 기아가 통보받은 것은 12월 9일입니다 [공식].
- 인크로스처럼 반출을 스스로 탐지하지 못했고, 사업자 통보부터 고객사 확인까지 약 3일이 걸렸습니다 [추정].

## 2. 공격 기법

- 기아샵은 NHN커머스가 운영하며 NHN클라우드 위에서 돌아갔습니다. [보도] ([머니투데이, 기아샵 고객 90만 명 정보 유출 (2026.12.11)](https://www.mt.co.kr/en/industry/2026/12/11/2026121117270828822))
- 모침해는 NVIDIA GPU 드라이버 취약점으로 하이퍼바이저에 악성코드를 심은 건입니다. [보도] ([세계일보(연합), 광주서 판교로 침해 확산 (2026.12.9)](https://www.segye.com/newsView/20261209501966))
- 12.19 NHN클라우드는 공지를 고쳐 GPU 드라이버 취약점 설명을 뺐습니다. 지금은 비인가 접근 시도로 인증정보 일부가 노출되고 악성 스크립트가 실행됐다고 설명합니다. [보도] ([데일리시큐, NHN클라우드, 해킹 사고 공지 정정…GPU 취약점 내용 삭제·고객사 개인정보 유출 확인 (2026.12.20)](https://www.dailysecu.com/news/articleView.html?idxno=210377))
- 광주 리전 침입은 원격관리용 연결망을 타고 판교 리전으로 번졌습니다. [보도] ([연합뉴스, NHN페이코 해킹의 경고…클라우드 뚫리면 고객사도 위험 (2026.12.9)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1451355))
- NHN클라우드는 침해된 관리 도구 API를 끄고 유출 의심 권한을 회수했습니다. [공식] ([BleepingComputer, NVIDIA driver flaws in NHN Cloud hypervisor breach (2026.12.7)](https://bleepingcomputer.com/news/security/hackers-exploit-nvidia-driver-flaws-in-nhn-cloud-hypervisor-breach))
- BleepingComputer는 실제 악용된 취약점(CVE)은 아직 특정되지 않았다고 전했습니다. [보도] ([BleepingComputer, NVIDIA driver flaws in NHN Cloud hypervisor breach (2026.12.7)](https://bleepingcomputer.com/news/security/hackers-exploit-nvidia-driver-flaws-in-nhn-cloud-hypervisor-breach))
- 공격에 AI 침투 테스트 도구 '아르텍스(ARTEX)'가 쓰였을 가능성이 거론됩니다. [추정] ([연합뉴스, NHN페이코 해킹의 경고…클라우드 뚫리면 고객사도 위험 (2026.12.9)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1451355))
- 기아 내부망은 직접 뚫리지 않았고, NHN커머스는 관련 인증정보를 모두 교체했습니다. [공식] ([머니투데이, 기아샵 고객 90만 명 정보 유출 (2026.12.11)](https://www.mt.co.kr/en/industry/2026/12/11/2026121117270828822))

## 3. 재발 방지 점검 포인트

- **클라우드 위탁:** 운영사가 쓰는 클라우드의 패치와 망 분리 현황을 확인합니다.
- **DB 반출:** 8시간 이어진 외부 전송을 잡도록 아웃바운드 트래픽을 감시합니다.
- **침해 통보:** 사업자 통보를 받은 당일 반출 여부를 확인하는 절차를 둡니다. (추정 경로 기준)

## 참고 자료

- 글로벌이코노믹·머니투데이, 기아샵 약 90만 명 유출 (2026.12.11)
- 머니투데이, 기아샵 고객 90만 명 정보 유출 (2026.12.11): https://www.mt.co.kr/en/industry/2026/12/11/2026121117270828822
- 세계일보(연합), 광주서 판교로 침해 확산 (2026.12.9): https://www.segye.com/newsView/20261209501966
- 연합뉴스, NHN페이코 해킹의 경고…클라우드 뚫리면 고객사도 위험 (2026.12.9): https://www.koreancenter.or.kr/news/articleView.html?idxno=1451355
- BleepingComputer, NVIDIA driver flaws in NHN Cloud hypervisor breach (2026.12.7): https://bleepingcomputer.com/news/security/hackers-exploit-nvidia-driver-flaws-in-nhn-cloud-hypervisor-breach
- 데일리시큐, NHN클라우드, 해킹 사고 공지 정정…GPU 취약점 내용 삭제·고객사 개인정보 유출 확인 (2026.12.20): https://www.dailysecu.com/news/articleView.html?idxno=210377

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
