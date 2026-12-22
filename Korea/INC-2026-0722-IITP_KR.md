# [사고 기록] 정보통신기획평가원 (개인정보 접속기록관리 시스템 등 5개 시스템)

> 한 줄 요약: 5개 시스템 이용자 정보 일부 유출·삭제, 비밀번호·국가연구자번호 포함. 외주 유지보수 담당자 방화벽 설정 오류로 외부 포트 약 26일 개방.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0722-IITP |
| 대상 | 정보통신기획평가원 (개인정보 접속기록관리 시스템 등 5개 시스템) |
| 구분 | 국내 |
| 발생일 | 6.10 |
| 공개일 | 7.22 |
| 유형 | 외부 노출 포트 통한 침입 |
| 피해 | 5개 시스템 이용자 정보 일부 유출·삭제, 비밀번호·국가연구자번호 포함 |
| 원인 | 외주 유지보수 담당자 방화벽 설정 오류로 외부 포트 약 26일 개방 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 6.10: 개인정보 접속기록관리 시스템 보안 강화 작업 중 외부 접근 포트가 열렸고 7.6까지 약 26일간 노출되는 동안 외부 비정상 접근이 이어졌습니다. [보도]
- 7.22: 접속기록관리 시스템 침해 사실이 공공기관 연쇄 해킹 사례로 보도됐습니다. [보도]
- 8.6: IITP가 e지원·e지매칭·ITFIND·e평가시스템·융자관리시스템 5개 시스템 이용자 정보 일부가 유출·삭제됐다고 알리고 조회 서비스를 열었습니다. 항목은 이름·연락처·이메일·소속·주소·생년월일·아이디·비밀번호·국가연구자번호·경력·학력 등이며 피해 인원은 밝히지 않았습니다. [공식]
- 9.14: 원인은 외주 유지보수 업체 담당자가 차단할 값을 '허용'으로 잘못 넣은 방화벽 설정 오류였고, IITP는 2025년 12월에도 APT 공격으로 직원 직무분장 파일이 유출된 적이 있다고 보도됐습니다. [보도]

## 2. 공격 기법

- 보안 강화 작업 중 외부 접근 포트가 2026.6.10~7.6 약 26일간 열려 있었고 그 사이 외부 비정상 접근이 발생했습니다. [공식] ([디지털투데이, IITP personal data leak: external port opened during security work (2026.8.7)](https://www.digitaltoday.co.kr/en/view/90710/iitp-personal-data-leak-external-port-opened-during-security-work))
- 외주 유지보수 업체 담당자가 방화벽에 차단해야 할 값을 '허용'으로 잘못 입력한 것이 원인이었습니다. [보도] ([M이코노미뉴스, '보안 구멍' IITP, 7개월 만에 또 해킹...평가등급도 하락 (2026.9.14)](https://www.m-economynews.com/mobile/article.html?no=70720))
- 일부 데이터는 유출뿐 아니라 삭제돼 IITP가 복구 작업을 진행했습니다. [공식] ([디지털투데이, IITP personal data leak: external port opened during security work (2026.8.7)](https://www.digitaltoday.co.kr/en/view/90710/iitp-personal-data-leak-external-port-opened-during-security-work))

## 3. 재발 방지 점검 포인트

- **외주 작업 방화벽 변경:** 정책 변경은 승인자 이중 검토와 작업 후 허용 규칙 원복 확인을 의무화해야 합니다.
- **외부 노출 점검:** 외부에서 보이는 포트·서비스를 상시 스캔해 계획에 없는 개방을 당일 잡아내야 합니다.
- **피해 축소:** 접속기록 시스템에서 연동 시스템 원본 데이터로 가는 접근을 최소화하고 삭제 대비 백업을 분리 보관해야 합니다.

## 참고 자료

- 뉴데일리, 공공기관 해킹 관련 기사 (2026.7.22): https://www.newdaily.co.kr/site/data/html/2026/07/22/2026072200038.html
- 디지털투데이, IITP personal data leak: external port opened during security work (2026.8.7): https://www.digitaltoday.co.kr/en/view/90710/iitp-personal-data-leak-external-port-opened-during-security-work
- M이코노미뉴스, '보안 구멍' IITP, 7개월 만에 또 해킹...평가등급도 하락 (2026.9.14): https://www.m-economynews.com/mobile/article.html?no=70720

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장
