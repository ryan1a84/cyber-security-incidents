# [사고 기록] WaterPlum 가짜 채용 면접 캠페인 (100여 개국)

> 한 줄 요약: 북한 연계 WaterPlum이 가짜 채용 면접·코딩 테스트로 100여 개국 개발자 기기 3만 대를 감염시키고 가상자산 약 17억 엔을 빼돌림. 일·미·호·독 공동 권고.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0918-WATERPLUM-FAKE-INTERVIEW |
| 대상 | WaterPlum 가짜 채용 면접 캠페인 (100여 개국) |
| 구분 | 해외 |
| 발생일 | 2025.12~7월 |
| 공개일 | 9.18 |
| 유형 | 악성코드 캠페인 |
| 피해 | 기기 3만 대 감염, 가상자산 지갑 7천 개·약 1,071만 달러 탈취 |
| 원인 | 가짜 면접·코딩 테스트로 악성 npm·VS Code 프로젝트 실행 유도 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 배포 무결성 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 일본·미국·호주·독일 당국이 공동 권고로 북한 연계 WaterPlum(Contagious Interview) 캠페인을 공개했습니다. 2025년 12월~2026년 7월 100여 개국에서 기기 3만 대 이상을 감염시켰습니다 [공식].
- 가상자산 지갑 7천여 개의 자금이나 계정 정보를 빼냈고, 약 17억 엔(1,071만 달러)이 북한으로 넘어갔습니다 [보도].

## 2. 공격 기법

- AI·가상자산·NFT 기업이나 채용·프리랜서 플랫폼을 사칭해 구직자를 가짜 면접과 코딩 테스트로 끌어들였습니다. [보도] ([BleepingComputer, North Korean WaterPlum hackers infected 30,000 devices worldwide (2026.9)](https://www.bleepingcomputer.com/news/security/north-korean-waterplum-hackers-infected-30-000-devices-worldwide/))
- 프로젝트를 내려받게 하거나 "화상회의 문제 해결"을 핑계로 코드를 실행시켰고, 악성코드는 npm 패키지에 숨겼습니다. [보도] ([BleepingComputer, North Korean WaterPlum hackers infected 30,000 devices worldwide (2026.9)](https://www.bleepingcomputer.com/news/security/north-korean-waterplum-hackers-infected-30-000-devices-worldwide/))
- StoatWaffle은 악성 VS Code 프로젝트로 퍼졌고, 폴더를 열고 "신뢰"를 누르면 설정 파일이 코드를 실행합니다. [보도] ([BleepingComputer, North Korean WaterPlum hackers infected 30,000 devices worldwide (2026.9)](https://www.bleepingcomputer.com/news/security/north-korean-waterplum-hackers-infected-30-000-devices-worldwide/))
- BeaverTail·InvisibleFerret·OtterCookie·OtterCandy 등으로 브라우저 자격증명, 키 입력, 지갑 개인키·시드 문구를 훔쳤습니다. [보도] ([BleepingComputer, North Korean WaterPlum hackers infected 30,000 devices worldwide (2026.9)](https://www.bleepingcomputer.com/news/security/north-korean-waterplum-hackers-infected-30-000-devices-worldwide/))
- 감염 PC를 발판으로 고용주·고객사 망에 들어갈 수 있고, 북한 IT 위장 취업 조직과 IP·신분증을 공유한 정황이 있습니다. [보도] ([BleepingComputer, North Korean WaterPlum hackers infected 30,000 devices worldwide (2026.9)](https://www.bleepingcomputer.com/news/security/north-korean-waterplum-hackers-infected-30-000-devices-worldwide/))
- CM Alliance는 9월 18일 공개된 캠페인으로 정리했습니다. [보도] ([CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10)](https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026))

## 3. 재발 방지 점검 포인트

- **개발자 PC:** 외부에서 받은 과제·프로젝트는 격리된 VM·컨테이너에서만 열고, VS Code 워크스페이스 신뢰(Workspace Trust)를 기본 거부로 둡니다.
- **더 일찍 잡기:** npm 설치 스크립트와 개발 PC의 브라우저 자격증명·지갑 파일 접근을 EDR로 탐지합니다.
- **피해 줄이기:** 개발 PC에 회사 클라우드 키·운영 계정을 오래 남기지 않고, 채용 과정 원격 지원 요청은 공식 채널로만 받습니다.

## 참고 자료

- BleepingComputer, North Korean WaterPlum hackers infected 30,000 devices worldwide (2026.9.19): https://www.bleepingcomputer.com/news/security/north-korean-waterplum-hackers-infected-30-000-devices-worldwide/
- CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
