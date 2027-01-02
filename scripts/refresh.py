"""Refresh the live data for the Parched FC app.

Runs on GitHub Actions every 4 hours. Writes:
  live/solio.json  club odds for the next gameweek, top-15 player lists, and the previous update for change arrows
  live/cat/        FPL Cat trial: start chances for owned players saved before the deadline, then graded
  live/fpl.json    kick-off times, injury news and set-piece orders (skipped quietly if the FPL feed is unreachable)
"""
import json
import math
import os
import re
import sys
import unicodedata
import urllib.request
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

SOLIO_URL = "https://fpl.solioanalytics.com/api/data/latest.md"
FPL_URL = "https://fantasy.premierleague.com/api/"
OUT = os.path.join(os.path.dirname(__file__), "..", "live")
MEL = ZoneInfo("Australia/Melbourne")
UA = {"User-Agent": "Mozilla/5.0 (parched-fc refresh)"}

# Solio's club names -> three-letter codes used by SuperCoach.
CLUB_CODES = {
    "Arsenal": "ARS", "Aston Villa": "AVL", "Bournemouth": "BOU", "Brentford": "BRE", "Brighton": "BHA",
    "Burnley": "BUR", "Chelsea": "CHE", "Coventry": "COV", "Crystal Palace": "CRY", "Everton": "EVE",
    "Fulham": "FUL", "Hull": "HUL", "Ipswich": "IPS", "Leeds": "LEE", "Leicester": "LEI", "Liverpool": "LIV",
    "Man City": "MCI", "Man Utd": "MUN", "Newcastle": "NEW", "Nott'm Forest": "NFO", "Nottingham Forest": "NFO",
    "Southampton": "SOU", "Spurs": "TOT", "Tottenham": "TOT", "Sunderland": "SUN", "West Ham": "WHU", "Wolves": "WOL",
}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def tables(md):
    """Return {section title (lower case): [row dicts]} for every markdown table under a ## heading."""
    out, title, header = {}, None, None
    for line in md.splitlines():
        if line.startswith("## "):
            title, header = line[3:].strip().lower(), None
            out[title] = []
        elif title and line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if header is None:
                header = cells
            elif set("".join(cells)) <= set("-: "):
                continue
            else:
                out[title].append(dict(zip(header, cells)))
    return out


def section(t, words):
    for k, v in t.items():
        if all(w in k for w in words):
            return v
    return []


def num(s):
    try:
        return float(str(s).replace("%", "").replace("£", "").replace("m", ""))
    except ValueError:
        return None


def fix_text(fx):
    fx = fx.strip()
    return "v " + fx[3:] if fx.startswith("vs ") else fx


def club_code(name):
    """Solio mixes short and full names ("Leeds", "Leeds United"), so try both."""
    name = name.strip()
    short = re.sub(r"\s+(United|City|Town|Hotspur|Albion|Wanderers|and Hove Albion|& Hove Albion)$", "", name)
    full = {"Manchester City": "MCI", "Manchester United": "MUN", "Man United": "MUN"}
    code = CLUB_CODES.get(name) or full.get(name) or CLUB_CODES.get(short)
    if name and not code:
        print("WARNING: unknown Solio club name:", name)
    return code


