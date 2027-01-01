# [사고 기록] 벨기에 국가안보국 VSSE (벨기에)

> 한 줄 요약: 요원 이름·전화번호·이메일 유출. 업무폰 관리 SW(Ivanti EPMM) 취약점 악용 보도.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0619-BELGIUM-VSSE |
| 대상 | 벨기에 국가안보국 VSSE (벨기에) |
| 구분 | 해외 |
| 발생일 | 2025.5 |
| 공개일 | 6.19 |
| 유형 | 정보 유출 |
| 피해 | 요원 이름·전화번호·이메일 유출 |
| 원인 | 업무폰 관리 SW(Ivanti EPMM) 취약점 악용 보도 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 벨기에 민간 정보기관 VSSE 요원의 업무폰 관련 정보가 1년 가까이 새어 나갔습니다 [보도].
- 기밀 정보는 일반 전화망을 타지 않아 무사하다고 보도됐습니다. VSSE는 논평하지 않았습니다 [보도].
- 모바일 관리(MDM) 서버가 정보기관 조직도를 그려 주는 통로가 됐습니다 [추정].

## 2. 공격 기법

- 6월 19일 RTBF 보도로 알려졌고, 공격은 2025년 5월부터 2026년 봄까지 이어졌습니다. [보도] ([Brussels Times, GSM data from State Security agents hacked (2026.6)](https://www.brusselstimes.com/2200967/gsm-data-from-state-security-agents-hacked))
- 공격자는 요원 업무폰 보안을 맡은 외부 업체 소프트웨어에 침투했습니다. [보도] ([Brussels Times, GSM data from State Security agents hacked (2026.6)](https://www.brusselstimes.com/2200967/gsm-data-from-state-security-agents-hacked))
- 해당 소프트웨어는 VSSE가 업무폰과 접근 권한 관리에 쓰는 Ivanti EPMM이며, 취약점은 이후 패치됐습니다. [보도] ([Techzine, Belgian State Security hit by Ivanti data breach (2026.6)](https://www.techzine.eu/news/security/142341/belgian-state-security-hit-by-ivanti-data-breach/))
- 요원 이름·전화번호·이메일과 통화 상대 연락처가 나갔을 수 있고, 기밀 시스템은 접근되지 않았습니다. [보도] ([Techzine, Belgian State Security hit by Ivanti data breach (2026.6)](https://www.techzine.eu/news/security/142341/belgian-state-security-hit-by-ivanti-data-breach/))
- 중국 연계 UNC5221과 연결짓는 보안업체도 있지만 공식 귀속은 없습니다. 유럽연합 집행위원회·네덜란드 기관을 노린 Ivanti EPMM 캠페인과 같은 흐름으로 보도됐습니다. [보도] ([Techzine, Belgian State Security hit by Ivanti data breach (2026.6)](https://www.techzine.eu/news/security/142341/belgian-state-security-hit-by-ivanti-data-breach/))

## 3. 재발 방지 점검 포인트

- **MDM 서버:** Ivanti EPMM 같은 모바일 관리 서버의 인터넷 노출을 줄이고 긴급 패치를 바로 적용합니다. (추정 경로 기준)
- **장기 체류:** 1년 가까이 이어졌으므로 MDM 서버의 API 호출 이력과 웹셸 흔적을 정기 헌팅합니다.
- **기기 정보:** MDM에 쌓이는 위치(GPS)·기기 ID 보관 범위를 줄입니다.

## 참고 자료

- Brussels Times, GSM data from State Security agents hacked (2026.6.19): https://www.brusselstimes.com/2200967/gsm-data-from-state-security-agents-hacked
- Techzine, Belgian State Security hit by Ivanti data breach (2026.6.22): https://www.techzine.eu/news/security/142341/belgian-state-security-hit-by-ivanti-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
