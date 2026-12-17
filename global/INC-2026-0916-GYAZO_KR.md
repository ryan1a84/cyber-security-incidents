# [사고 기록] Gyazo (일본)

> 한 줄 요약: 스크린샷 공유 서비스 DB가 서버 취약점으로 털려 2,362만 명 정보와 세션 ID·X 연동 토큰까지 유출.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0916-GYAZO |
| 대상 | Gyazo (일본) |
| 구분 | 해외 |
| 발생일 | 9.11 |
| 공개일 | 9.16 |
| 유형 | 정보 유출 |
| 피해 | 사용자 2,362만 건·이미지 메타데이터 4.9억 건 유출 |
| 원인 | 서버 취약점 악용으로 DB 접근 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Gyazo는 게임 커뮤니티에서도 많이 쓰는 스크린샷·이미지 공유 서비스입니다. 9월 11일 서버 취약점으로 DB가 털렸고, 다음 날 탐지해 고쳤지만 데이터는 이미 빠져나갔습니다 [공식]. 서비스를 잠시 멈추고 유출된 이미지 ID의 파일 접근을 막았습니다 [공식].

## 2. 공격 기법

- 공격자는 9월 11일 서버 취약점으로 DB에 접근했고, 회사는 12일 이상 징후를 잡아 취약점을 고쳤습니다. [공식] ([BleepingComputer, Gyazo server flaw exploited to steal 23.6 million user records (2026.9)](https://www.bleepingcomputer.com/news/security/gyazo-server-flaw-exploited-to-steal-236-million-user-records/))
- 사용자 기록 약 2,362만 건에는 이메일, 비밀번호 해시, 로그인 세션 ID, X 연동 토큰, 구글 SSO 이메일 등이 들어 있었습니다. [공식] ([BleepingComputer, Gyazo server flaw exploited to steal 23.6 million user records (2026.9)](https://www.bleepingcomputer.com/news/security/gyazo-server-flaw-exploited-to-steal-236-million-user-records/))
- 이미지 메타데이터 약 4.9억 건(대부분 2019년 1월 이전)엔 업로드 IP, EXIF 위치, OCR 추출 텍스트, 비공개 이미지 암호 해시가 있었고, 이미지 ID만으로 원본에 닿을 수 있어 해당 파일 접근을 막았습니다. [공식] ([BleepingComputer, Gyazo server flaw exploited to steal 23.6 million user records (2026.9)](https://www.bleepingcomputer.com/news/security/gyazo-server-flaw-exploited-to-steal-236-million-user-records/))
- 공식 발표엔 취약점 종류가 없고, 이미지 업로드 서버의 명령 실행 결함이었다는 정리가 있습니다. [보도] ([CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10)](https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026))

## 3. 재발 방지 점검 포인트

- **업로드 서버:** 이미지 처리·업로드 서버를 따로 격리하고 DB 계정 권한을 최소로 둡니다.
- **세션·연동 토큰:** 세션 ID·외부 연동 토큰은 해시하거나 따로 보관하고, 사고 때 일괄 폐기할 수 있게 합니다.
- **ID만으로 원본 접근:** 유출된 이미지 ID만으로 원본을 볼 수 없게 서명 URL을 씁니다.

## 참고 자료

- BleepingComputer, Gyazo server flaw exploited to steal 23.6 million user records (2026.9.18): https://www.bleepingcomputer.com/news/security/gyazo-server-flaw-exploited-to-steal-236-million-user-records/
- Privacy Guides, Data Breach Roundup (Sep 18 - 24, 2026) (2026.9.25): https://www.privacyguides.org/news/2026/09/25/data-breach-roundup-sep-18-24-2026/
- CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
