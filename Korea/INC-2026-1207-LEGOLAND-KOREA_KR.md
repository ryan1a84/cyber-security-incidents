# [사고 기록] 레고랜드 코리아 리조트

> 한 줄 요약: 고객 성명·주소·입장권 바코드, 규모 미공개. 예약시스템 운영사(액세소) 티켓팅 시스템 추가 비인가 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1207-LEGOLAND-KOREA |
| 대상 | 레고랜드 코리아 리조트 |
| 구분 | 국내 |
| 발생일 | 11.22 |
| 공개일 | 12.7 |
| 유형 | 공급망(위탁사) |
| 피해 | 고객 성명·주소·입장권 바코드, 규모 미공개 |
| 원인 | 예약시스템 운영사(액세소) 티켓팅 시스템 추가 비인가 접근 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-15 |

## 1. 사건 개요

- 예약시스템 운영사(액세소) 티켓팅 시스템 추가 비인가 접근
- 11.14 1차 액세소 해킹, 연간이용권 정보 조회 [보도]
- 11.22 추가 비인가 접근, 12.3 운영사 통보로 인지 [보도]
- 12.6 개별 이메일, 12.7 홈페이지 추가 공지 [공식]

### 연쇄 피해·후속 공지

- 11.17: 같은 운영사 액세소(Accesso) 티켓팅 시스템 침해로 씨라이프 부산 아쿠아리움도 일부 연간이용권 고객의 성명·암호화된 생년월일·주소·이메일·전화번호·바코드 번호가 조회됐다고 안내했습니다. [보도]

## 2. 공격 기법

- 제3자가 액세소 티켓팅 플랫폼의 취약점을 악용해 접근했다고 레고랜드 재팬이 밝혔습니다. [공식] ([Australasian Leisure Management, accesso reports cyber security incident (2026.12.4)](https://www.ausleisure.com.au/news/accesso-reports-cyber-security-incident-with-potential-implications-for-attractions-operators))
- 액세소는 취약점 수정, 보안 조치 추가, 외부 전문업체 조사를 진행했다고 전해졌습니다. [보도] ([Australasian Leisure Management, accesso reports cyber security incident (2026.12.4)](https://www.ausleisure.com.au/news/accesso-reports-cyber-security-incident-with-potential-implications-for-attractions-operators))
- 11월 15일 레고랜드 재팬, 11월 16일 레고랜드 코리아·씨라이프 부산이 통보받았습니다. [보도] ([Australasian Leisure Management, accesso reports cyber security incident (2026.12.4)](https://www.ausleisure.com.au/news/accesso-reports-cyber-security-incident-with-potential-implications-for-attractions-operators))
- 같은 플랫폼에서 레고랜드 재팬 연간이용권 고객 약 15만 명의 정보와 바코드 번호가 노출됐습니다. [보도] ([ScanNetSecurity, レゴランド・ジャパン年間パスポート購入者の個人情報漏えい (2026.11.30)](https://scan.netsecurity.ne.jp/article/2026/11/30/56927.html))
- 액세소는 8월 3일에도 내부 시스템 일부 비인가 접근을 공시했지만 이번 건과의 연관성은 미공개입니다. [보도] ([Australasian Leisure Management, accesso reports cyber security incident (2026.12.4)](https://www.ausleisure.com.au/news/accesso-reports-cyber-security-incident-with-potential-implications-for-attractions-operators))

## 3. 재발 방지 점검 포인트

- **예약 위탁사:** 티켓팅 플랫폼의 취약점 수정 결과를 위탁사에 확인받습니다.
- **위탁사 통보:** 1차 침해 통보 뒤 추가 접근이 없는지 함께 추적합니다.
- **입장권 바코드:** 유출된 연간이용권 바코드를 재발급해 무효화합니다.

## 참고 자료

- 데일리시큐, 레고랜드 코리아, 추가 해킹 피해 확인…입장권 바코드 노출 (2026.12.7): https://www.dailysecu.com/news/articleView.html?idxno=210047
- 데일리시큐, 레고랜드 코리아 고객정보 유출…예약시스템 운영사 해킹 (2026.11.17): https://www.dailysecu.com/news/articleView.html?idxno=209568
- Australasian Leisure Management, accesso reports cyber security incident (2026.12.4): https://www.ausleisure.com.au/news/accesso-reports-cyber-security-incident-with-potential-implications-for-attractions-operators
- ScanNetSecurity, レゴランド・ジャパン年間パスポート購入者の個人情報漏えい (2026.11.30): https://scan.netsecurity.ne.jp/article/2026/11/30/56927.html
- 데일리시큐, 씨라이프 부산 아쿠아리움 고객정보 유출…예약시스템 운영사 해킹 (2026.11.17): https://www.dailysecu.com/news/articleView.html?idxno=209575
- 디지털데일리, 레고랜드 연간회원 정보 털렸다…"발생 시점·피해 규모 확인 중" (2026.11.17): https://www.ddaily.co.kr/page/view/2026111710470743944

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
