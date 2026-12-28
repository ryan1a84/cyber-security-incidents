#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 ryan1a84
"""index.json 하나만 읽어 STATS.md·STATS_EN.md를 만들고, README·LIST의 건수와 기준일을 채운다.

실행: python3 -I scripts/make_stats.py [저장소 루트] [기준일 YYYY-MM-DD]
- 저장소 루트를 주지 않으면 이 파일의 상위 폴더를 쓴다.
- 기준일을 주지 않으면 오늘 날짜를 쓴다.
- README·LIST에서는 <!--n:이름-->과 <!--/n--> 사이만 바꾼다. 채울 자리와 문구는 fills()에 있다.
- 채울 자리가 없거나 겹치거나, 모르는 분류값이 있거나, LIST 행이 index.json과 다르면
  아무 파일도 쓰지 않고 무엇이 문제인지 알린 뒤 종료 코드 1로 끝난다.
표준 라이브러리만 쓴다. 집계 기준은 보고서 4·5장과 같다.
"""
import datetime as dt
import json
import os
import re
import sys
from collections import Counter

ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = sys.argv[2] if len(sys.argv) > 2 else dt.date.today().isoformat()
YEAR = 2026

KR, KR_GAME, OV_GAME, OV = "국내", "국내 게임", "해외 게임사", "해외"
PATHS = ["웹·API 직접 공략", "계정·키 사용", "협력사·클라우드 경유", "미공개"]
CONTROLS = ["인증·인가", "계정·키·세션", "협력사·클라우드 접근", "패치", "자산·데이터", "배포 무결성", "가용성", "미공개"]
COSTS = ["낮음", "중간", "높음", "미상"]
SCALES = ["큼", "중간", "작음"]
REGIONS = ["북미", "아태·중동", "유럽", "캠페인"]
TECHNIQUES = ["found", "undisclosed"]

EN = {
    KR: "Domestic", KR_GAME: "Domestic game", OV_GAME: "Overseas game company", OV: "Overseas",
    "웹·API 직접 공략": "Direct web/API attack", "계정·키 사용": "Use of accounts/keys",
    "협력사·클라우드 경유": "Via vendor/cloud", "미공개": "Undisclosed",
    "인증·인가": "Authentication/authorization", "계정·키·세션": "Accounts/keys/sessions",
    "협력사·클라우드 접근": "Vendor/cloud access", "패치": "Patching", "자산·데이터": "Assets/data",
    "배포 무결성": "Distribution integrity", "가용성": "Availability",
    "낮음": "Low", "중간": "Medium", "높음": "High", "미상": "Unknown",
    "큼": "Large", "작음": "Small",
    "북미": "North America", "아태·중동": "Asia-Pacific/Middle East", "유럽": "Europe", "캠페인": "Campaign",
}


def base(v):
    """'(추정)' 표시를 떼고 분류 이름만 남긴다."""
    v = (v or "").strip()
    inferred = "추정" in v
    v = re.sub(r"\s*\(추정\)\s*$", "", v).strip()
    return v, inferred


def count(rows, field, names):
    c, inf = Counter(), Counter()
    for r in rows:
        v, i = base(r.get(field))
        c[v] += 1
        if i:
            inf[v] += 1
    other = sum(n for k, n in c.items() if k not in names)
    return c, inf, other


def pct(n, d):
    return f"{round(n / d * 100)}%" if d else "-"


def md_date(s, allow_year=True):
    m = re.fullmatch(r"(?:(20\d\d)\.)?(\d{1,2})\.(\d{1,2})", (s or "").strip())
    if not m or (m.group(1) and not allow_year):
        return None
    try:
        return dt.date(int(m.group(1) or YEAR), int(m.group(2)), int(m.group(3)))
    except ValueError:
        return None


def delays(rows):
    """발생일과 공개일이 모두 날짜까지 나온 건의 '발생 → 공개' 일수."""
    out = []
    for r in rows:
        a, b = md_date(r.get("occurred")), md_date(r.get("pub"), allow_year=False)
        if a and b and (b - a).days >= 0:
            out.append((b - a).days)
    return sorted(out)


def median(xs):
    if not xs:
        return None
    n = len(xs)
    m = xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2
    return int(m) if m == int(m) else m


def is_ransom_kr(r):
    return "랜섬" in (r.get("type") or "") + (r.get("cause") or "")


