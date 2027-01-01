#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 ryan1a84
"""index.json을 읽어 연도별 STATS를 만들고, README·LIST의 건수와 기준일을 채운다.
연도는 index.json의 year(공개 연도)로 나누고, 파일은 LIST_2027.md·STATS_2027.md처럼 연도를 붙인다(영문은 끝에 _EN).
연도 없는 LIST.md·STATS.md는 연도별 파일로 가는 안내라 건드리지 않는다. 새해 첫 사고를 넣기 전에 LIST_연도.md·LIST_연도_EN.md와 README의 그해 줄을 먼저 만든다.
영문 검색 페이지용 index_EN.json도 index.json, 영문 기록(_EN.md)의 표, LIST_EN.md(연도별)를 합쳐 다시 만든다.

실행: python3 -I scripts/make_stats.py [저장소 루트] [기준일 YYYY-MM-DD]
- 저장소 루트를 주지 않으면 이 파일의 상위 폴더를 쓴다.
- 기준일을 주지 않으면 오늘 날짜를 쓴다.
- README·LIST에서는 <!--n:이름-->과 <!--/n--> 사이만 바꾼다. 채울 자리와 문구는 fills()에 있다.
- 채울 자리가 없거나 겹치거나, 모르는 분류값이 있거나, LIST 행이 index.json의 그해 건과 다르면
  아무 파일도 쓰지 않고 무엇이 문제인지 알린 뒤 종료 코드 1로 끝난다.
- 영문 기록이 없거나, 표의 칸을 읽을 수 없거나, 분류가 index.json과 다르거나, 영문 값에 한글이 남았거나,
  모르는 나라 이름이 있을 때도 같다. 나라 이름은 아래 COUNTRIES에 한 줄 추가한다.
- 공개일이 기준일보다 뒤거나, 발생일이 공개일보다 2주 넘게 뒤거나(전년도 발생이면 '2026.12.28'처럼 연도를 붙인다),
  파일 폴더가 사고 ID의 연도와 다르거나, 기록 안의 상대 링크가 깨져도 멈춘다.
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
FIRST_YEAR = 2026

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

# 영문 검색 페이지에 나오는 나라 이름. '미국·일본', '미국 등', '프랑스 등 10개국', '17개국', '대만(추정)'은 country_en()이 풀어 쓴다.
COUNTRIES = dict(x.split("=") for x in """
가나=Ghana|과테말라=Guatemala|그리스=Greece|나이지리아=Nigeria|남아프리카공화국=South Africa|남아공=South Africa|네덜란드=Netherlands|네팔=Nepal
노르웨이=Norway|뉴질랜드=New Zealand|대만=Taiwan|덴마크=Denmark|도미니카공화국=Dominican Republic|독일=Germany|라오스=Laos|라트비아=Latvia
러시아=Russia|레바논=Lebanon|루마니아=Romania|룩셈부르크=Luxembourg|리비아=Libya|리투아니아=Lithuania|리히텐슈타인=Liechtenstein|마카오=Macau
말레이시아=Malaysia|멕시코=Mexico|모나코=Monaco|모로코=Morocco|몬테네그로=Montenegro|몰도바=Moldova|몰타=Malta|몽골=Mongolia|미국=United States
미얀마=Myanmar|바레인=Bahrain|방글라데시=Bangladesh|베네수엘라=Venezuela|베트남=Vietnam|벨기에=Belgium|벨라루스=Belarus|볼리비아=Bolivia
북마케도니아=North Macedonia|불가리아=Bulgaria|브라질=Brazil|사우디아라비아=Saudi Arabia|세네갈=Senegal|세르비아=Serbia|스리랑카=Sri Lanka
스웨덴=Sweden|스위스=Switzerland|스페인=Spain|슬로바키아=Slovakia|슬로베니아=Slovenia|시리아=Syria|싱가포르=Singapore|아랍에미리트=United Arab Emirates
아르메니아=Armenia|아르헨티나=Argentina|아이슬란드=Iceland|아일랜드=Ireland|아제르바이잔=Azerbaijan|알바니아=Albania|알제리=Algeria|에스토니아=Estonia
에콰도르=Ecuador|에티오피아=Ethiopia|엘살바도르=El Salvador|영국=United Kingdom|오만=Oman|오스트리아=Austria|온두라스=Honduras|요르단=Jordan
우간다=Uganda|우루과이=Uruguay|우즈베키스탄=Uzbekistan|우크라이나=Ukraine|이라크=Iraq|이란=Iran|이스라엘=Israel|이집트=Egypt|이탈리아=Italy|인도=India
인도네시아=Indonesia|일본=Japan|자메이카=Jamaica|조지아=Georgia|중국=China|짐바브웨=Zimbabwe|체코=Czech Republic|칠레=Chile|카자흐스탄=Kazakhstan
카타르=Qatar|캄보디아=Cambodia|캐나다=Canada|케냐=Kenya|코스타리카=Costa Rica|콜롬비아=Colombia|쿠웨이트=Kuwait|쿠바=Cuba|크로아티아=Croatia
키르기스스탄=Kyrgyzstan|키프로스=Cyprus|탄자니아=Tanzania|태국=Thailand|튀니지=Tunisia|튀르키예=Türkiye|파나마=Panama|파라과이=Paraguay
파키스탄=Pakistan|팔레스타인=Palestine|페루=Peru|포르투갈=Portugal|폴란드=Poland|푸에르토리코=Puerto Rico|프랑스=France|핀란드=Finland|필리핀=Philippines
한국=South Korea|헝가리=Hungary|호주=Australia|홍콩=Hong Kong|EU=EU
여러 나라=Multiple countries|글로벌=Global|국가 미상=Country unknown|미상=Country unknown|일본 외=Japan and others|EU(벨기에)=EU (Belgium)|벨기에(EU)=Belgium (EU)
국제기구(스위스 제네바)=International organization (Geneva, Switzerland)|미상(원격 근무 기업 Doist)=Country unknown (remote-work company Doist)
아시아(국가 미표기)=Asia (country not stated)
""".strip().replace("\n", "|").split("|"))

# index_EN.json에 넣는 영문 기록 표의 칸
FIELDS_EN = {
    "occurred": "Occurred", "type": "Type", "damage": "Damage", "cause": "Cause", "evidence": "Evidence",
    "kind": "Category", "scale": "Impact Scale", "attack_cost": "Attack Cost",
    "path": "Initial Access Path (attacker view)", "control": "Failed Control (practitioner view)",
}
MONTHS = "January February March April May June July August September October November December".split()
HANGUL = re.compile("[\u3131-\u318e\uac00-\ud7a3]")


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


def tag(year):
    """파일 이름에 붙는 연도. 2027 → '_2027'"""
    return f"_{year}"


def md_date(s, year, allow_year=True):
    """'M.D'는 year의 날짜로, 'YYYY.M.D'는 적힌 연도로 읽는다."""
    m = re.fullmatch(r"(?:(20\d\d)\.)?(\d{1,2})\.(\d{1,2})", (s or "").strip())
    if not m or (m.group(1) and not allow_year):
        return None
    try:
        return dt.date(int(m.group(1) or year), int(m.group(2)), int(m.group(3)))
    except ValueError:
        return None


def pub_date(r):
    return md_date(r.get("pub"), r["year"], allow_year=False)


def delays(rows):
    """발생일과 공개일이 모두 날짜까지 나온 건의 '발생 → 공개' 일수."""
    out = []
    for r in rows:
        a, b = md_date(r.get("occurred"), r["year"]), pub_date(r)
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


def kinds_text(items, ko):
    by = Counter(r["kind"] for r in items)
    if ko:
        return f"국내 {by[KR]}건, 국내 게임사 {by[KR_GAME]}건, 해외 게임사 {by[OV_GAME]}건, 해외 {by[OV]}건"
    return (f"{by[KR]} domestic, {by[KR_GAME]} domestic game companies, "
            f"{by[OV_GAME]} overseas game companies and {by[OV]} overseas incidents")


def fills(items, years, lang):
    """README·LIST·index.html에 채울 문구. {파일: {자리 이름: 문구}}. README는 전체 기간, LIST는 그해만 센다."""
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
        total = f"{len(items)}건"
        techs = f"공개 자료로 확인 {tech['found']}건, 미공개 {tech['undisclosed']}건"
        regions = f"{by[OV]}건: {regions}"
        ov_game, overseas = f"{by[OV_GAME]}건", f"{by[OV]}건"
    else:
        total = f"{len(items)} incidents"
        techs = f"confirmed from public sources {tech['found']}, undisclosed {tech['undisclosed']}"
        regions = f"{by[OV]} overseas incidents ({regions})"
        ov_game, overseas = str(by[OV_GAME]), str(by[OV])
    end = ".md" if ko else "_EN.md"
    page = {"index.html" if ko else "index_EN.html": {"date": TODAY}}  # 검색 페이지 기준일
    of = {y: [r for r in items if r["year"] == y] for y in years}
    lists = {f"LIST{tag(y)}{end}": {"kinds_total": kinds_text(of[y], ko) + (f", 모두 {len(of[y])}건" if ko else f", {len(of[y])} in all")} for y in years}
    return {
        **page,
        **lists,
        "README" + end: {"total": total, **{f"kinds_{y}": kinds_text(of[y], ko) for y in years}, "date": TODAY, "cost": costs, "technique": techs},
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
    """연도·날짜·폴더가 맞는지, 분류값이 목록 안에 있는지 먼저 거른다. 어긋나면 합계가 틀린다."""
    for r in items:
        rid, year = r.get("id"), r.get("year")
        if type(year) is not int or year < FIRST_YEAR:
            errors.append(f"index.json: {rid}의 year 값이 '{year}'입니다. 공개 연도를 숫자로 넣으세요.")
            continue
        pub = pub_date(r)
        if not pub:
            errors.append(f"index.json: {rid}의 pub 값이 '{r.get('pub')}'입니다. 'MM.DD'로 적으세요.")
        elif pub.isoformat() > TODAY:
            errors.append(f"index.json: {rid}의 공개일 {pub}이 기준일 {TODAY}보다 뒤입니다. year를 확인하세요.")
        # 'M.D'로 시작하는 발생일(기간·'탐지' 포함)은 공개 연도의 날짜로 읽는다
        m = re.match(r"(\d{1,2}\.\d{1,2})(?![\d.])", r.get("occurred") or "")
        began = m and md_date(m[1], year)
        # '인지'·'확인' 날짜는 첫 보도보다 며칠 늦을 수 있어 2주까지는 둔다
        if pub and began and (began - pub).days > 14:
            errors.append(f"index.json: {rid}의 발생일 '{r['occurred']}'이 공개일보다 2주 넘게 뒤입니다. 전년도에 발생했으면 '{year - 1}.{m[1]}'처럼 연도를 붙이세요(기록 표도 같이).")
        m = re.match(r"INC-(20\d\d)-\d{4}-", rid or "")
        home = ("Korea/" if r.get("kind") in (KR, KR_GAME) else "global/") + (m[1] + "/" if m else "")
        if not m or r.get("file") != f"{home}{rid}_KR.md":
            errors.append(f"index.json: {rid}의 file 값이 '{r.get('file')}'입니다. '{home}{rid}_KR.md'여야 합니다.")
        rules = [("kind", (KR, KR_GAME, OV_GAME, OV))]
        if r.get("kind") == OV:
            rules.append(("region", REGIONS))
        else:
            rules += [("attack_cost", COSTS), ("technique", TECHNIQUES)]
        for field, names in rules:
            if base(r.get(field))[0] not in names:
                errors.append(f"index.json: {r.get('id')}의 {field} 값이 '{r.get(field)}'입니다.")


def check_links(items, errors):
    """기록은 연도 폴더 안에 있어 한 단계 깊다. 상대 링크가 틀리기 쉬우므로 확인한다."""
    for r in items:
        for file in (r["file"], re.sub(r"_KR\.md$", "_EN.md", r["file"])):
            path = os.path.join(ROOT, file)
            if not os.path.exists(path):
                errors.append(f"{file}: 기록 파일이 없습니다.")
                continue
            with open(path, encoding="utf-8") as f:
                for link in re.findall(r"\]\((?![a-z]+:|#)([^)#\s]+)", f.read()):
                    if not os.path.exists(os.path.join(os.path.dirname(path), link)):
                        errors.append(f"{file}: 상대 링크 '{link}'가 가리키는 파일이 없습니다.")


def check_list(name, text, items, errors):
    """LIST 표의 기록 링크와 index.json의 file이 같은지 본다."""
    end = "_EN.md" if name.endswith("_EN.md") else "_KR.md"
    rows = Counter(re.findall(r"\]\(((?:Korea|global)/20\d\d/INC-[^)]+)\)", text))
    want = Counter(re.sub(r"_KR\.md$", end, r["file"]) for r in items)
    for f in (want - rows):
        errors.append(f"{name}: {f} 행이 없습니다.")
    for f in (rows - want):
        errors.append(f"{name}: {f} 행이 index.json에 없거나 겹칩니다.")


def country_en(v):
    """나라 이름을 영어로. 모르는 이름이면 None."""
    v = v.strip()
    if v in COUNTRIES:
        return COUNTRIES[v]
    if m := re.fullmatch(r"(.+?)\s*\(추정\)", v):
        x = country_en(m[1])
        return x and f"{x} (inferred)"
    if m := re.fullmatch(r"(\d+)개국", v):
        return f"{m[1]} countries"
    if m := re.fullmatch(r"(.+) 등 (\d+)개국", v):
        x = country_en(m[1])
        return x and f"{m[2]} countries including {x}"
    if m := re.fullmatch(r"(.+) 등(?: 여러 나라)?", v):
        x = country_en(m[1])
        return x and f"{x} and others"
    if "·" in v:
        xs = [country_en(x) for x in v.split("·")]
        return ", ".join(xs) if all(xs) else None
    return None


def class_en(v):
    """분류값을 영어로. '낮음(추정)' → 'Low (inferred)'"""
    k, inferred = base(v)
    return EN[k] + (" (inferred)" if inferred else "")


def index_en(items, list_text, errors):
    """영문 검색 페이지가 읽는 index_EN.json. index.json과 같은 순서와 칸이고, 글은 영문 기록과 LIST_EN.md에서 가져온다."""
    names = {m[2]: m[1] for m in re.finditer(r"(?m)^\| [^|]+ \| ([^|]+?) \|.*?\[(INC-[^\]]+)\]\(", list_text)}
    out = []
    for r in items:
        file = re.sub(r"_KR\.md$", "_EN.md", r["file"])
        try:
            with open(os.path.join(ROOT, file), encoding="utf-8") as f:
                head = f.read().split("\n## ")[0]
        except FileNotFoundError:
            errors.append(f"{file}: 영문 기록이 없습니다.")
            continue
        cells = dict(re.findall(r"(?m)^\| ([^|]+?) \| (.*?) *\|\s*$", head))
        lost = [c for c in FIELDS_EN.values() if c not in cells]
        if lost:
            errors.append(f"{file}: 표에서 {', '.join(lost)} 칸을 읽을 수 없습니다.")
            continue
        md = {k: "" if cells[c].strip() == "-" else cells[c].strip() for k, c in FIELDS_EN.items()}
        e = {**r, "file": file, "name": names.get(r["id"], "")}
        for k in ("occurred", "type", "damage", "cause"):
            e[k] = md[k]
        # 'Early 11', 'late 12'처럼 숫자로 적은 달은 이름으로
        e["occurred"] = re.sub(r"(?i)^(early|mid|late)[ -](\d{1,2})$", lambda m: f"{m[1].capitalize()} {MONTHS[int(m[2]) - 1]}", e["occurred"])
        e["evidence"] = re.sub(r"[\[\]]", "", re.sub(r"\[Overseas \((.+?)\)\]", r"\1", md["evidence"]))
        for k in ("kind", "scale", "attack_cost", "path", "control"):
            if not r.get(k):
                continue
            try:
                e[k] = class_en(r[k])
            except KeyError:
                errors.append(f"index.json: {r['id']}의 {k} 값이 '{r[k]}'입니다.")
                continue
            if md[k].lower() != e[k].lower() and not (k == "scale" and not md[k]):
                errors.append(f"{file}: {FIELDS_EN[k]} 칸이 '{md[k] or '-'}'인데 index.json으로는 '{e[k]}'입니다.")
        if r.get("region"):
            e["region"] = EN.get(r["region"], "")
        if r.get("country"):
            e["country"] = country_en(r["country"])
            if not e["country"]:
                errors.append(f"index.json: {r['id']}의 나라 '{r['country']}'의 영문 이름을 모릅니다. scripts/make_stats.py의 COUNTRIES에 추가하세요.")
        # 확인되지 않은 주장이 섞인 건. 한국어 페이지의 '주장 포함'과 같은 기준
        e["claim"] = "주장" in r["damage"] + r["cause"] + r["evidence"]
        for k in ("name", "occurred", "type", "damage", "cause", "evidence"):
            if k in ("name", "damage", "cause") and not e[k]:
                errors.append(f"{file}: 영문 {k} 값이 비어 있습니다.")
            left = e[k]
            while left != (x := re.sub(r"\([^()]*\)", "", left)):  # 괄호 안의 원래 이름은 둔다
                left = x
            if HANGUL.search(left):
                errors.append(f"{'LIST' + tag(r['year']) + '_EN.md' if k == 'name' else file}: 영문 {k} 값에 한글이 남았습니다: {e[k]}")
        out.append(e)
    return json.dumps(out, ensure_ascii=False, indent=2) + "\n"


def summarize(year, items):
    """한 해의 집계. items는 그해 공개된 건만."""
    by = Counter(r["kind"] for r in items)
    korea = [r for r in items if r["kind"] in (KR, KR_GAME)]
    ch4 = [r for r in items if r["kind"] in (KR, KR_GAME, OV_GAME)]
    overseas = [r for r in items if r["kind"] in (OV, OV_GAME)]
    latest = max((pub_date(r) for r in items), default=None)

    s = {"year": year}
    s["kinds"] = [(k, by[k]) for k in (KR, KR_GAME, OV_GAME, OV)]
    s["korea_n"], s["ov_n"], s["all_n"], s["ch4_n"] = len(korea), len(overseas), len(items), len(ch4)
    months = Counter((pub_date(r).month, r["kind"]) for r in korea)
    s["months"] = [(m, months[(m, KR)], months[(m, KR_GAME)]) for m in range(1, 13)]
    s["path"] = count(ch4, "path", PATHS)
    s["control"] = count(ch4, "control", CONTROLS)
    s["cost"] = count(korea, "attack_cost", COSTS)
    s["low_big"] = sum(1 for r in korea if base(r["attack_cost"])[0] == "낮음" and r["scale"] == "큼")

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
    s["latest"] = f"{latest.month}.{latest.day}" if latest else "-"
    return s


def read(name):
    with open(os.path.join(ROOT, name), encoding="utf-8", newline="") as f:
        return f.read()


def keep_date(name, text, year):
    """지난 연도의 STATS는 숫자가 그대로면 기준일도 그대로 둔다(매일 날짜만 바뀌는 커밋을 막음)."""
    if year >= int(TODAY[:4]) or not os.path.exists(os.path.join(ROOT, name)):
        return text
    date = re.compile(r"(?m)^(- (?:기준일|Record date): )\d{4}-\d\d-\d\d")
    old = read(name)
    return old if date.sub(r"\1", old) == date.sub(r"\1", text) else text


def main():
    items = json.loads(read("index.json"))
    errors = []
    check(items, errors)
    if errors:
        fail(errors)
    # 사고가 있는 해와, LIST_연도.md를 미리 만들어 둔 해
    years = sorted({FIRST_YEAR} | {r["year"] for r in items}
                   | {int(m[1]) for f in os.listdir(ROOT) if (m := re.fullmatch(r"LIST_(20\d\d)\.md", f))}, reverse=True)
    of = {y: [r for r in items if r["year"] == y] for y in years}
    check_links(items, errors)

    out, lists_en = {}, ""
    for lang in ("ko", "en"):
        end = ".md" if lang == "ko" else "_EN.md"
        for y in years:
            name = f"STATS{tag(y)}{end}"
            out[name] = keep_date(name, render(summarize(y, of[y]), lang), y)
        for doc, values in fills(items, years, lang).items():
            try:
                text = read(doc)
            except FileNotFoundError:
                errors.append(f"{doc}: 파일이 없습니다. 지난해 파일의 머리말과 표 제목 줄로 먼저 만드세요.")
                continue
            if doc.startswith("LIST"):
                year = int((re.search(r"20\d\d", doc) or [FIRST_YEAR])[0])
                check_list(doc, text, of[year], errors)
                lists_en += text if lang == "en" else ""
            out[doc] = fill(doc, text, values, errors)
    out["index_EN.json"] = index_en(items, lists_en, errors)
    if errors:
        fail(errors)
    for name, text in out.items():
        with open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="") as f:
            f.write(text)
    print(f"{', '.join(out)}")
    for y in years:
        k = Counter(r["kind"].startswith("해외") for r in of[y])
        print(f"{y}년: 전체 {len(of[y])}건, 한국 {k[False]}건, 해외 {k[True]}건")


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
    kr, ov, y = s["kr"], s["ov"], s["year"]
    if ko:
        w(f"English: [STATS{tag(y)}_EN.md](STATS{tag(y)}_EN.md)\n")
        w(f"# {y}년 보안사고 집계\n")
        w(f"- 기준일: {TODAY} (가장 늦은 공개일 {s['latest']})")
        w("- `index.json`에서 `scripts/make_stats.py`로 자동 생성합니다. 이 파일을 직접 고치지 않습니다.")
        w("- 같은 기준의 해설과 차트는 보고서 4·5장에 있고, 보고서는 매주 일요일 갱신합니다.")
        w("- '(추정)'은 침투 방식이 일부만 공개돼 추정한 건으로, 아래 건수에 포함돼 있습니다.\n")
    else:
        w(f"한국어: [STATS{tag(y)}.md](STATS{tag(y)}.md)\n")
        w(f"# {y} Security Incident Statistics\n")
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
    if y > FIRST_YEAR:
        w("2026년 1~10월은 2026년 12월부터 거슬러 모은 것이라 빠진 사고가 있을 수 있습니다. 전년 같은 달과의 건수 차이를 사고 증가로 읽지 마세요.\n" if ko else
          "January to October 2026 was collected retroactively from December 2026 and may miss incidents. Do not read the difference from the same month of 2026 as an increase in incidents.\n")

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
    med_k, med_o = ("-" if x["dmed"] is None else f"{x['dmed']}일" if ko else f"{x['dmed']} days" for x in (kr, ov))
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
        w("출처: ryan1a84, 「보안사고 기록 (건별)」, https://github.com/ryan1a84/cyber-security-incidents (CC BY 4.0). 활용 시 출처를 표기해 주세요. 자세한 방법은 [README](README.md#라이선스와-출처-표기)에 있습니다.")
    else:
        w("Source: ryan1a84, \"Security Incident Records (per incident)\", https://github.com/ryan1a84/cyber-security-incidents (CC BY 4.0). Please credit this source when you use it. See the [README](README_EN.md#license-and-attribution).")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
