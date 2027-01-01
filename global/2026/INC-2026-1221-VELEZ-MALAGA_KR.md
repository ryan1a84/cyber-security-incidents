# [사고 기록] 벨레스말라가시 (시 홈페이지, 스페인)

> 한 줄 요약: 홈페이지에 악성코드, 약 한 달 중단, 개인정보 접근 여부 미확인. 서버 취약점으로 악성코드 삽입.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1221-VELEZ-MALAGA |
| 대상 | 벨레스말라가시 (시 홈페이지, 스페인) |
| 구분 | 해외 |
| 발생일 | 11.2 |
| 공개일 | 12.21 |
| 유형 | 웹 변조 |
| 피해 | 홈페이지에 악성코드, 약 한 달 중단, 개인정보 접근 여부 미확인 |
| 원인 | 서버 취약점으로 악성코드 삽입 |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 11.2 홈페이지 파일이 바뀌었습니다. 11.16 SNS 제보로 알고 홈페이지를 내렸습니다. [보도]
- 12.15 복구했고 12.21 경위를 밝혔습니다. 11.2~11.16 방문한 아이폰 이용자에게 iOS 업데이트를 권했습니다. [보도]

## 2. 공격 기법

- 공격자는 서버 취약점으로 들어와 악성코드를 심었습니다. 취약점은 나중에 고쳤습니다. [보도] ([AxarquíaPlus, 벨레스말라가시 홈페이지 복구 (2026.12.21)](https://www.axarquiaplus.es/el-ayuntamiento-de-velez-malaga-restablece-su-pagina-web-tras-el-ciberataque-detectado-el-pasado-mes-de-noviembre/))
- 찾아본 곳: AxarquíaPlus.

## 3. 재발 방지 점검 포인트

- **변조 감시:** 홈페이지 파일이 바뀌면 바로 알리게 합니다. 이 건은 2주 동안 몰랐습니다.

## 참고 자료

- AxarquíaPlus, 벨레스말라가시 홈페이지 복구 (2026.12.21): https://www.axarquiaplus.es/el-ayuntamiento-de-velez-malaga-restablece-su-pagina-web-tras-el-ciberataque-detectado-el-pasado-mes-de-noviembre/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