def parse_solio(md):
    t = tables(md)
    gw = re.search(r"Gameweek (\d+)", md)
    gen = re.search(r"Generated: (\S+)", md)
    deadline = re.search(r"deadline: (\S+)", md)
    clubs = {}

    def put(code, **kw):
        clubs.setdefault(code, {}).update({k: v for k, v in kw.items() if v is not None})

    for row in section(t, ["attacking fixtures"]):
        code = club_code(row.get("Team", ""))
        if code:
            put(code, gf=num(row.get("Proj. G For")), ga=num(row.get("Proj. G Against")), fix=fix_text(row.get("Fixtures", "")))
    for row in section(t, ["clean sheet"]):
        code = club_code(row.get("Team", ""))
        if code:
            put(code, ga=num(row.get("Proj. G Against")), cs=num(row.get("CS %")), fix=fix_text(row.get("Fixtures", "")))

    # Fill opponents from the other side of each single fixture: their goals for = our goals against.
    for _ in range(2):
        for code, c in list(clubs.items()):
            fx = c.get("fix", "")
            m = re.fullmatch(r"(v|@) ([A-Z]{3})", fx)
            if not m:
                continue  # double gameweek or unknown: no inference
            opp = m.group(2)
            o = clubs.setdefault(opp, {})
            o.setdefault("fix", ("@ " if m.group(1) == "v" else "v ") + code)
            if c.get("ga") is not None:
                o.setdefault("gf", c["ga"])
            if c.get("gf") is not None:
                o.setdefault("ga", c["gf"])

    for c in clubs.values():
        if c.get("cs") is None and c.get("ga") is not None:
            c["cs"] = round(100 * math.exp(-c["ga"]))  # same Poisson link Solio's own figures follow

    def plist(words, col):
        rows = []
        for row in section(t, words):
            rows.append({"rank": int(row.get("#", 0) or 0), "player": row.get("Player", ""), "team": row.get("Team", ""), "pos": row.get("Pos", ""), "v": num(row.get(col))})
        return rows

    return {
        "gw": int(gw.group(1)) if gw else None,
        "generated": gen.group(1) if gen else None,
        "deadline": deadline.group(1) if deadline else None,
        "clubs": clubs,
        "goals": plist(["projected goals"], "prG"),
        "assists": plist(["projected assists"], "prA"),
        "defcon": plist(["defcon"], "DefCon %"),
    }


def ko_text(iso):
    dt = datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(MEL)
    return dt.strftime("%a ") + dt.strftime("%I:%M%p").lstrip("0").lower()


def parse_fpl(gw, boot):
    teams = {t["id"]: t["short_name"] for t in boot["teams"]}
    ko, ko_utc = {}, {}
    if gw:
        for f in json.loads(get(FPL_URL + "fixtures/?event=%d" % gw)):
            if f.get("kickoff_time"):
                k = ko_text(f["kickoff_time"])
                for side in ("team_h", "team_a"):
                    ko.setdefault(teams[f[side]], k)  # first fixture if a double gameweek
                    ko_utc.setdefault(teams[f[side]], f["kickoff_time"])
    # Historical team baselines from finished results (facts only, no FPL scoring or projections).
    base, run = {}, {}
    allfx = json.loads(get(FPL_URL + "fixtures/"))
    # Each club's fixtures for the next five gameweeks (opponent and venue only)
    if gw:
        for f in sorted(allfx, key=lambda f: (f.get("event") or 99, f.get("kickoff_time") or "")):
            ev = f.get("event")
            if ev and gw <= ev < gw + 5:
                h, a = teams[f["team_h"]], teams[f["team_a"]]
                run.setdefault(h, []).append([ev, a, 1])
                run.setdefault(a, []).append([ev, h, 0])
    for f in allfx:
        if not f.get("finished") or f.get("team_h_score") is None:
            continue
        for side, other, venue in (("team_h", "team_a", "home"), ("team_a", "team_h", "away")):
            code = teams[f[side]]
            gf, ga = f[side + "_score"], f[other + "_score"]
            b = base.setdefault(code, {"games": 0, "gf": 0, "ga": 0, "cs": 0, "home": {"games": 0, "gf": 0, "ga": 0}, "away": {"games": 0, "gf": 0, "ga": 0}})
            b["games"] += 1; b["gf"] += gf; b["ga"] += ga; b["cs"] += 1 if ga == 0 else 0
            v = b[venue]; v["games"] += 1; v["gf"] += gf; v["ga"] += ga
    # Once a gameweek is under way, FPL's "next round" chance is about the week after
    chance = "chance_of_playing_this_round" if any(ev["id"] == gw and ev["is_current"] for ev in boot["events"]) else "chance_of_playing_next_round"
    players = []
    for e in boot["elements"]:
        orders = {"pen": e.get("penalties_order"), "cor": e.get("corners_and_indirect_freekicks_order"), "dfk": e.get("direct_freekicks_order")}
        if e.get("minutes", 0) > 0 or e.get("status") != "a":
            players.append({"id": e["id"], "name": e["web_name"], "second": e.get("second_name", ""), "team": teams[e["team"]],
                            "status": e.get("status"), "chance": e.get(chance),
                            "news": e.get("news", ""), **orders,
                            "xg": e.get("expected_goals"), "xa": e.get("expected_assists")})
    now = datetime.now(MEL)
    return {"gw": gw, "fetched": now.strftime("%d %b ") + now.strftime("%I:%M%p").lstrip("0").lower(),
            "fetched_utc": now.astimezone(ZoneInfo("UTC")).strftime("%Y-%m-%dT%H:%M:%SZ"), "kickoffs": ko, "kickoffs_utc": ko_utc, "players": players, "teams": base, "run": run}


