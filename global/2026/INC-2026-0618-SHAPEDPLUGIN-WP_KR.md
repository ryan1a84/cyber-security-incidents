# [사고 기록] ShapedPlugin 워드프레스 Pro 플러그인 업데이트 변조 (여러 나라)

> 한 줄 요약: 공식 업데이트 채널로 백도어 배포, 관리자 계정·2FA 코드·SMTP 정보 탈취. 빌드·배포 파이프라인 침해.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0618-SHAPEDPLUGIN-WP |
| 대상 | ShapedPlugin 워드프레스 Pro 플러그인 업데이트 변조 (여러 나라) |
| 구분 | 해외 |
| 발생일 | 5.21 |
| 공개일 | 6.18 |
| 유형 | 공급망 |
| 피해 | Pro 플러그인 3종 백도어, 고객 사이트 장악 위험 |
| 원인 | 벤더 빌드·배포 파이프라인 침해 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 워드프레스 플러그인 업체 ShapedPlugin의 유료(Pro) 플러그인 3종이 공식 업데이트 채널로 백도어가 든 채 배포됐습니다 [보도].
- Wordfence가 분석을 공개했고 CVE-2026-10735(CVSS 7.5, CISA 평가. The Hacker News는 9.8로 표기)가 붙었습니다. WordPress.org 무료판은 영향이 없습니다 [보도].
- 업체는 고객 데이터 접근 증거는 없다며 자격증명 교체, 배포 인프라 재구축, 해당 빌드 내려받은 고객 통지를 했습니다 [공식].

## 2. 공격 기법

- Wordfence는 "공격자가 벤더의 빌드·배포 파이프라인을 장악했다"고 판단했고, 개별 패키지 오염이 아니라 파이프라인 침해 쪽으로 봤습니다. [보도] ([The Hacker News, ShapedPlugin WordPress Pro plugins backdoored in supply chain attack (2026.6)](https://thehackernews.com/2026/06/shapedplugin-wordpress-pro-plugins.html))
- Wordfence 자료로는 5월 21일 Pro 빌드에 백도어가 들어갔고, 첫 고객 신고는 6월 10일에 나왔습니다. [보도] ([BleepingComputer, ShapedPlugin update flow hacked to infect WordPress sites (2026.6.18)](https://www.bleepingcomputer.com/news/security/shapedplugin-update-flow-hacked-to-infect-wordpress-sites/))
- Real Testimonials Pro 3.2.5는 5월 23일 정상으로 나갔다가 같은 버전 번호로 바꿔치기됐고, 6월 16일 3.2.6으로 교체됐습니다. [보도] ([The Hacker News, ShapedPlugin WordPress Pro plugins backdoored in supply chain attack (2026.6)](https://thehackernews.com/2026/06/shapedplugin-wordpress-pro-plugins.html))
- 로더가 관리자 페이지마다 원격 페이로드를 받아 숨김 플러그인으로 설치하고, 평문 비밀번호·2FA 코드, wp-config.php, SMTP 계정, 최근 3개월 WooCommerce 주문을 빼냈습니다. 웹셸과 토큰 기반 REST 엔드포인트도 남겼습니다. [보도] ([The Hacker News, ShapedPlugin WordPress Pro plugins backdoored in supply chain attack (2026.6)](https://thehackernews.com/2026/06/shapedplugin-wordpress-pro-plugins.html))
- 업체는 GitHub 기반 릴리스 워크플로를 접고 제품 파일 저장소를 분리된 AWS 환경으로 옮겼습니다. [공식] ([The Hacker News, ShapedPlugin WordPress Pro plugins backdoored in supply chain attack (2026.6)](https://thehackernews.com/2026/06/shapedplugin-wordpress-pro-plugins.html))

## 3. 재발 방지 점검 포인트

- **릴리스 무결성:** 같은 버전 번호로 파일을 바꿀 수 없게 배포 산출물을 불변 저장소에 두고 서명·해시를 공개합니다.
- **빌드 파이프라인 권한:** 릴리스 워크플로 토큰을 최소 권한·단기 토큰으로 바꾸고 워크플로 변경은 별도 승인으로 묶습니다.
- **사이트 운영자:** 유료 플러그인 업데이트도 해시 비교 후 반영하고, 숨김 플러그인·functions.php 변경을 무결성 검사로 잡습니다.

## 참고 자료

- The Hacker News, ShapedPlugin WordPress Pro plugins backdoored in supply chain attack (2026.6.22): https://thehackernews.com/2026/06/shapedplugin-wordpress-pro-plugins.html
- BleepingComputer, ShapedPlugin update flow hacked to infect WordPress sites (2026.6.18): https://www.bleepingcomputer.com/news/security/shapedplugin-update-flow-hacked-to-infect-wordpress-sites/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
