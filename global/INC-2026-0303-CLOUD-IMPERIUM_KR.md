# [사고 기록] Cloud Imperium Games (스타 시티즌, 영국)

> 한 줄 요약: 스타 시티즌 개발사 백업 시스템 침해, 이름·생년월일·연락처 유출. 6주 뒤 조용히 공지.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0303-CLOUD-IMPERIUM |
| 대상 | Cloud Imperium Games (스타 시티즌, 영국) |
| 구분 | 해외 게임사 |
| 발생일 | 1.21 |
| 공개일 | 3.3 |
| 유형 | 정보 유출 |
| 피해 | 일부 백업 시스템 읽기 접근, 계정 기본 정보 유출 |
| 원인 | 불법 접근, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- '스타 시티즌' 개발사 Cloud Imperium Games(CIG)가 1월 21일 공격으로 일부 백업 시스템이 읽기 전용으로 접근됐다고 공지했습니다 [공식].
- 공지는 RSI 사이트 첫 화면이나 메일이 아닌 로그인 팝업으로만 나와, 3월 3일 보도 뒤에야 널리 알려졌습니다 [보도].
- 피해 인원은 공개되지 않았습니다. 공개일은 첫 보도 기준이며 공지 게시일은 확인하지 못했습니다 [추정].

## 2. 공격 기법

- 회사는 "체계적이고 정교한 공격"이라고만 했고, 접근은 읽기 전용이었다고 밝혔습니다. [공식] ([PC Gamer, Star Citizen studio suffered a data breach in January and some players aren't happy with the very quiet disclosure (2026.3)](https://pcgamer.com/games/sim/star-citizen-studio-suffered-a-data-breach-in-january-and-some-players-arent-happy-with-the-very-quiet-disclosure-that-only-happened-this-week))
- 유출 항목은 이름·사용자명·생년월일·연락처와 계정 메타데이터이며, 결제 정보와 비밀번호는 영향이 없다고 했습니다. [공식] ([PC Gamer, Star Citizen studio suffered a data breach in January and some players aren't happy with the very quiet disclosure (2026.3)](https://pcgamer.com/games/sim/star-citizen-studio-suffered-a-data-breach-in-january-and-some-players-arent-happy-with-the-very-quiet-disclosure-that-only-happened-this-week))
- 침투 방법·취약점 종류는 미공개입니다. 위탁사 관여 여부와 침해 기간도 밝히지 않았습니다. [보도] ([CyberInsider, Star Citizen players' data compromised in a backup system intrusion (2026.3)](https://cyberinsider.com/star-citizen-players-data-compromised-in-a-backup-system-intrusion/))
- 찾아본 곳: CIG 공지를 다룬 PC Gamer, CyberInsider 보도. [보도] ([CyberInsider, Star Citizen players' data compromised in a backup system intrusion (2026.3)](https://cyberinsider.com/star-citizen-players-data-compromised-in-a-backup-system-intrusion/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 백업 저장소 접근 계정을 운영 계정과 분리하고, 백업 읽기 권한을 최소로 둡니다.
- **통지:** 계정 정보 유출은 로그인 팝업이 아니라 메일·공지로 알리고 공개 시점을 앞당깁니다.

## 참고 자료

- PC Gamer, Star Citizen studio suffered a data breach in January and some players aren't happy with the very quiet disclosure (2026.3.3): https://pcgamer.com/games/sim/star-citizen-studio-suffered-a-data-breach-in-january-and-some-players-arent-happy-with-the-very-quiet-disclosure-that-only-happened-this-week
- CyberInsider, Star Citizen players' data compromised in a backup system intrusion (2026.3.3): https://cyberinsider.com/star-citizen-players-data-compromised-in-a-backup-system-intrusion/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장 게임 표
