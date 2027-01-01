# [사고 기록] 블리자드 (스타크래프트2 아케이드, 미국)

> 한 줄 요약: 아케이드 목록만 열어도 이용자 PC에 악성 파일 저장, 실행 증거 없음. 맵 아이콘 자리에 악성 파일을 넣어 맵 게시.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1223-BLIZZARD-SC2-ARCADE |
| 대상 | 블리자드 (스타크래프트2 아케이드, 미국) |
| 구분 | 해외 게임사 |
| 발생일 | 12.21 |
| 공개일 | 12.23 |
| 유형 | 악성 파일 유포 |
| 피해 | 아케이드 목록만 열어도 이용자 PC에 악성 파일 저장, 실행 증거 없음 |
| 원인 | 맵 아이콘 자리에 악성 파일을 넣어 맵 게시 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 배포 무결성 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-31 |

## 1. 사건 개요

- 12.21~12.22: 악성 파일이 든 맵 7개가 미국·유럽·한국 서버에 올라왔습니다. 백신이 배틀넷 캐시 폴더에서 Bladabindi·WannaCrypt를 잡았습니다. [보도]
- 12.23(한국 시각 12.24): 블리자드가 맵 게시를 멈추고 계정을 정지했습니다. 맵도 지웠습니다. 실행된 증거는 없다고 했습니다. [공식]
- SOOP은 GSL CK 8회차를 미뤘습니다. 12.30까지 맵 게시는 다시 열리지 않았습니다. [보도]

## 2. 공격 기법

- 게임은 맵이 목록에 보이는 순간 아이콘을 내려받습니다. 파일 종류와 크기를 확인하지 않아 286MB짜리도 받았습니다. [보도] ([AI Game Dev, StarCraft II Arcade Malware (2026.12)](https://ai-game.dev/blog/starcraft-2-arcade-malware-map-images))
- 게시된 해시와 파일이 맞는지만 봤습니다. 올린 파일이 악성이면 그대로 통과합니다. [보도] ([AI Game Dev, StarCraft II Arcade Malware (2026.12)](https://ai-game.dev/blog/starcraft-2-arcade-malware-map-images))
- 계정 6개가 파일 15개를 올렸습니다. 13개는 워너크라이 실행 파일, 1개는 원격제어 악성코드였습니다. [보도] ([AI Game Dev, StarCraft II Arcade Malware (2026.12)](https://ai-game.dev/blog/starcraft-2-arcade-malware-map-images))
- 찾아본 곳: 블리자드 포럼, Inven Global, 게임와이, AI Game Dev, pwn.watch. 커뮤니티 연구자 Talv의 원 보고서는 열리지 않음.

## 3. 재발 방지 점검 포인트

- **UGC 업로드:** 이미지는 서버에서 디코딩해 다시 만든 파일만 배포합니다. 형식·크기 제한도 겁니다.
- **클라이언트:** 내려받은 파일의 앞부분(매직 바이트)을 확인하고 맞지 않으면 저장하지 않습니다.
- **이용자:** 백신이 잡은 캐시 파일은 열지 말고 지웁니다.

## 참고 자료

- 블리자드, Map Publishing Disabled (2026.12.24 UTC): https://us.forums.blizzard.com/en/sc2/t/map-publishing-disabled/33305
- Inven Global, Arcade map publishing stays disabled (2026.12.30): https://www.invenglobal.com/articles/30663/starcraft-ii-arcade-map-publishing-stays-disabled-a-week-after-malware-scare
- 게임와이, 스타2 맵 게시 또 중단 (2026.12.25): https://www.gamey.kr/news/articleView.html?idxno=3020549
- AI Game Dev, StarCraft II Arcade Malware (2026.12): https://ai-game.dev/blog/starcraft-2-arcade-malware-map-images
- pwn.watch, StarCraft II Arcade malware (2026.12.29): https://pwn.watch/i/starcraft-2-arcade-malware-map-publishing-disabled-dec-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장 게임 표
