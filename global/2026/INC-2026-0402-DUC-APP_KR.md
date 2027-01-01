# [사고 기록] Duales (송금 앱 Duc, 캐나다)

> 한 줄 요약: 신분증·여권 등 36만여 파일 노출. 인증 없는 클라우드 저장소.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0402-DUC-APP |
| 대상 | Duales (송금 앱 Duc, 캐나다) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 4.2 |
| 유형 | 정보 노출 |
| 피해 | 신분증·여권·셀피 등 36만여 파일 노출 |
| 원인 | 비밀번호 없는 클라우드 저장소(스테이징) 공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 자산·데이터 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 송금 앱 Duc의 아마존 저장소가 비밀번호 없이 열려 2020년 9월부터 쌓인 본인확인 자료가 그대로 노출됐습니다 [보도]. 보안 연구자가 찾아 TechCrunch에 알렸고, 실제 유출 여부는 확인되지 않았습니다.

## 2. 공격 기법

- 아마존에 둔 저장소(버킷)가 비밀번호 없이 웹 브라우저로 열렸고, 주소도 추측하기 쉬웠습니다. [보도] ([TechCrunch, Money transfer app Duc exposed thousands of driver's licenses and passports to the open web (2026.4.2)](https://techcrunch.com/2026/04/02/canadian-money-transfer-app-duc-expose-drivers-licenses-passports-amazon-server/))
- 2020년 9월부터 매일 쌓인 36만여 파일(신분증·여권·본인확인 셀피, 고객 이름·주소·거래내역 스프레드시트)이 암호화 없이 노출됐습니다. [보도] ([TechCrunch, Money transfer app Duc exposed thousands of driver's licenses and passports to the open web (2026.4.2)](https://techcrunch.com/2026/04/02/canadian-money-transfer-app-duc-expose-drivers-licenses-passports-amazon-server/))
- CEO는 '스테이징 사이트'라고 했지만 실데이터가 왜 있었는지 설명하지 않았고, 접근 로그 보유 여부도 답하지 않았습니다. [보도] ([TechCrunch, Money transfer app Duc exposed thousands of driver's licenses and passports to the open web (2026.4.2)](https://techcrunch.com/2026/04/02/canadian-money-transfer-app-duc-expose-drivers-licenses-passports-amazon-server/))
- TechCrunch 연락 뒤 파일 접근이 막혔고, 캐나다 개인정보보호위원회가 경위 확인에 나섰습니다. [보도] ([TechCrunch, Money transfer app Duc exposed thousands of driver's licenses and passports to the open web (2026.4.2)](https://techcrunch.com/2026/04/02/canadian-money-transfer-app-duc-expose-drivers-licenses-passports-amazon-server/))

## 3. 재발 방지 점검 포인트

- **클라우드 저장소:** 공개 접근 차단(Block Public Access)을 계정 단위로 강제하고 공개 버킷을 정기 점검합니다.
- **테스트 환경:** 스테이징에 실제 신분증·고객 데이터를 두지 않고 가명 데이터로 바꿉니다.
- **접근 기록:** 저장소 접근 로그를 켜 둬야 노출 기간 중 실제 유출 여부를 가릴 수 있습니다.

## 참고 자료

- TechCrunch, Money transfer app Duc exposed thousands of driver's licenses and passports to the open web (2026.4.2): https://techcrunch.com/2026/04/02/canadian-money-transfer-app-duc-expose-drivers-licenses-passports-amazon-server/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