def fills(items, lang):
    """README·LIST·index.html에 채울 문구. {파일: {자리 이름: 문구}}"""
    ko = lang == "ko"
    t = (lambda k: k) if ko else (lambda k: EN[k])
    by = Counter(r["kind"] for r in items)
    ch4 = [r for r in items if r["kind"] != OV]
    cost = Counter(base(r["attack_cost"])[0] for r in ch4)
    tech = Counter(r["technique"] for r in ch4)
    region = Counter(r["region"] for r in items if r["kind"] == OV)
    costs = ", ".join(f"{t(k)} {cost[k]}" for k in COSTS)
    regions = ", ".join(f"{t(k)} {region[k]}" for k in REGIONS)
    if ko:
        kinds = f"국내 {by[KR]}건, 국내 게임사 {by[KR_GAME]}건, 해외 게임사 {by[OV_GAME]}건, 해외 {by[OV]}건"
        total = f"{kinds}, 모두 {len(items)}건"
        techs = f"공개 자료로 확인 {tech['found']}건, 미공개 {tech['undisclosed']}건"
        regions = f"{by[OV]}건: {regions}"
        ov_game, overseas = f"{by[OV_GAME]}건", f"{by[OV]}건"
    else:
        kinds = (f"{by[KR]} domestic, {by[KR_GAME]} domestic game companies, "
                 f"{by[OV_GAME]} overseas game companies and {by[OV]} overseas incidents")
        total = f"{kinds}, {len(items)} in all"
        techs = f"confirmed from public sources {tech['found']}, undisclosed {tech['undisclosed']}"
        regions = f"{by[OV]} overseas incidents ({regions})"
        ov_game, overseas = str(by[OV_GAME]), str(by[OV])
    end = ".md" if ko else "_EN.md"
    page = {"index.html": {"date": TODAY}} if ko else {}  # 검색 페이지 기준일
    return {
        **page,
        "README" + end: {"kinds": kinds, "date": TODAY, "cost": costs, "technique": techs},
        "LIST" + end: {"kinds_total": total},
        "global/README" + end: {"ov_game": ov_game, "regions": regions, "date": TODAY, "overseas": overseas},
    }


def fill(name, text, values, errors):
    """<!--n:이름-->…<!--/n--> 사이를 values로 바꾼다. 자리가 정확히 하나씩 있어야 한다."""
    seen = Counter()

    def put(m):
        seen[m[1]] += 1
        return f"<!--n:{m[1]}-->{values.get(m[1], m[2])}<!--/n-->"

    # 예시로 적은 `<!--n:이름-->`(백틱 안)은 자리로 보지 않는다.
    out = re.sub(r"(?<!`)<!--n:(\w+)-->((?:(?!<!--).)*)<!--/n-->(?!`)", put, text)
    for k in values:
        if seen[k] != 1:
            errors.append(f"{name}: '{k}' 자리(<!--n:{k}-->…<!--/n-->)가 {seen[k]}개입니다. 1개여야 합니다.")
    for k in seen.keys() - values.keys():
        errors.append(f"{name}: '{k}'는 스크립트가 모르는 자리입니다.")
    # 줄이나 목록 항목이 주석으로 시작하면 GitHub가 그 줄의 링크·서식을 풀지 않는다.
    for k in re.findall(r"(?m)^\s*(?:[-*]\s+|\d+\.\s+)?<!--n:(\w+)-->", text):
        errors.append(f"{name}: '{k}' 자리 앞에 글자가 있어야 합니다(예: '- 건수: <!--n:{k}-->').")
    return out


def check(items, errors):
    """분류값이 목록 밖이면 합계가 건수와 어긋나므로 먼저 거른다."""
    for r in items:
        rules = [("kind", (KR, KR_GAME, OV_GAME, OV))]
        if r.get("kind") == OV:
            rules.append(("region", REGIONS))
        else:
            rules += [("attack_cost", COSTS), ("technique", TECHNIQUES)]
        for field, names in rules:
            if base(r.get(field))[0] not in names:
                errors.append(f"index.json: {r.get('id')}의 {field} 값이 '{r.get(field)}'입니다.")


def check_list(name, text, items, errors):
    """LIST 표의 기록 링크와 index.json의 file이 같은지 본다."""
    end = "_EN.md" if name.endswith("_EN.md") else "_KR.md"
    rows = Counter(re.findall(r"\]\(((?:Korea|global)/INC-[^)]+)\)", text))
    want = Counter(re.sub(r"_KR\.md$", end, r["file"]) for r in items)
    for f in (want - rows):
        errors.append(f"{name}: {f} 행이 없습니다.")
    for f in (rows - want):
        errors.append(f"{name}: {f} 행이 index.json에 없거나 겹칩니다.")


