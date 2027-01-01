# [사고 기록] Beacon CRM 경유 영국 자선단체 (영국)

> 한 줄 요약: 자선단체 1,500여 곳 고객 DB 복사본 반출 추정. 공개 JS 빌드 산출물에 노출된 AWS 액세스 키.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0804-BEACON-CRM |
| 대상 | Beacon CRM 경유 영국 자선단체 (영국) |
| 구분 | 해외 |
| 발생일 | 7.27 |
| 공개일 | 8.4 |
| 유형 | 공급망 |
| 피해 | 자선단체 1,500여 곳 고객 DB 복사본 반출 추정 |
| 원인 | 공개 JS 빌드 산출물에 노출된 AWS 액세스 키 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 영국 자선단체용 CRM SaaS Beacon이 8월 4일 침해를 공개했습니다 [공식]. 전체 고객 데이터(첨부 파일 포함) DB 복사본이 만들어져 읽을 수 있는 형태로 내려받힌 것으로 보이며, 1,500여 고객사 가운데 영향 범위는 특정하지 못했습니다 [공식].

## 2. 공격 기법

- 7월 27일 새벽 1시간 27분 동안 악성 활동이 있었고, AWS 비용 보고서에서 27~28일 데이터 전송 급증이 보였습니다. [공식] ([The Register, AWS key exposed in JavaScript may have lit way to Beacon's charity data (2026.08)](https://www.theregister.com/security/2026/08/13/aws-key-exposed-in-javascript-may-have-lit-way-to-beacons-charity-data/5287303))
- 회사는 '공개 JavaScript 빌드 산출물에 노출됐을 수 있는' AWS 액세스 키를 가장 유력한 원인으로 봤습니다. [공식] ([The Register, AWS key exposed in JavaScript may have lit way to Beacon's charity data (2026.08)](https://www.theregister.com/security/2026/08/13/aws-key-exposed-in-javascript-may-have-lit-way-to-beacons-charity-data/5287303))
- 저장 데이터는 암호화돼 있었지만 탈취 키 권한으로 복호화된 상태로 꺼낼 수 있었던 것으로 보이며, AWS 안에 지속성 장치는 없었다고 했습니다. [공식] ([The Register, AWS key exposed in JavaScript may have lit way to Beacon's charity data (2026.08)](https://www.theregister.com/security/2026/08/13/aws-key-exposed-in-javascript-may-have-lit-way-to-beacons-charity-data/5287303))
- 몰리 로즈 재단·잉글리시 내셔널 발레단·셰필드 병원 자선단체 등이 피해를 공지했고, 자선위원회에도 중대 사고 신고가 이어졌습니다. [보도] ([The Register, AWS key exposed in JavaScript may have lit way to Beacon's charity data (2026.08)](https://www.theregister.com/security/2026/08/13/aws-key-exposed-in-javascript-may-have-lit-way-to-beacons-charity-data/5287303))

## 3. 재발 방지 점검 포인트

- **빌드 파이프라인:** 프런트엔드 번들에 클라우드 키가 들어가지 않도록 배포 전 시크릿 스캔을 걸고, 클라이언트에는 임시 자격증명만 씁니다.
- **키 권한:** 앱용 키에서 DB 스냅샷·전체 내보내기 권한을 빼고, 대량 전송·스냅샷 생성 시 비용·로그 경보를 둡니다.
- **고객사:** CRM에 둔 첨부 파일·민감 항목을 줄이고 위탁사 사고 시 대응 절차를 정합니다.

## 참고 자료

- The Register, AWS key exposed in JavaScript may have lit way to Beacon's charity data (2026.08.13): https://www.theregister.com/security/2026/08/13/aws-key-exposed-in-javascript-may-have-lit-way-to-beacons-charity-data/5287303

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
