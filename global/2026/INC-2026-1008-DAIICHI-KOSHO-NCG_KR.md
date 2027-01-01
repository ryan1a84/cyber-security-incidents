# [사고 기록] 다이이치코쇼 (위탁사 닛폰컬럼비아, 일본)

> 한 줄 요약: 위탁사 닛폰컬럼비아 직원 PC 악성코드로 노래방 고객 863만 건 노출 우려. 감염 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1008-DAIICHI-KOSHO-NCG |
| 대상 | 다이이치코쇼 (위탁사 닛폰컬럼비아, 일본) |
| 구분 | 해외 |
| 발생일 | 10.5 |
| 공개일 | 10.8 |
| 유형 | 정보 유출 |
| 피해 | 노래방 고객 863만·직원 9만 건 노출 우려 |
| 원인 | 개인정보 위탁사 직원 PC 악성코드 감염 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 일본 최대 노래방 기업 다이이치코쇼가 개인정보 처리 위탁사 닛폰컬럼비아 그룹(NCG) 직원 PC의 악성코드 감염을 공개했습니다 [공식].
- 빅에코 등 노래방 체인 고객 약 863만 건과 직원 약 9만 건의 이름·생년월일·전화번호·메일이 노출됐을 수 있습니다 [공식].
- 10월 5일 NCG가 통보했고 다음 날 해당 PC를 격리했습니다. 실제 유출과 포인트 부정 사용은 확인되지 않았습니다 [공식].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- NCG는 비밀번호 등 인증정보를 초기화했고, 다이이치코쇼 자체 시스템은 침해되지 않았다고 했습니다. [공식] ([BleepingComputer, Nippon Columbia malware incident exposes 8.6 million karaoke fan records (2026.10.11)](https://www.bleepingcomputer.com/news/security/nippon-columbia-malware-incident-exposes-86-million-karaoke-fan-records/))
- 악성코드 감염 경로와 종류는 공개되지 않았습니다. [보도] ([BleepingComputer, Nippon Columbia malware incident exposes 8.6 million karaoke fan records (2026.10.11)](https://www.bleepingcomputer.com/news/security/nippon-columbia-malware-incident-exposes-86-million-karaoke-fan-records/))
- 찾아본 곳: 다이이치코쇼 공지를 정리한 Impress Watch·BleepingComputer 보도.

## 3. 재발 방지 점검 포인트

- **위탁사 단말:** 고객 데이터를 다루는 위탁사 PC에 EDR과 데이터 반출 통제를 계약 조건으로 넣습니다.
- **위탁 데이터 범위:** 위탁사가 접근하는 고객 데이터는 업무에 필요한 항목·기간으로 줄입니다.

## 참고 자료

- Impress Watch, 止まらぬ情報漏えい ローソンやスカイチケット、第一興商など (2026.10.9): https://www.watch.impress.co.jp/docs/news/2147072.html
- BleepingComputer, Nippon Columbia malware incident exposes 8.6 million karaoke fan records (2026.10.11): https://www.bleepingcomputer.com/news/security/nippon-columbia-malware-incident-exposes-86-million-karaoke-fan-records/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
