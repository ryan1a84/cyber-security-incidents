# [사고 기록] 라시오타시 홈페이지 (지방정부, 프랑스)

> 한 줄 요약: 시 홈페이지 첫 화면 변조, 정보 유출 여부 확인 중. 홈페이지 침입, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1225-LA-CIOTAT |
| 대상 | 라시오타시 홈페이지 (지방정부, 프랑스) |
| 구분 | 해외 |
| 발생일 | 12.25경 |
| 공개일 | 12.25 |
| 유형 | 웹 변조 |
| 피해 | 시 홈페이지 첫 화면 변조, 정보 유출 여부 확인 중 |
| 원인 | 홈페이지 침입, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 성탄절 무렵 프랑스 남부 라시오타시 홈페이지 첫 화면이 성탄 인사 문구로 바뀌었습니다. 홈페이지는 12.26 오전 9시 25분에 복구됐습니다. [보도]
- 시는 사이버 공격을 받은 것으로 보인다며, 공격자 이름으로 오는 메일을 열지 말라고 주민에게 당부했습니다. 정보 유출은 아직 확인하지 않았습니다. [보도]
- 공격자는 11GB 이상을 훔쳤다고 주장합니다. 파일 목록을 본 FrenchBreaches는 신분증·여권·체류증을 가리키는 파일 이름 824개와 주차 정기권 신청 자료가 있다고 전했습니다. [주장]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Clubic, La Ciotat demande à ses habitants de ne pas ouvrir les e-mails du pirate présumé de son site, qui dit avoir volé 11 Go de données (2026.12)](https://www.clubic.com/actualite-645799-la-ciotat-cyberattaque-mairie-email-kezuraa-ne-pas-ouvrir.html))
- 찾아본 곳: Clubic(시 공지 인용). ICI, CNews 기사는 열지 못함.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 경로가 나오기 전까지 홈페이지 관리 화면 접속을 내부망으로 제한하고 플러그인·관리자 계정을 점검합니다.
- **첨부 신분증 분리:** 민원 신청 때 받은 신분증 사본은 웹 서버에 남기지 말고 별도 저장소로 옮긴 뒤 처리 후 지웁니다.

## 참고 자료

- Clubic, La Ciotat demande à ses habitants de ne pas ouvrir les e-mails du pirate présumé de son site, qui dit avoir volé 11 Go de données (2026.12.26): https://www.clubic.com/actualite-645799-la-ciotat-cyberattaque-mairie-email-kezuraa-ne-pas-ouvrir.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
