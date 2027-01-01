# [사고 기록] GHD Digital (지자체 웹사이트용 일정 플랫폼 i:Create, 캐나다)

> 한 줄 요약: 지자체 여러 곳 일정 구독자 이름·이메일·해시 비밀번호. 구형 일정 플랫폼 애플리케이션 취약점 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1209-GHD-DIGITAL-ICREATE |
| 대상 | GHD Digital (지자체 웹사이트용 일정 플랫폼 i:Create, 캐나다) |
| 구분 | 해외 |
| 발생일 | 11.3 탐지 |
| 공개일 | 12.09 |
| 유형 | 정보 유출 |
| 피해 | 지자체 여러 곳 일정 구독자 이름·이메일·해시 비밀번호 |
| 원인 | 구형 일정 플랫폼 애플리케이션 취약점 악용 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- GHD Digital은 11월 3일 지자체 웹사이트에 쓰이던 구형 일정 플랫폼 i:Create 서버의 비인가 활동을 발견하고 11월 13일 고객 지자체에 알렸습니다. [공식]
- 온타리오주 더럼 지역은 이름, 이메일, 행사 등록 정보, 일부 해시 비밀번호가 노출됐을 수 있다고 공지했습니다. 카드번호는 저장하지 않았습니다. 워털루 지역도 12월 14일 구독자에게 이름과 이메일 노출을 알렸습니다. [공식]
- 브리티시컬럼비아주 랭글리 타운십도 12월 18일 옛 웹사이트 업체의 일정 플랫폼에서 11월 3일 비인가 활동이 있었다며 구독자 364명에게 알렸습니다. 날짜와 플랫폼이 같아 같은 사고로 보입니다. [추정]

## 2. 공격 기법

- 외부인이 애플리케이션 취약점을 악용해 i:Create 서버에 들어가 일정 데이터베이스까지 접근했습니다. [공식] ([Durham Region, Former i:Create Calendar incident (2026.12)](https://www.durham.ca/regional-government/departments/corporate-services/icreate/))
- GHD Digital은 취약점을 제거했다고 밝혔고 구형 시스템은 올해 안에 종료합니다. [보도] ([CBC News(Yahoo News Canada), Usernames and email addresses may have been exposed in data breach, Region of Waterloo warns (2026.12)](https://ca.news.yahoo.com/usernames-email-addresses-may-exposed-184435924.html))
- 찾아본 곳: Durham Region, CBC News(Yahoo News Canada), Aldergrove Star.

## 3. 재발 방지 점검 포인트

- **구형 플랫폼 종료:** 새 웹사이트로 옮긴 뒤에도 남아 있는 옛 일정·양식 서버를 바로 끄고 데이터를 지웁니다.
- **위탁사 통보 기한:** 지자체는 위탁사가 침해를 발견하면 열흘 뒤가 아니라 72시간 안에 알리도록 계약에 넣습니다.

## 참고 자료

- Durham Region, Former i:Create Calendar incident (2026.12.9): https://www.durham.ca/regional-government/departments/corporate-services/icreate/
- CBC News(Yahoo News Canada), Usernames and email addresses may have been exposed in data breach, Region of Waterloo warns (2026.12.14): https://ca.news.yahoo.com/usernames-email-addresses-may-exposed-184435924.html
- Aldergrove Star, 364 affected by 'cybersecurity' incident on Township website (2026.12.22): https://aldergrovestar.com/2026/12/22/364-affected-by-cybersecurity-incident-on-township-website/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
