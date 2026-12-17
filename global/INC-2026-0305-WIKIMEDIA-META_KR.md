# [사고 기록] 위키미디어 재단 Meta-Wiki (미국)

> 한 줄 요약: 악성 사용자 스크립트가 권한 있는 계정에서 실행돼 전역 JS를 감염시키고 23분간 문서를 변조.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0305-WIKIMEDIA-META |
| 대상 | 위키미디어 재단 Meta-Wiki (미국) |
| 구분 | 해외 |
| 발생일 | 3.5 |
| 공개일 | 3.5 |
| 유형 | 웹 변조 |
| 피해 | 문서 약 3,996개 변조, 사용자 85명 스크립트 교체 |
| 원인 | 휴면 악성 사용자 스크립트가 직원 계정으로 실행돼 전역 JS 감염 |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 배포 무결성 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 3월 5일 위키미디어 Meta-Wiki에서 스스로 퍼지는 자바스크립트 웜이 23분 동안 활동했습니다 [공식].
- 편집이 잠시 제한됐고, 재단은 영구 피해나 개인정보 유출 증거는 없다고 밝혔습니다 [공식].

## 2. 공격 기법

- 러시아어 위키백과에 2024년 3월 올라온 사용자 스크립트(test.js)가 실행되면서 전역 자바스크립트 파일이 바뀌었습니다. [보도] ([BleepingComputer, Wikipedia hit by self-propagating JavaScript worm that vandalized pages (2026.3)](https://www.bleepingcomputer.com/news/security/wikipedia-hit-by-self-propagating-javascript-worm-that-vandalized-pages/))
- 편집 이력상 위키미디어 직원 계정이 사용자 스크립트 기능을 시험하다 이 스크립트를 처음 실행한 것으로 보이며, 고의·실수·계정 탈취 여부는 확인되지 않았습니다. [보도] ([BleepingComputer, Wikipedia hit by self-propagating JavaScript worm that vandalized pages (2026.3)](https://www.bleepingcomputer.com/news/security/wikipedia-hit-by-self-propagating-javascript-worm-that-vandalized-pages/))
- 웜은 로그인 사용자의 common.js와 권한이 있으면 전역 MediaWiki:Common.js에 로더를 심고 임의 문서를 고쳤습니다. [보도] ([BleepingComputer, Wikipedia hit by self-propagating JavaScript worm that vandalized pages (2026.3)](https://www.bleepingcomputer.com/news/security/wikipedia-hit-by-self-propagating-javascript-worm-that-vandalized-pages/))
- 재단은 보안 점검 중 휴면 코드가 활성화됐다고 설명했습니다. [공식] ([BleepingComputer, Wikipedia hit by self-propagating JavaScript worm that vandalized pages (2026.3)](https://www.bleepingcomputer.com/news/security/wikipedia-hit-by-self-propagating-javascript-worm-that-vandalized-pages/))

## 3. 재발 방지 점검 포인트

- **권한 계정의 스크립트 실행:** 전역 JS를 고칠 수 있는 계정에서는 다른 사용자가 올린 스크립트를 실행하지 못하게 막습니다. (추정 경로 기준)
- **전역 스크립트 변경 감시:** Common.js 같은 사이트 전체 스크립트 변경은 즉시 경보·검토 대상으로 둡니다.
- **휴면 악성 코드:** 오래된 사용자 스크립트를 주기적으로 검사해 악성 로더를 지웁니다.

## 참고 자료

- BleepingComputer, Wikipedia hit by self-propagating JavaScript worm that vandalized pages (2026.3.5): https://www.bleepingcomputer.com/news/security/wikipedia-hit-by-self-propagating-javascript-worm-that-vandalized-pages/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
