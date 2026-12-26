# [사고 기록] 오마하시·더글러스 카운티 (네브래스카주, 미국)

> 한 줄 요약: 시·카운티 전산·전화 중단, 데이터 탈취 확인. 공용 IT망의 NemesIIS 취약점 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1214-OMAHA-DOUGLAS-COUNTY |
| 대상 | 오마하시·더글러스 카운티 (네브래스카주, 미국) |
| 구분 | 해외 |
| 발생일 | 12.13 |
| 공개일 | 12.14 |
| 유형 | 랜섬웨어 |
| 피해 | 시·카운티 전산·전화 중단, 데이터 탈취 확인 |
| 원인 | 공용 IT망의 NemesIIS 취약점 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 12월 13일 오마하시와 더글러스 카운티가 함께 쓰는 IT망이 공격받아 인터넷, 전화, 경찰 시스템이 중단됐습니다. 911 긴급 신고는 유지됐습니다. [보도]
- 시장과 카운티 의장은 공동 성명에서 랜섬웨어 공격과 데이터 탈취를 확인했습니다. 오마하 인구는 약 48만 8천 명이며, 어떤 데이터인지는 조사 중입니다. [보도]
- INC 랜섬웨어 그룹은 자신들의 소행이라며 6일 안에 돈을 내지 않으면 공개하겠다고 위협했습니다. [주장]

## 2. 공격 기법

- 시·카운티 IT 담당 기관 DOTComm은 공격자가 Microsoft 프레임워크의 치명 취약점 NemesIIS로 공용 IT망에 들어왔다고 밝혔습니다. [보도] ([News From The States, Omaha cyberattack linked to others targeting state and local governments (2026.12)](https://www.newsfromthestates.com/article/omaha-cyberattack-linked-others-targeting-state-and-local-governments))
- 찾아본 곳: The Record, News From The States.

## 3. 재발 방지 점검 포인트

- **NemesIIS 긴급 패치:** 외부에 열린 IIS 서버를 모두 찾아 패치하고, 패치가 늦은 서버는 침해된 것으로 보고 웹셸을 점검합니다.
- **공용망 구획:** 여러 기관이 함께 쓰는 IT망은 기관별·업무별로 나눠 웹 서버 한 대의 침해가 경찰과 전화까지 번지지 않게 합니다.
- **오프라인 백업:** 공용 서버의 백업을 도메인과 분리해 두고 복구 순서를 훈련합니다.

## 참고 자료

- The Record, City of Omaha confirms ransomware attack as states declare cyber emergencies (2026.12.23): https://therecord.media/omaha-cyberattack-ransomware-nebraska
- News From The States, Omaha cyberattack linked to others targeting state and local governments (2026.12.17): https://www.newsfromthestates.com/article/omaha-cyberattack-linked-others-targeting-state-and-local-governments

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
