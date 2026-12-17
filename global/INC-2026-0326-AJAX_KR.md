# [사고 기록] AFC 아약스 (네덜란드)

> 한 줄 요약: 축구 클럽 팬 시스템 취약점으로 시즌권 탈취·출입금지 기록 변경 가능. API와 공유 키가 문제.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0326-AJAX |
| 대상 | AFC 아약스 (네덜란드) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 3.26 |
| 유형 | 정보 유출 |
| 피해 | 팬 수백 명 이메일 열람, 시즌권 이전·출입금지 기록 변경 가능 |
| 원인 | API·공유 키 노출로 팬 데이터 접근 |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 네덜란드 축구 클럽 아약스가 해커가 IT 시스템 일부에 불법 접근했다고 밝혔습니다 [공식].
- 클럽은 이메일 수백 건과 출입금지 대상 20명 미만의 이름·생년월일만 열람됐다고 했지만, RTL 기자는 계정 30만 개 이상을 볼 수 있었다고 주장했습니다 [보도].

## 2. 공격 기법

- 해커가 IT 시스템 취약점을 악용했고, 클럽은 해커 제보를 받은 기자를 통해 문제를 알았습니다. [보도] ([BleepingComputer, Ajax football club hack exposed fan data, enabled ticket hijack (2026.3)](https://www.bleepingcomputer.com/news/security/ajax-football-club-hack-exposed-fan-data-enabled-ticket-hijack/))
- RTL은 API와 공유 키로 팬 데이터에 폭넓게 접근할 수 있었고, 시연에서 VIP 시즌권을 몇 초 만에 다른 사람에게 넘겼다고 보도했습니다. [보도] ([BleepingComputer, Ajax football club hack exposed fan data, enabled ticket hijack (2026.3)](https://www.bleepingcomputer.com/news/security/ajax-football-club-hack-exposed-fan-data-enabled-ticket-hijack/))
- RTL은 시즌권 4만 2천 장과 출입금지 기록 538건을 조작할 수 있었다고 주장했습니다. [주장] ([BleepingComputer, Ajax football club hack exposed fan data, enabled ticket hijack (2026.3)](https://www.bleepingcomputer.com/news/security/ajax-football-club-hack-exposed-fan-data-enabled-ticket-hijack/))

## 3. 재발 방지 점검 포인트

- **공유 키 제거:** 여러 기능이 함께 쓰는 API 키를 없애고, 사용자별 토큰과 객체 단위 권한 검사로 바꿉니다.
- **양도·변경 감사:** 시즌권 양도와 출입금지 기록 변경은 본인 확인을 거치고 대량 변경을 경보로 올립니다.
- **외부 제보:** 기자를 거쳐야 알게 되는 일이 없도록 취약점 신고 창구를 둡니다.

## 참고 자료

- BleepingComputer, Ajax football club hack exposed fan data, enabled ticket hijack (2026.3.26): https://www.bleepingcomputer.com/news/security/ajax-football-club-hack-exposed-fan-data-enabled-ticket-hijack/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
