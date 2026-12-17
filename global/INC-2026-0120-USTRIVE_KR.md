# [사고 기록] UStrive (미국)

> 한 줄 요약: 로그인 사용자가 다른 회원 23.8만 건 조회 가능. GraphQL 인가 누락.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0120-USTRIVE |
| 대상 | UStrive (미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 1.20 |
| 유형 | 정보 노출 |
| 피해 | 회원 23.8만 건(미성년자 포함) 조회 가능 |
| 원인 | GraphQL 엔드포인트 객체 단위 인가 누락 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 비영리 멘토링 사이트 UStrive에서 로그인만 하면 다른 회원 개인정보를 볼 수 있는 결함이 드러났습니다 [보도]. 고교·대학생이 주 이용자라 미성년자 정보도 포함됐습니다.

## 2. 공격 기법

- 아마존에 올린 GraphQL 엔드포인트가 취약해, 로그인 사용자가 브라우저 개발자 도구로 응답만 봐도 다른 회원 데이터를 볼 수 있었습니다. [보도] ([TechCrunch, UStrive security lapse exposed personal data of its users, including children (2026.1)](https://techcrunch.com/2026/01/20/ustrive-security-lapse-exposed-personal-data-of-its-users-including-children/))
- 노출 항목은 이름·이메일·전화번호와 비공개 입력 정보였고, 일부는 성별·생년월일까지 있었습니다. [보도] ([TechCrunch, UStrive security lapse exposed personal data of its users, including children (2026.1)](https://techcrunch.com/2026/01/20/ustrive-security-lapse-exposed-personal-data-of-its-users-including-children/))
- 제보자는 발견 당시 최소 23.8만 건을 확인했습니다. [보도] ([TechCrunch, UStrive security lapse exposed personal data of its users, including children (2026.1)](https://techcrunch.com/2026/01/20/ustrive-security-lapse-exposed-personal-data-of-its-users-including-children/))
- CTO는 조치를 마쳤다고 했지만, 이용자 통지와 부정 열람 확인 여부는 답하지 않았습니다. [보도] ([TechCrunch, UStrive security lapse exposed personal data of its users, including children (2026.1)](https://techcrunch.com/2026/01/20/ustrive-security-lapse-exposed-personal-data-of-its-users-including-children/))

## 3. 재발 방지 점검 포인트

- **GraphQL 인가:** 리졸버마다 요청자와 조회 대상의 관계를 확인하는 객체 단위 인가를 넣습니다.
- **응답 최소화:** 화면에 필요 없는 필드는 응답에서 빼고, 운영 환경 스키마 조회(introspection)를 끕니다.
- **이상 조회 탐지:** 한 계정이 여러 회원 프로필을 연달아 조회하면 경보를 띄웁니다.

## 참고 자료

- TechCrunch, UStrive security lapse exposed personal data of its users, including children (2026.1): https://techcrunch.com/2026/01/20/ustrive-security-lapse-exposed-personal-data-of-its-users-including-children/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
