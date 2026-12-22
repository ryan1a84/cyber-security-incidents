# [사고 기록] 삼성전자 (클라우드 업무 시스템)

> 한 줄 요약: 업무 문서 10GB 이상(보도). 위탁 협력사 접근 권한으로 진입.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1211-SAMSUNG-CLOUD |
| 대상 | 삼성전자 (클라우드 업무 시스템) |
| 구분 | 국내 |
| 발생일 | 미공개 |
| 공개일 | 12.11 |
| 유형 | 공급망(위탁사) |
| 피해 | 업무 문서 10GB 이상(보도) |
| 원인 | 위탁 협력사 접근 권한으로 진입 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-15 |

## 1. 사건 개요

- 협력사를 먼저 뚫어 얻은 권한으로 고객사 업무 시스템 진입 [보도]
- 협력사 계정에 공유 폴더 접근이 열려 있으면 고객사 본망을 건드리지 않고도 문서를 가져갈 수 있습니다.
- LG CNS 클라우드 PC 관리서버 건과 같은 '관리·위탁 경로' 유형입니다. 두 사고의 연관성은 보도되지 않았습니다 [추정].

## 2. 공격 기법

- 뚫린 협력사는 삼성 직원용 업무 클라우드를 관리하는 국내 업체입니다. [보도] ([Tech-ish, Samsung internal files hacked via cloud contractor (2026.12.13)](https://tech-ish.com/2026/12/13/samsung-internal-files-hacked-cloud-contractor/))
- 협력사가 가진 정상 접속 권한을 탈취해 삼성 업무 클라우드에 들어갔습니다. [보도] ([Android Headlines, Samsung cloud partner breach (2026.12.11, IT조선 인용)](https://www.androidheadlines.com/2026/12/samsung-cloud-partner-breach-internal-documents.html))
- 유출 규모는 업무 문서 수천 건, 수십 GB로 추정됩니다(조선 보도 기준). [보도] ([Tech-ish, Samsung internal files hacked via cloud contractor (2026.12.13)](https://tech-ish.com/2026/12/13/samsung-internal-files-hacked-cloud-contractor/))
- 삼성은 침입 시점·협력사명·파일 내용을 밝히지 않고 경위를 조사 중입니다. [공식] ([Tech-ish, Samsung internal files hacked via cloud contractor (2026.12.13)](https://tech-ish.com/2026/12/13/samsung-internal-files-hacked-cloud-contractor/))

## 3. 재발 방지 점검 포인트

- **위탁사 접속:** 업무 클라우드 관리 협력사 계정에 MFA와 접속 IP 제한을 겁니다.
- **문서 반출:** 협력사 계정의 대량 문서 다운로드를 실시간 경보로 잡습니다.
- **공유 폴더:** 관리 협력사 계정에서 업무 문서 공유 폴더 권한을 뺍니다.

## 참고 자료

- Tech-ish, Samsung internal files hacked via cloud contractor (2026.12.13): https://tech-ish.com/2026/12/13/samsung-internal-files-hacked-cloud-contractor/
- Android Headlines, Samsung cloud partner breach (2026.12.11, IT조선 인용): https://www.androidheadlines.com/2026/12/samsung-cloud-partner-breach-internal-documents.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
