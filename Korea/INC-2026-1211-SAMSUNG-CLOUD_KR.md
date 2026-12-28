# [사고 기록] 삼성전자 (클라우드 업무 시스템)

> 한 줄 요약: 이름·휴대전화번호 등 1,625건, 업무 문서 10GB 이상(보도). 협력사 소스코드 저장소에서 탈취한 인증서로 업무 클라우드 접속.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1211-SAMSUNG-CLOUD |
| 대상 | 삼성전자 (클라우드 업무 시스템) |
| 구분 | 국내 |
| 발생일 | 12.6~12.8 |
| 공개일 | 12.11 |
| 유형 | 공급망(위탁사) |
| 피해 | 이름·휴대전화번호 등 1,625건, 업무 문서 10GB 이상(보도) |
| 원인 | 협력사 소스코드 저장소에서 탈취한 인증서로 업무 클라우드 접속 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-28 |

## 1. 사건 개요

- 협력사를 먼저 뚫어 얻은 권한으로 고객사 업무 시스템 진입 [보도]
- 12.6~12.8: 반도체(DS)부문 업무용 클라우드에 외부인이 접속했습니다. 12.9 유출을 알고 12.11 개인정보위에 신고했습니다. [보도]
- 12.27: 의원실이 받은 개인정보위 자료로 규모가 알려졌습니다. 휴대전화 975건, 회사 전화 642건 등 1,625건입니다. 개인정보위가 조사하고 있습니다. [보도]
- 12.11에 보도된 문서 유출과 시기·경로가 같아 한 사고로 적었습니다. 두 건이 같다고 확인한 보도는 못 찾았습니다. [추정]
- 협력사 계정에 공유 폴더 접근이 열려 있으면 고객사 본망을 건드리지 않고도 문서를 가져갈 수 있습니다.
- LG CNS 클라우드 PC 관리서버 건과 같은 '관리·위탁 경로' 유형입니다. 두 사고의 연관성은 보도되지 않았습니다 [추정].

## 2. 공격 기법

- 뚫린 협력사는 삼성 직원용 업무 클라우드를 관리하는 국내 업체입니다. [보도] ([Tech-ish, Samsung internal files hacked via cloud contractor (2026.12.13)](https://tech-ish.com/2026/12/13/samsung-internal-files-hacked-cloud-contractor/))
- 협력사가 가진 정상 접속 권한을 탈취해 삼성 업무 클라우드에 들어갔습니다. [보도] ([Android Headlines, Samsung cloud partner breach (2026.12.11, IT조선 인용)](https://www.androidheadlines.com/2026/12/samsung-cloud-partner-breach-internal-documents.html))
- 공격자는 협력사 소스코드 저장소에서 삼성 시스템 접속용 인증서를 빼냈습니다. 그 인증서로 문서 공유 플랫폼에 들어가 파일을 내려받았습니다. 삼성은 인증서를 바꾸고 외부 접속을 막았습니다. [보도] ([보안뉴스, 삼성전자 협력사 해킹에 개인정보 1,600여 건 유출 (2026.12.27)](https://www.boannews.com/news/articleView.html?idxno=148255))
- 유출 규모는 업무 문서 수천 건, 수십 GB로 추정됩니다(조선 보도 기준). [보도] ([Tech-ish, Samsung internal files hacked via cloud contractor (2026.12.13)](https://tech-ish.com/2026/12/13/samsung-internal-files-hacked-cloud-contractor/))
- 삼성은 침입 시점·협력사명·파일 내용을 밝히지 않고 경위를 조사 중입니다. [공식] ([Tech-ish, Samsung internal files hacked via cloud contractor (2026.12.13)](https://tech-ish.com/2026/12/13/samsung-internal-files-hacked-cloud-contractor/))

## 3. 재발 방지 점검 포인트

- **협력사 저장소:** 인증서와 개인 키가 소스코드에 섞여 있는지 자동으로 검사하고, 찾으면 바로 폐기합니다.
- **위탁사 접속:** 업무 클라우드 관리 협력사 계정에 MFA와 접속 IP 제한을 겁니다.
- **문서 반출:** 협력사 계정의 대량 문서 다운로드를 실시간 경보로 잡습니다.
- **공유 폴더:** 관리 협력사 계정에서 업무 문서 공유 폴더 권한을 뺍니다.

## 참고 자료

- Tech-ish, Samsung internal files hacked via cloud contractor (2026.12.13): https://tech-ish.com/2026/12/13/samsung-internal-files-hacked-cloud-contractor/
- Android Headlines, Samsung cloud partner breach (2026.12.11, IT조선 인용): https://www.androidheadlines.com/2026/12/samsung-cloud-partner-breach-internal-documents.html
- 보안뉴스, 삼성전자 협력사 해킹에 개인정보 1,600여 건 유출 (2026.12.27): https://www.boannews.com/news/articleView.html?idxno=148255
- today-leaked, 삼성전자 DS부문 유출 정리 (2026.12.27, 한겨레 보도 인용): https://today-leaked.web.app/breach/samsung-electronics-ds-2026-12/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