def main():
    with open(os.path.join(ROOT, "index.json"), encoding="utf-8") as f:
        items = json.load(f)
    errors = []
    check(items, errors)
    if errors:
        fail(errors)
    by = Counter(r["kind"] for r in items)
    korea = [r for r in items if r["kind"] in (KR, KR_GAME)]
    ch4 = [r for r in items if r["kind"] in (KR, KR_GAME, OV_GAME)]
    overseas = [r for r in items if r["kind"] in (OV, OV_GAME)]
    pubs = [md_date(r["pub"], False) for r in items]
    latest = max(p for p in pubs if p)

    s = {}
    s["kinds"] = [(k, by[k]) for k in (KR, KR_GAME, OV_GAME, OV)]
    s["korea_n"], s["ov_n"], s["all_n"], s["ch4_n"] = len(korea), len(overseas), len(items), len(ch4)
    months = Counter()
    for r in korea:
        p = md_date(r["pub"], False)
        months[(p.month, r["kind"])] += 1
    s["months"] = [(m, months[(m, KR)], months[(m, KR_GAME)]) for m in range(1, 13)]
    s["path"] = count(ch4, "path", PATHS)
    s["control"] = count(ch4, "control", CONTROLS)
    s["cost"] = count(korea, "attack_cost", COSTS)
    s["low_big"] = sum(1 for r in korea if base(r["attack_cost"])[0] == "낮음" and r["scale"] == "큼")
    s["scale"] = Counter(r["scale"] for r in korea)

    def side(rows, ransom):
        n = len(rows)
        p = Counter(base(r["path"])[0] for r in rows)
        c = Counter(base(r["control"])[0] for r in rows)
        known = n - c["미공개"]
        cost = Counter(base(r["attack_cost"])[0] for r in rows)
        d = delays(rows)
        return {
            "n": n, "p": p, "c": c, "known": known, "cost": cost,
            "low_big": sum(1 for r in rows if base(r["attack_cost"])[0] == "낮음" and r.get("scale") == "큼"),
            "big": sum(1 for r in rows if r.get("scale") == "큼"),
            "ransom": sum(1 for r in rows if ransom(r)),
            "chain": sum(1 for r in rows if r.get("chain") is True),
            "dn": len(d), "dmed": median(d),
            "d30": sum(x <= 30 for x in d), "d180": sum(x > 180 for x in d),
        }

    s["kr"] = side(korea, is_ransom_kr)
    s["ov"] = side(overseas, lambda r: r.get("ransomware") is True)
    s["latest"] = f"{latest.month}.{latest.day}"

    out = {}
    for lang, name in (("ko", "STATS.md"), ("en", "STATS_EN.md")):
        out[name] = render(s, lang)
        for doc, values in fills(items, lang).items():
            with open(os.path.join(ROOT, doc), encoding="utf-8", newline="") as f:
                text = f.read()
            if doc.startswith("LIST"):
                check_list(doc, text, items, errors)
            out[doc] = fill(doc, text, values, errors)
    if errors:
        fail(errors)
    for name, text in out.items():
        with open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="") as f:
            f.write(text)
    print(f"{', '.join(out)}: 전체 {s['all_n']}건, 한국 {s['korea_n']}건, 해외 {s['ov_n']}건, 4장 {s['ch4_n']}건")


def fail(errors):
    print("아무 파일도 바꾸지 않았습니다. 아래를 고친 뒤 다시 실행하세요.", file=sys.stderr)
    for e in errors:
        print(f"- {e}", file=sys.stderr)
    sys.exit(1)


