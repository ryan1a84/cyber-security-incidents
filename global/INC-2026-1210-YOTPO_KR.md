# [사고 기록] Yotpo (쇼핑몰 리뷰·마케팅 SaaS, 미국·이스라엘)

> 한 줄 요약: Barnes & Noble·IKEA 등 여러 유통사 고객 이름·이메일·주문 정보. Yotpo 내부 데이터 시스템 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1210-YOTPO |
| 대상 | Yotpo (쇼핑몰 리뷰·마케팅 SaaS, 미국·이스라엘) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.10 |
| 유형 | 정보 유출 |
| 피해 | Barnes & Noble·IKEA 등 여러 유통사 고객 이름·이메일·주문 정보 |
| 원인 | Yotpo 내부 데이터 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-28 |

## 1. 사건 개요

- Yotpo는 12월 10일 제3자가 데이터 접근을 주장한다고 고객사에 알렸고, 12일 피해 고객사에 개별 통지했으며, 14일 무단 접근을 차단했다고 밝혔습니다. [공식]
- 쇼핑몰에 따라 구매자 이름·이메일·전화번호와 주문·상품 정보가 포함됩니다. Yotpo는 피해 쇼핑몰 수와 인원을 밝히지 않았습니다. [공식]
- Barnes & Noble·Paper Source, 영국 Filter by Molly-Mae, 핀란드 Lumene, 호주 Kmart, IKEA, Kathmandu·Rip Curl, 리버풀 FC 온라인몰 등이 영향을 받았습니다. Yotpo는 100개국 3만 5천여 브랜드가 쓰는 서비스입니다. [보도]
- 일본에서는 카시오가 최대 135만 867건, 도스파라가 이메일 약 90만 건의 유출 가능성을 알렸습니다. [보도]
- 이케아 일본법인도 12.25 IKEA Family 회원 이름·이메일 약 288만 건의 유출 가능성을 알렸습니다. 리뷰 관리 위탁사가 침해됐다는 보도이며 업체 이름은 나오지 않아 Yotpo로 추정했습니다. [추정]

## 2. 공격 기법

- 제3자가 Yotpo 내부 데이터 시스템에 들어가 고객사 데이터를 내려받았습니다. [보도] ([CTech, Yotpo breach exposes customer data at Barnes & Noble and retailers across Europe (2026.12)](https://www.calcalistech.com/ctechnews/article/esivr5cyu))
- Yotpo는 고객사에 API 키 교체를 권했습니다. 12월 17일에는 이용 기업 전체에 MFA를 의무화했습니다. 키가 침해 경로였는지는 밝히지 않았습니다. [공식] ([Yotpo, Notice of Security Incident (2026.12)](https://www.yotpo.com/blog/notice-of-security-incident/))
- 침투 방법·취약점 종류는 미공개입니다. [공식] ([Yotpo, Notice of Security Incident (2026.12)](https://www.yotpo.com/blog/notice-of-security-incident/))
- 찾아본 곳: Yotpo 공지, CTech, The Star, BleepingComputer.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** Yotpo를 쓰는 쇼핑몰은 API 시크릿과 로열티 API 키를 바로 교체하고 연동 권한을 점검합니다.
- **리뷰 업체 전달 항목 축소:** 리뷰 요청에 필요 없는 전화번호와 상세 주문 내역은 외부 업체에 보내지 않습니다.
- **주문 사칭 피싱 대비:** 실제 주문 정보를 인용한 피싱에 대비해 고객 공지와 상담 응대 문구를 미리 준비합니다.

## 참고 자료

- Yotpo, Notice of Security Incident (2026.12.14): https://www.yotpo.com/blog/notice-of-security-incident/
- CTech, Yotpo breach exposes customer data at Barnes & Noble and retailers across Europe (2026.12.15): https://www.calcalistech.com/ctechnews/article/esivr5cyu
- The Star, Global data breach snares some of the world's biggest brands (2026.12.24): https://www.thestar.com.my/tech/tech-news/2026/12/24/global-data-breach-snares-some-of-the-worlds-biggest-brands
- ITmedia, ドスパラに不正アクセス (2026.12.24): https://www.itmedia.co.jp/news/article/2612/24/2000004366/
- 정보유출 정리.site, 이케아 재팬 (2026.12.26, 닛케이 보도 인용): https://jouhourouei.clipmaster.jp/cases/c59c18fb96f6010e

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