def write(name, data):
    path = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=1, sort_keys=True)


CAT_URL = "https://fplcat.com/api/v1/projections"
CAT_NOTE = "Projections: FPL Cat model, https://fplcat.com. Trial record for our league's owned players only."


def norm(s):
    s = unicodedata.normalize("NFD", s or "").lower()
    return "".join(c for c in s if "a" <= c <= "z")


def owned_players():
    """(name, club) for every player owned in our league, from the weekly SuperCoach file."""
    text = open(os.path.join(os.path.dirname(__file__), "..", "sc.js"), encoding="utf-8").read()
    sc = json.loads(text[text.index("{"):text.rindex("}") + 1])
    return [(r["name"], r["club"]) for rows in sc["teams"].values() for r in rows]


def save_cat(boot):
    """Before the deadline, save each owned player's start chance beside a simple yardstick.

    base = share of his club's games started so far x FPL availability. FPL Cat must beat it to earn a place in xSC.
    """
    cat = json.loads(get(CAT_URL))
    if datetime.now(timezone.utc) >= datetime.fromisoformat(cat["deadline"].replace("Z", "+00:00")):
        return "deadline passed, kept the saved numbers"
    start = {p["id"]: p.get("start_chance") for p in cat["players"]}
    teams = {t["id"]: t["short_name"] for t in boot["teams"]}
    done = max(1, sum(1 for e in boot["events"] if e["finished"]))
    rows, missed = [], []
    for name, club in owned_players():
        n = norm(name)
        hits = [e for e in boot["elements"] if teams[e["team"]] == club
                and n in (norm(e["web_name"]), norm(e["second_name"]), norm(e["web_name"].split(".")[-1]))]
        if len(hits) != 1:
            last = norm(re.split(r"[\s.]+", name)[-1])
            hits = [e for e in boot["elements"] if teams[e["team"]] == club
                    and last in (norm(e["web_name"]), norm(re.split(r"[\s.]+", e["web_name"])[-1]), norm(e["second_name"].split(" ")[-1]))]
        if len(hits) != 1 or start.get(hits[0]["id"]) is None:
            missed.append(name)
            continue
        e = hits[0]
        chance = e.get("chance_of_playing_next_round")
        avail = chance / 100 if chance is not None else (1 if e["status"] == "a" else 0)
        rows.append({"id": e["id"], "name": name, "club": club, "cat": round(start[e["id"]], 2),
                     "base": round(min(1, e.get("starts", 0) / done) * avail, 2)})
    write(os.path.join("cat", "gw%02d.json" % cat["gameweek"]),
          {"credit": CAT_NOTE, "gw": cat["gameweek"], "computed_at": cat.get("computed_at"), "players": rows, "missed": missed})
    return "GW%d saved, %d players, %d unmatched" % (cat["gameweek"], len(rows), len(missed))


