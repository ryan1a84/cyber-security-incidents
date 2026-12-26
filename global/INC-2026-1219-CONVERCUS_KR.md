# [사고 기록] Convercus (멤버십 플랫폼, 독일)

> 한 줄 요약: toom·INTERSPORT·EURONICS·OBI 등 멤버십 회원 정보. 멤버십 플랫폼 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1219-CONVERCUS |
| 대상 | Convercus (멤버십 플랫폼, 독일) |
| 구분 | 해외 |
| 발생일 | 12.19 탐지 |
| 공개일 | 12.19 |
| 유형 | 공급망 |
| 피해 | toom·INTERSPORT·EURONICS·OBI 등 멤버십 회원 정보 |
| 원인 | 멤버십 플랫폼 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 여러 유통사의 회원 카드·쿠폰을 운영하는 뮌헨의 Convercus가 12.19 플랫폼 무단 접근을 탐지해 당일 내렸습니다. 자료는 복사된 것으로 전해졌습니다. [보도]
- toom은 이름·카드번호, INTERSPORT는 이름·주소·이메일·생년월일·전화번호가 유출됐습니다. EURONICS 앱 이용자도 영향받았을 수 있고, OBI는 쿠폰 기능만 제한됐다고 밝혔습니다. [보도]
- 총 피해 인원은 공개되지 않았습니다. [보도]

## 2. 공격 기법

- 멤버십 운영사 한 곳이 뚫려 여러 유통사 회원 정보가 함께 노출됐습니다. [보도] ([t-online, Datenleck trifft Toom, Obi und Intersport (2026.12)](https://www.t-online.de/digital/aktuelles/id_101590788/cyber-angriff-datenleck-trifft-toom-obi-euronics-und-intersport.html))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([t-online, Datenleck trifft Toom, Obi und Intersport (2026.12)](https://www.t-online.de/digital/aktuelles/id_101590788/cyber-angriff-datenleck-trifft-toom-obi-euronics-und-intersport.html))
- 찾아본 곳: t-online.

## 3. 재발 방지 점검 포인트

- **SaaS 고객 격리:** 한 고객사나 공용 도구가 뚫려도 다른 고객사 자료로 넘어가지 못하게 테넌트별 키와 저장소를 나눕니다.
- **위탁사 데이터 최소화:** 외부 업체에 넘기는 고객 항목을 업무에 꼭 필요한 것으로 줄이고, 끝난 데이터는 삭제 확인서를 받습니다.
- **연동 즉시 차단:** 협력사 침해가 알려지면 API 키·연동 계정을 바로 끊고 재발급하는 절차와 담당자를 정해 둡니다.

## 참고 자료

- t-online, Datenleck trifft Toom, Obi und Intersport (2026.12.24): https://www.t-online.de/digital/aktuelles/id_101590788/cyber-angriff-datenleck-trifft-toom-obi-euronics-und-intersport.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