def render(s, lang):
    ko = lang == "ko"
    t = (lambda k: k) if ko else (lambda k: EN.get(k, k))
    L = []
    w = L.append
    kr, ov = s["kr"], s["ov"]
    if ko:
        w("English: [STATS_EN.md](STATS_EN.md)\n")
        w("# 2026년 보안사고 집계\n")
        w(f"- 기준일: {TODAY} (가장 늦은 공개일 {s['latest']})")
        w("- `index.json`에서 `scripts/make_stats.py`로 자동 생성합니다. 이 파일을 직접 고치지 않습니다.")
        w("- 같은 기준의 해설과 차트는 보고서 4·5장에 있고, 보고서는 매주 일요일 갱신합니다.")
        w("- '(추정)'은 침투 방식이 일부만 공개돼 추정한 건으로, 아래 건수에 포함돼 있습니다.\n")
    else:
        w("한국어: [STATS.md](STATS.md)\n")
        w("# 2026 Security Incident Statistics\n")
        w(f"- Record date: {TODAY} (latest disclosure date {s['latest']})")
        w("- Generated automatically from `index.json` by `scripts/make_stats.py`. Do not edit this file by hand.")
        w("- Commentary and charts on the same basis are in Chapters 4 and 5 of the report, which is updated every Sunday.")
        w("- \"Inferred\" means the intrusion method was only partly disclosed and was inferred; those incidents are included in the counts below.\n")

    w("## 1. 건수\n" if ko else "## 1. Counts\n")
    w("| 구분 | 건수 |" if ko else "| Category | Incidents |")
    w("|---|---:|")
    for k, n in s["kinds"]:
        w(f"| {t(k)} | {n} |")
    w(f"| **{'한국 (국내 + 국내 게임)' if ko else 'Korea (domestic + domestic game)'}** | **{s['korea_n']}** |")
    w(f"| **{'해외 (해외 + 해외 게임사)' if ko else 'Overseas (overseas + overseas game company)'}** | **{s['ov_n']}** |")
    w(f"| {'전체' if ko else 'Total'} | {s['all_n']} |\n")
    w("한국은 공개된 사고 전수, 해외는 회사 확인·주요 매체 보도 건을 넓게 모은 것입니다. 해외 건수는 해외 사고 수가 아니라 찾은 건수입니다.\n" if ko else
      "Korea covers every disclosed incident; overseas is a broad collection of company-confirmed or widely reported incidents. The overseas count is what we found, not the number of overseas incidents.\n")

    w("## 2. 한국 공개 월별 건수\n" if ko else "## 2. Korea by Month of Disclosure\n")
    w("| 월 | 국내 | 국내 게임 | 합계 |" if ko else "| Month | Domestic | Domestic game | Total |")
    w("|---|---:|---:|---:|")
    for m, a, b in s["months"]:
        if a or b:
            w(f"| {m}{'월' if ko else ''} | {a} | {b} | {a + b} |")
    w("")

    def dist(title, data, names, total):
        c, inf, other = data
        w(title)
        w("| 분류 | 건수 | 비율 | 그중 추정 |" if ko else "| Category | Incidents | Share | Of which inferred |")
        w("|---|---:|---:|---:|")
        for k in names:
            w(f"| {t(k)} | {c[k]} | {pct(c[k], total)} | {inf[k] or '-'} |")
        if other:
            w(f"| {'기타' if ko else 'Other'} | {other} | {pct(other, total)} | - |")
        w("")

    n4 = s["ch4_n"]
    dist(f"## 3. 최초 침투 경로 (공격자 관점, {n4}건)\n" if ko else f"## 3. Initial Access Path (attacker view, {n4} incidents)\n", s["path"], PATHS, n4)
    w("국내 + 국내 게임 + 해외 게임사. 보고서 4.1과 같은 기준입니다.\n" if ko else "Domestic + domestic game + overseas game company. Same basis as report section 4.1.\n")
    dist(f"## 4. 무너진 통제 (실무자 관점, {n4}건)\n" if ko else f"## 4. Failed Control (practitioner view, {n4} incidents)\n", s["control"], CONTROLS, n4)
    w("보고서 4.2와 같은 기준입니다.\n" if ko else "Same basis as report section 4.2.\n")

    nk = s["korea_n"]
    dist(f"## 5. 공격 비용 (한국 {nk}건)\n" if ko else f"## 5. Attack Cost (Korea, {nk} incidents)\n", s["cost"], COSTS, nk)
    w((f"공격 비용 낮음이면서 피해 큼: **{s['low_big']}건**. 낮음은 무인증 조회·무차별 대입·노출 키·미패치, 중간은 탈취 계정·세션이나 위탁사·클라우드 경유, 높음은 제로데이·격리 우회, 미상은 경로 미공개입니다.\n") if ko else
      (f"Low attack cost with large impact: **{s['low_big']}**. Low = unauthenticated lookup, brute force, exposed keys, unpatched; Medium = stolen accounts/sessions or via vendor/cloud; High = zero-day or isolation bypass; Unknown = path undisclosed.\n"))

    w("## 6. 한국 vs 해외\n" if ko else "## 6. Korea vs Overseas\n")
    hk = f"한국 {kr['n']}건" if ko else f"Korea ({kr['n']})"
    ho = f"해외 {ov['n']}건" if ko else f"Overseas ({ov['n']})"
    w(f"| {'지표' if ko else 'Measure'} | {hk} | {ho} |")
    w("|---|---:|---:|")

    def row(label_ko, label_en, a, b):
        w(f"| {label_ko if ko else label_en} | {a} | {b} |")

    def nc(n, d):
        return f"{n} ({pct(n, d)})"

    for k in PATHS:
        row(f"경로: {k}", f"Path: {t(k)}", nc(kr["p"][k], kr["n"]), nc(ov["p"][k], ov["n"]))
    row("원인(통제) 확인 건수", "Incidents with known failed control", kr["known"], ov["known"])
    for k in CONTROLS[:-1]:
        row(f"통제: {k} (확인 건 대비)", f"Control: {t(k)} (share of known)", nc(kr["c"][k], kr["known"]), nc(ov["c"][k], ov["known"]))
    for k in COSTS:
        row(f"공격 비용 {k}", f"Attack cost {t(k)}", nc(kr["cost"][k], kr["n"]), nc(ov["cost"][k], ov["n"]))
    row("공격 비용 낮음이면서 피해 큼", "Low cost with large impact", kr["low_big"], ov["low_big"])
    row("피해 큼", "Large impact", nc(kr["big"], kr["n"]), nc(ov["big"], ov["n"]))
    row("랜섬웨어", "Ransomware", nc(kr["ransom"], kr["n"]), nc(ov["ransom"], ov["n"]))
    row("연쇄 피해 표시(한 업체 침해로 여러 곳)", "Chain mark (one breach, many victims)", "-", nc(ov["chain"], ov["n"]))
    med_k = f"{kr['dmed']}일" if ko else f"{kr['dmed']} days"
    med_o = f"{ov['dmed']}일" if ko else f"{ov['dmed']} days"
    row("발생 → 공개 중앙값", "Median days from occurrence to disclosure", med_k, med_o)
    row("└ 계산 대상(발생일이 날짜까지 나온 건)", "└ Incidents with an exact occurrence date", kr["dn"], ov["dn"])
    row("30일 안에 공개", "Disclosed within 30 days", pct(kr["d30"], kr["dn"]), pct(ov["d30"], ov["dn"]))
    row("180일 넘어 공개", "Disclosed after 180 days", pct(kr["d180"], kr["dn"]), pct(ov["d180"], ov["dn"]))
    w("")
    if ko:
        w("- 통제 비율은 원인(무너진 통제)이 공개된 건만 분모로 씁니다.")
        w("- 한국 랜섬웨어는 유형·원인에 '랜섬'이 들어간 건, 해외는 `ransomware` 필드가 true인 건입니다.")
        w("- 한국 연쇄 피해는 원 사고 기록에 덧붙여 따로 세지 않습니다.")
        w("- 공개까지 걸린 날은 발생일이 `M.D` 또는 `YYYY.M.D`로 나온 건만 셉니다. 기간(~)·'탐지'·월만 있는 건은 빠집니다.")
        w("- 공개까지 걸린 날에는 전년도에 발생한 건도 들어갑니다. 보고서 5.4도 같은 기준입니다.")
    else:
        w("- Control shares use only incidents whose failed control was disclosed as the denominator.")
        w("- Korean ransomware = type or cause mentions ransomware; overseas = `ransomware` field is true.")
        w("- Korean chain damage is appended to the original incident record and not counted separately.")
        w("- Days to disclosure count only incidents whose occurrence date is `M.D` or `YYYY.M.D`. Ranges (~), 'detected' notes and month-only dates are left out.")
        w("- Days to disclosure include incidents that occurred in an earlier year. Report section 5.4 uses the same basis.")
    w("")
    if ko:
        w("출처: ryan1a84, 「2026년 보안사고 기록 (건별)」, https://github.com/ryan1a84/cyber-security-incidents (CC BY 4.0). 활용 시 출처를 표기해 주세요. 자세한 방법은 [README](README.md#라이선스와-출처-표기)에 있습니다.")
    else:
        w("Source: ryan1a84, \"2026 Security Incident Records (per incident)\", https://github.com/ryan1a84/cyber-security-incidents (CC BY 4.0). Please credit this source when you use it. See the [README](README_EN.md#license-and-attribution).")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
