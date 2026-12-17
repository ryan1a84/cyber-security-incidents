# [사고 기록] NC다이노스

> 한 줄 요약: 미공개, CI/DI 포함. 홈페이지 서비스 접속 키 유출.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1201-NC-DINOS |
| 대상 | NC다이노스 |
| 구분 | 국내 게임 |
| 발생일 | 11.29 |
| 공개일 | 12.1 |
| 유형 | - |
| 피해 | 미공개, CI/DI 포함 |
| 원인 | 홈페이지 서비스 접속 키 유출 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [공식] |
| 기록 기준일 | 2026-12-15 |

## 1. 사건 개요

- 보고서 3.8에는 'NC다이노스·다크에덴' 항목에 함께 정리돼 있습니다.
- NC다이노스(11월 29일 발생, 12월 1일 확인): 홈페이지 서비스 접속 키 하나가 유출돼 CI/DI를 포함한 회원 정보에 접근당했습니다 [공식]. 장기간 유효한 정적 키 하나로 회원 DB 전체를 읽을 수 있었던 것으로 보입니다 [추정].

## 2. 공격 기법

- 유출된 접속 키와 불법 접속 IP를 차단하고 KISA·개인정보위에 신고했습니다. [공식] ([헤럴드경제(영문), NC다이노스 개인정보 유출 (2026.12.3)](https://biz.heraldcorp.com/article/10957406))
- 회원 비밀번호는 단방향 암호화(해시)로 저장돼 있었다고 밝혔습니다. [공식] ([헤럴드경제(영문), NC다이노스 개인정보 유출 (2026.12.3)](https://biz.heraldcorp.com/article/10957406))
- 키가 처음 어떻게 노출됐는지는 조사 중이며 공개되지 않았습니다. [보도] ([CyberDelegate, NC Dinos website breach after access key leak (2026.12.3)](https://www.cyberdelegate.com/nc-dinos-website-breach-exposes-fan-data-after-access-key-leak/))

## 3. 재발 방지 점검 포인트

- **정적 키:** 홈페이지 접속 키를 짧은 주기로 교체하고 사용 IP를 묶습니다.
- **키 권한:** 키 하나로 회원 DB 전체를 읽지 못하게 범위를 좁힙니다. (추정 경로 기준)
- **CI·DI 보관:** 홈페이지 회원 DB에 CI·DI를 꼭 둬야 하는지 재검토합니다.

## 참고 자료

- 아이티데일리, NC다이노스 접속 키 (2026.12.3): https://www.itdaily.kr/news/articleView.html?idxno=243436
- 헤럴드경제(영문), NC다이노스 개인정보 유출 (2026.12.3): https://biz.heraldcorp.com/article/10957406
- CyberDelegate, NC Dinos website breach after access key leak (2026.12.3): https://www.cyberdelegate.com/nc-dinos-website-breach-exposes-fan-data-after-access-key-leak/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