def grade_cat(boot):
    """Once a gameweek is finished, compare both forecasts with who actually started (Brier score, lower is better)."""
    folder = os.path.join(OUT, "cat")
    path = os.path.join(folder, "results.json")
    res = json.load(open(path)) if os.path.exists(path) else {"credit": CAT_NOTE, "gws": {}}
    for ev in boot["events"]:
        gw, src = str(ev["id"]), os.path.join(folder, "gw%02d.json" % ev["id"])
        if gw in res["gws"] or not os.path.exists(src) or not (ev["finished"] and ev["data_checked"]):
            continue
        live = json.loads(get(FPL_URL + "event/%s/live/" % gw))
        began = {e["id"]: 1 if e["stats"].get("starts") else 0 for e in live["elements"]}
        ps = [p for p in json.load(open(src))["players"] if p["id"] in began]
        if not ps:
            continue
        score = lambda k, rows: round(sum((p[k] - began[p["id"]]) ** 2 for p in rows) / len(rows), 4)
        doubt = [p for p in ps if p["cat"] < 0.75]
        res["gws"][gw] = {"n": len(ps), "cat": score("cat", ps), "base": score("base", ps), "doubtful": len(doubt),
                          "doubtful_started": sum(began[p["id"]] for p in doubt)}
        write(os.path.join("cat", "results.json"), res)
    return "graded %d gameweeks" % len(res["gws"])


def hold_gameweek(old, new):
    """Solio can move to the next gameweek mid-weekend. Keep the current one until its last match has kicked off."""
    path = os.path.join(OUT, "fpl.json")
    if not old.get("clubs") or old.get("gw") == new["gw"] or not os.path.exists(path):
        return False
    fpl = json.load(open(path))
    last = max((fpl.get("kickoffs_utc") or {}).values(), default="")
    return fpl.get("gw") == old["gw"] and datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") < last


def freeze_started(fpl):
    """Once a player's match has kicked off, keep his pre-match status: a ban or injury picked up in it is for the next gameweek."""
    path = os.path.join(OUT, "fpl.json")
    old = json.load(open(path)) if os.path.exists(path) else {}
    if old.get("gw") != fpl["gw"]:
        return fpl
    before = {p.get("id"): p for p in old["players"]}
    for p in fpl["players"]:
        o = before.get(p["id"])
        if o and (fpl["kickoffs_utc"].get(p["team"]) or "9") <= fpl["fetched_utc"]:
            p.update({k: o[k] for k in ("status", "chance", "news")})
    return fpl


def main():
    path = os.path.join(OUT, "solio.json")
    old = json.load(open(path)) if os.path.exists(path) else {}
    new = parse_solio(get(SOLIO_URL))
    if hold_gameweek(old, new):
        print("Solio has moved to GW%s; holding GW%s until its last kick-off" % (new["gw"], old["gw"]))
        new = old
    if not new["clubs"]:
        sys.exit("Solio page had no club tables; leaving the old file in place")
    if len(new["clubs"]) < 20:
        print("WARNING: only %d clubs in the Solio feed" % len(new["clubs"]))
    same = old.get("generated") == new["generated"]
    if not same or set(old.get("clubs", {})) != set(new["clubs"]) or "v" not in (old.get("goals") or [{}])[0]:  # also rewrite when a parser fix finds more clubs
        if same:
            new["prev"], new["prevGenerated"] = old.get("prev"), old.get("prevGenerated")
        elif old.get("clubs") and old.get("gw") == new["gw"] and old["clubs"] != new["clubs"]:
            new["prev"], new["prevGenerated"] = old["clubs"], old.get("generated")
        elif old.get("gw") == new["gw"]:
            new["prev"], new["prevGenerated"] = old.get("prev"), old.get("prevGenerated")
        write("solio.json", new)
        stamp = (new["generated"] or "").replace(":", "").replace("-", "")[:13]
        if stamp:
            write(os.path.join("history", "solio-%s.json" % stamp), new)  # kept for backtesting
        print("solio.json updated:", new["gw"], new["generated"])
    try:
        boot = json.loads(get(FPL_URL + "bootstrap-static/"))
        write("fpl.json", freeze_started(parse_fpl(new["gw"], boot)))
        print("fpl.json updated")
        for step in (save_cat, grade_cat):  # trial only: a failure here never affects the app
            try:
                print("FPL Cat:", step(boot))
            except Exception as exc:
                print("FPL Cat skipped:", step.__name__, exc)
    except Exception as exc:  # FPL sometimes blocks cloud servers; the app falls back to the weekly data
        print("FPL feed skipped:", exc)


if __name__ == "__main__":
    main()
