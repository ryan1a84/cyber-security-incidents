# [사고 기록] FirstVDS (호스팅, 러시아)

> 한 줄 요약: 러시아 대형 호스팅사 FirstVDS, 가상화 관리 취약점으로 고객 디스크를 몰래 복사당함. 비밀번호·클라우드 키 탈취.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1019-FIRSTVDS |
| 대상 | FirstVDS (호스팅, 러시아) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 10.19 |
| 유형 | 정보 유출 |
| 피해 | 고객 서버 디스크 복사, 비밀번호·클라우드 키·지갑 파일 탈취 |
| 원인 | 가상화 관리 플랫폼 VMmanager 6 취약점 악용 |
| 피해 규모 | 중간 |
| 공격 비용 | 높음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 자산·데이터 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 러시아 호스팅사 FirstVDS가 주말에 고객 데이터 탈취를 공지했습니다 [공식].
- 비밀번호·클라우드 자격증명·설정 파일·가상자산 지갑 등이 공격자 서버로 전송됐습니다. 피해 고객 수는 밝히지 않았습니다 [공식].
- 통지를 받은 고객은 데이터가 털렸다고 보고 비밀번호와 접근 키를 바꾸라고 안내했습니다 [공식].

## 2. 공격 기법

- ISPsystem의 가상화 관리 플랫폼 VMmanager 6 취약점을 악용했고, 취약점 세부와 버전은 공개되지 않았습니다. [공식] ([The Record, Hackers steal customer data from major Russian hosting provider FirstVDS (2026.10.19)](https://therecord.media/russia-cyberattack-firstvds-cloud))
- 악성코드는 고객 디스크를 읽기 전용으로 마운트해 파일을 바꾸지 않고 복사해, 가상서버에 흔적이 남지 않았습니다. [공식] ([The Record, Hackers steal customer data from major Russian hosting provider FirstVDS (2026.10.19)](https://therecord.media/russia-cyberattack-firstvds-cloud))
- ISPsystem이 패치를 여러 차례 냈지만 회사는 취약점이 완전히 고쳐지지 않았다고 했고, 관리 인터페이스 외부 접근을 막았습니다. [공식] ([The Record, Hackers steal customer data from major Russian hosting provider FirstVDS (2026.10.19)](https://therecord.media/russia-cyberattack-firstvds-cloud))

## 3. 재발 방지 점검 포인트

- **가상화 관리:** 하이퍼바이저·가상화 관리 인터페이스를 인터넷에서 떼고 관리망·VPN으로만 엽니다.
- **더 일찍 잡기:** 관리 플랫폼에서 고객 디스크 마운트·대량 읽기와 외부 대용량 전송을 경보로 잡습니다.
- **고객 안내:** 서버에 비밀값을 평문으로 두지 말고 비밀 관리 도구를 쓰도록 안내합니다.

## 참고 자료

- The Record, Hackers steal customer data from major Russian hosting provider FirstVDS (2026.10.19): https://therecord.media/russia-cyberattack-firstvds-cloud

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
