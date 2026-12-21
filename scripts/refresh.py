"""Refresh the live data for the Parched FC app.

Runs on GitHub Actions every 4 hours. Writes:
  live/solio.json  club odds for the next gameweek, top-15 player lists, and the previous update for change arrows
  live/fpl.json    kick-off times, injury news and set-piece orders (skipped quietly if the FPL feed is unreachable)
"""
import json
import math
import os
import re
import sys
import urllib.request
from datetime import datetime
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


def parse_solio(md):
    t = tables(md)
    gw = re.search(r"Gameweek (\d+)", md)
    gen = re.search(r"Generated: (\S+)", md)
    deadline = re.search(r"deadline: (\S+)", md)
    clubs = {}

    def put(code, **kw):
        clubs.setdefault(code, {}).update({k: v for k, v in kw.items() if v is not None})

    for row in section(t, ["attacking fixtures"]):
        code = CLUB_CODES.get(row.get("Team", ""))
        if code:
            put(code, gf=num(row.get("Proj. G For")), ga=num(row.get("Proj. G Against")), fix=fix_text(row.get("Fixtures", "")))
    for row in section(t, ["clean sheet"]):
        code = CLUB_CODES.get(row.get("Team", ""))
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

    def plist(words):
        rows = []
        for row in section(t, words):
            rows.append({"rank": int(row.get("#", 0) or 0), "player": row.get("Player", ""), "team": row.get("Team", ""), "pos": row.get("Pos", "")})
        return rows

    return {
        "gw": int(gw.group(1)) if gw else None,
        "generated": gen.group(1) if gen else None,
        "deadline": deadline.group(1) if deadline else None,
        "clubs": clubs,
        "goals": plist(["projected goals"]),
        "assists": plist(["projected assists"]),
        "defcon": plist(["defcon"]),
    }


def ko_text(iso):
    dt = datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(MEL)
    return dt.strftime("%a ") + dt.strftime("%I:%M%p").lstrip("0").lower()


def parse_fpl(gw):
    boot = json.loads(get(FPL_URL + "bootstrap-static/"))
    teams = {t["id"]: t["short_name"] for t in boot["teams"]}
    ko = {}
    if gw:
        for f in json.loads(get(FPL_URL + "fixtures/?event=%d" % gw)):
            if f.get("kickoff_time"):
                k = ko_text(f["kickoff_time"])
                for side in ("team_h", "team_a"):
                    ko.setdefault(teams[f[side]], k)  # first fixture if a double gameweek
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
    players = []
    for e in boot["elements"]:
        orders = {"pen": e.get("penalties_order"), "cor": e.get("corners_and_indirect_freekicks_order"), "dfk": e.get("direct_freekicks_order")}
        if e.get("minutes", 0) > 0 or e.get("status") != "a":
            players.append({"name": e["web_name"], "second": e.get("second_name", ""), "team": teams[e["team"]],
                            "status": e.get("status"), "chance": e.get("chance_of_playing_next_round"),
                            "news": e.get("news", ""), **orders,
                            "xg": e.get("expected_goals"), "xa": e.get("expected_assists")})
    now = datetime.now(MEL)
    return {"gw": gw, "fetched": now.strftime("%d %b ") + now.strftime("%I:%M%p").lstrip("0").lower(),
            "kickoffs": ko, "players": players, "teams": base, "run": run}


def write(name, data):
    path = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=1, sort_keys=True)


def main():
    path = os.path.join(OUT, "solio.json")
    old = json.load(open(path)) if os.path.exists(path) else {}
    new = parse_solio(get(SOLIO_URL))
    if not new["clubs"]:
        sys.exit("Solio page had no club tables; leaving the old file in place")
    if old.get("generated") != new["generated"]:
        if old.get("clubs") and old.get("gw") == new["gw"] and old["clubs"] != new["clubs"]:
            new["prev"], new["prevGenerated"] = old["clubs"], old.get("generated")
        elif old.get("gw") == new["gw"]:
            new["prev"], new["prevGenerated"] = old.get("prev"), old.get("prevGenerated")
        write("solio.json", new)
        stamp = (new["generated"] or "").replace(":", "").replace("-", "")[:13]
        if stamp:
            write(os.path.join("history", "solio-%s.json" % stamp), new)  # kept for backtesting
        print("solio.json updated:", new["gw"], new["generated"])
    try:
        write("fpl.json", parse_fpl(new["gw"]))
        print("fpl.json updated")
    except Exception as exc:  # FPL sometimes blocks cloud servers; the app falls back to the weekly data
        print("FPL feed skipped:", exc)


if __name__ == "__main__":
    main()
