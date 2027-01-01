# [사고 기록] Inovim 경유 플랑드르 지자체 80여 곳 이상 (벨기에)

> 한 줄 요약: 약 120만 명 주장(국가등록번호·eID·IBAN). 재활용센터 SW 공급사 저장 서버 관리 페이지 노출·약한 비밀번호, MFA 없음.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1125-INOVIM-FLANDERS |
| 대상 | Inovim 경유 플랑드르 지자체 80여 곳 이상 (벨기에) |
| 구분 | 해외 |
| 발생일 | 11.6~11.14 |
| 공개일 | 11.25 |
| 유형 | 공급망 |
| 피해 | 약 120만 명 주장(국가등록번호·eID·IBAN) |
| 원인 | 재활용센터 SW 공급사 저장 서버 관리 페이지 노출·약한 비밀번호, MFA 없음 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 플랑드르 지자체 재활용센터의 공통 IT 공급사(Inovim) 서버 하나로 여러 지자체 주민 데이터가 빠져나갔습니다 [보도].
- 보안업체 Secutec은 82개, 뒤에 120개 이상 지자체와 약 120만 명을 추정했습니다 [주장]. 공식 집계는 확인하지 못했습니다.

## 2. 공격 기법

- 공급사가 저장 서버 관리 페이지를 인터넷에 열어 두었고, 약한 관리자 비밀번호만 있고 MFA가 없었습니다(SOCRadar 분석). [보도] ([Cyber3Lab, Behind the Hack: How One Recycling Park Server Leaked the Data of 1.2 Million Flemish People (2026.12)](https://www.cyber3lab.be/en/news/behind-the-hack-recycling-park-server-1-2-million-flemish-people))
- 한 서버에 여러 고객 폴더가 분리 없이 있었고 파일은 암호화돼 있지 않아, 자격증명 하나로 모든 지자체 폴더에 닿았습니다. [보도] ([Cyber3Lab, Behind the Hack: How One Recycling Park Server Leaked the Data of 1.2 Million Flemish People (2026.12)](https://www.cyber3lab.be/en/news/behind-the-hack-recycling-park-server-1-2-million-flemish-people))
- 공격자는 DeepSeek 기반 AI 에이전트로 11월 6~14일 명령 1,801개를 내렸습니다(SOCRadar 분석). [보도] ([Cyber3Lab, Behind the Hack: How One Recycling Park Server Leaked the Data of 1.2 Million Flemish People (2026.12)](https://www.cyber3lab.be/en/news/behind-the-hack-recycling-park-server-1-2-million-flemish-people))
- 유출 항목은 이름, 주소, 생년월일, 국가등록번호, 신분증 번호, IBAN, 일부 차량번호입니다. [보도] ([The Brussels Times, Over 100 Belgian municipalities now exposed to cyberattack (2026.11)](https://www.brusselstimes.com/2427814/over-100-belgian-municipalities-now-exposed-to-cyberattack))

## 3. 재발 방지 점검 포인트

- **공급사 서버:** 저장 장비 관리 페이지를 인터넷에서 내리고 관리자 계정에 MFA를 겁니다.
- **고객 분리:** 공급사 서버에서 지자체별 폴더를 별도 자격증명·암호화로 분리하도록 계약에 넣습니다.
- **보유 항목:** 재활용센터 출입에 국가등록번호·IBAN이 정말 필요한지 따져 줄입니다.

## 참고 자료

- Cyber3Lab, Behind the Hack: How One Recycling Park Server Leaked the Data of 1.2 Million Flemish People (2026.12): https://www.cyber3lab.be/en/news/behind-the-hack-recycling-park-server-1-2-million-flemish-people
- The Brussels Times, Over 100 Belgian municipalities now exposed to cyberattack (2026.11.28): https://www.brusselstimes.com/2427814/over-100-belgian-municipalities-now-exposed-to-cyberattack

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
