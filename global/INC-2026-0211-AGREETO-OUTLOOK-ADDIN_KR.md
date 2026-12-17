# [사고 기록] Outlook 추가 기능 AgreeTo 탈취 피싱 (여러 나라)

> 한 줄 요약: MS 계정 4,000여 개·카드번호 탈취. 방치된 개발사 Vercel 주소 재점유로 피싱 화면 주입.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0211-AGREETO-OUTLOOK-ADDIN |
| 대상 | Outlook 추가 기능 AgreeTo 탈취 피싱 (여러 나라) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 2.11 |
| 유형 | 공급망 |
| 피해 | MS 계정 4,000여 개·카드번호 탈취 |
| 원인 | 방치된 개발사 Vercel 주소 재점유로 피싱 화면 주입 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Microsoft 공식 스토어에 올라 있던 Outlook 일정 추가 기능 AgreeTo가 개발자가 손 놓은 사이 피싱 도구로 바뀌어 MS 계정 4,000여 개가 털렸습니다 [보도]. Microsoft는 스토어에서 추가 기능을 내리고 피해 고객 보호 조치를 했다고 밝혔습니다 [공식].

## 2. 공격 기법

- AgreeTo는 2022년 12월부터 스토어에 있었고, 화면을 개발자의 Vercel 주소(outlook-one.vercel.app)에서 불러왔습니다. 개발자가 손을 떼자 공격자가 이 주소를 차지해 피싱 키트를 올렸습니다. [보도] ([BleepingComputer, Microsoft Store Outlook add-in hijacked to steal 4,000 Microsoft accounts (2026.2)](https://www.bleepingcomputer.com/news/security/microsoft-store-outlook-add-in-hijacked-to-steal-4-000-microsoft-accounts/))
- Office 추가 기능은 승인 때 매니페스트만 검사·서명하고 이후 불러오는 내용은 다시 검증하지 않아, 승인된 추가 기능이 그대로 가짜 MS 로그인 화면을 띄웠습니다. [보도] ([BleepingComputer, Microsoft Store Outlook add-in hijacked to steal 4,000 Microsoft accounts (2026.2)](https://www.bleepingcomputer.com/news/security/microsoft-store-outlook-add-in-hijacked-to-steal-4-000-microsoft-accounts/))
- Koi Security는 MS 계정 4,000여 개와 카드번호·은행 보안 질문 답이 텔레그램 봇으로 넘어갔고, 공격자가 탈취 계정을 실제로 시험 중이었다고 했습니다. [보도] ([BleepingComputer, Microsoft Store Outlook add-in hijacked to steal 4,000 Microsoft accounts (2026.2)](https://www.bleepingcomputer.com/news/security/microsoft-store-outlook-add-in-hijacked-to-steal-4-000-microsoft-accounts/))
- Microsoft는 스토어에서 추가 기능을 내렸고 피해 가능 고객 보호 조치를 했으며, 이런 행위를 미리 잡는 능력을 키우겠다고 밝혔습니다. [공식] ([BleepingComputer, Microsoft Store Outlook add-in hijacked to steal 4,000 Microsoft accounts (2026.2)](https://www.bleepingcomputer.com/news/security/microsoft-store-outlook-add-in-hijacked-to-steal-4-000-microsoft-accounts/))

## 3. 재발 방지 점검 포인트

- **추가 기능 관리:** 조직에서 허용한 Outlook·브라우저 추가 기능 목록을 두고, 원격 콘텐츠를 불러오는 것은 개발사 활동 여부를 정기 확인합니다.
- **배포처 주소:** 자사 제품이 외부 호스팅 주소를 쓰면 서비스 종료 때 주소·도메인을 계속 보유하거나 앱을 함께 내립니다.
- **피해 줄이기:** 추가 기능 안에서 뜨는 로그인 창을 막도록 피싱 방지형 MFA(FIDO2)를 씁니다.

## 참고 자료

- BleepingComputer, Microsoft Store Outlook add-in hijacked to steal 4,000 Microsoft accounts (2026.2): https://www.bleepingcomputer.com/news/security/microsoft-store-outlook-add-in-hijacked-to-steal-4-000-microsoft-accounts/
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches, Ransomware Attacks (2026.3): https://www.cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
