# [사고 기록] Ansible Galaxy (자동화 코드 공식 저장소, 레드햇, 미국)

> 한 줄 요약: 운영 DB 비밀번호·AWS 키·GitHub 토큰 62개 등 노출, 저장소 중단. 업로드 문서 처리 과정의 제로데이로 서버에서 코드 실행.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1228-ANSIBLE-GALAXY |
| 대상 | Ansible Galaxy (자동화 코드 공식 저장소, 레드햇, 미국) |
| 구분 | 해외 |
| 발생일 | 12.7 |
| 공개일 | 12.28 |
| 유형 | 공급망 |
| 피해 | 운영 DB 비밀번호·AWS 키·GitHub 토큰 62개 등 노출, 저장소 중단 |
| 원인 | 업로드 문서 처리 과정의 제로데이로 서버에서 코드 실행 |
| 피해 규모 | 큼 |
| 공격 비용 | 높음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 12.7: 공격자가 컬렉션 6개를 올려 서버에서 코드를 실행했습니다. [보도]
- 12.26 보안 업체 Lava가 찾아 알렸고 저장소가 멈췄습니다. 12.28 Ansible 커뮤니티팀이 사고를 확인했습니다. [보도]
- StepSecurity가 12.7~12.26 배포판 1,026개를 봤지만 변조는 없었습니다. 확인 못 한 파일도 있습니다. [보도]

## 2. 공격 기법

- 업로드한 컬렉션의 문서를 만드는 ansible-doc 단계에서 코드가 실행됐습니다. 오류 출력이 공개 로그에 남아 비밀 값이 드러났습니다. [보도] ([Lava, Ansible Galaxy 침해 기술 분석 (2026.12.29)](https://lava.security/blog/ansible-galaxy-zero-day-breach))
- 같은 부품을 쓰는 사설 Automation Hub와 Galaxy NG도 위험할 수 있습니다. [보도] ([Lava, Ansible Galaxy 침해 기술 분석 (2026.12.29)](https://lava.security/blog/ansible-galaxy-zero-day-breach))
- 찾아본 곳: Lava 분석, SecurityWeek, HOL. 레드햇 공식 원인 발표는 아직 없음.

## 3. 재발 방지 점검 포인트

- **사용자:** 12.7 이후 받은 컬렉션을 그전에 적어 둔 해시와 대조하고, 연결한 GitHub 토큰을 바꿉니다.
- **저장소 운영:** 업로드 처리 작업은 비밀 값이 없는 격리 환경에서 돌립니다.

## 참고 자료

- Lava, Ansible Galaxy 침해 기술 분석 (2026.12.29): https://lava.security/blog/ansible-galaxy-zero-day-breach
- SecurityWeek, 레드햇 Ansible Galaxy 해킹 조사 (2026.12.29): https://www.securityweek.com/red-hat-investigating-ansible-galaxy-hack/
- HOL, Ansible Galaxy 침해와 컬렉션 점검 (2026.12.29): https://hol.org/blog/ansible-galaxy-compromise

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
