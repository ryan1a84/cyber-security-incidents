# [사고 기록] itch.io (인디 게임 장터, 미국)

> 한 줄 요약: 2015.4 이전 가입 계정 이메일·비밀번호 해시·구매 내역, 소스코드. 구형 서버의 옛 데이터·소스코드 유출, 침투 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1223-ITCH-IO |
| 대상 | itch.io (인디 게임 장터, 미국) |
| 구분 | 해외 게임사 |
| 발생일 | 12.15 |
| 공개일 | 12.23 |
| 유형 | 정보 유출 |
| 피해 | 2015.4 이전 가입 계정 이메일·비밀번호 해시·구매 내역, 소스코드 |
| 원인 | 구형 서버의 옛 데이터·소스코드 유출, 침투 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 자산·데이터 (추정) |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 12.15 공격자가 인디 게임 장터 itch.io의 구형 서버에 들어와 2015년 4월 DB 사본과 2013년 웹사이트 소스코드 사본을 가져갔습니다. 이후 계정과 현재 인프라는 영향이 없습니다. [공식]
- 사용자명, 이메일, 비밀번호 해시, 비회원 구매 내역이 유출됐고, 일부는 IP 주소, 이름, 주소, 판매자 정산 정보도 포함됩니다. [공식]
- 노출된 API 키·로그인 링크·토큰을 폐기하고 약 4만 3천 개 계정의 옛 비밀번호를 막았습니다. [공식]

## 2. 공격 기법

- 사본에 있던 API 키 중 아직 유효한 것으로 일부 계정의 프로필·수익 정보를 읽고, 2015년 이메일 인증 링크로 계정 10개에 들어갔습니다. [공식] ([itch.io, Security incident 2026 (2026.12)](https://itch.io/docs/general/security-incident-2026))
- 옛 구매 575건을 자기 것으로 등록하고 외부 게임 키 일부를 받아 갔습니다. 회사는 이를 되돌렸습니다. [공식] ([itch.io, Security incident 2026 (2026.12)](https://itch.io/docs/general/security-incident-2026))
- 구형 서버에 들어온 방법은 미공개입니다. [공식] ([itch.io, Security incident 2026 (2026.12)](https://itch.io/docs/general/security-incident-2026))
- 찾아본 곳: itch.io 공지, BleepingComputer.

## 3. 재발 방지 점검 포인트

- **구형 서버 정리:** 더 쓰지 않는 서버와 그 안의 옛 DB 사본·소스코드를 목록으로 만들어 폐기합니다.
- **링크·토큰 만료:** 이메일 인증 링크, 로그인 링크, API 키에는 만료 기한을 두고 오래된 것은 일괄 폐기합니다.
- **옛 해시 재처리:** 낮은 강도로 저장된 비밀번호 해시는 강화하거나 다음 로그인 때 재설정하게 합니다.

## 참고 자료

- itch.io, Security incident 2026 (2026.12): https://itch.io/docs/general/security-incident-2026
- BleepingComputer, Game marketplace itch.io discloses data breach affecting early users (2026.12.23): https://www.bleepingcomputer.com/news/security/game-marketplace-itchio-discloses-data-breach-affecting-early-users/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장 게임 표
