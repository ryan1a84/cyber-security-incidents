# [사고 기록] 버추얼 레가타 (요트 경주 게임, 방데 글로브 공식 게임, 프랑스)

> 한 줄 요약: 이용자 이메일·닉네임·해시 비밀번호·구매 내역, 일부 옛 포럼 쪽지, 규모 미공개. 오프쇼어 플랫폼 취약점 여러 개 악용, 종류 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1229-VIRTUAL-REGATTA |
| 대상 | 버추얼 레가타 (요트 경주 게임, 방데 글로브 공식 게임, 프랑스) |
| 구분 | 해외 게임사 |
| 발생일 | 12.27~12.28 |
| 공개일 | 12.29 |
| 유형 | 정보 유출 |
| 피해 | 이용자 이메일·닉네임·해시 비밀번호·구매 내역, 일부 옛 포럼 쪽지, 규모 미공개 |
| 원인 | 오프쇼어 플랫폼 취약점 여러 개 악용, 종류 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-02 |

## 1. 사건 개요

- 12.27 밤~12.28: 외부인이 계정 정보에 들어와 자료를 복사했습니다. [보도]
- 12.29: 피해 이용자에게 메일로 알렸습니다. 접근 키를 바꾸고 CNIL에 신고했습니다. [보도]
- 이용자는 190개국 100만 명이 넘습니다. 피해 인원은 아닙니다. [보도]

## 2. 공격 기법

- 공격자는 취약점 여러 개로 오프쇼어 플랫폼 계정에 접근했습니다. [보도] ([Cyberattaque.org, Virtual Regatta 사이버 공격 확인 (프랑스어) (2026.12.29)](https://www.cyberattaque.org/virtual-regatta-le-jeu-officiel-du-vendee-globe-confirme-une-cyberattaque/))
- 서비스가 만든 임시 비밀번호는 그대로 읽을 수 있는 상태였습니다. 회사가 모두 무효화했습니다. [보도] ([Cyberattaque.org, Virtual Regatta 사이버 공격 확인 (프랑스어) (2026.12.29)](https://www.cyberattaque.org/virtual-regatta-le-jeu-officiel-du-vendee-globe-confirme-une-cyberattaque/))
- 찾아본 곳: Cyberattaque.org.

## 3. 재발 방지 점검 포인트

- **임시 비밀번호:** 평문으로 저장하지 말고 한 번만 쓰는 링크로 바꿉니다.
- **옛 포럼:** 닫은 포럼의 쪽지와 회원 DB는 운영 서버에서 지웁니다.

## 참고 자료

- Cyberattaque.org, Virtual Regatta 사이버 공격 확인 (프랑스어) (2026.12.29): https://www.cyberattaque.org/virtual-regatta-le-jeu-officiel-du-vendee-globe-confirme-une-cyberattaque/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
