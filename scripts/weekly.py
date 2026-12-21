"""Weekly SuperCoach update for the Parched FC app.

Usage: python scripts/weekly.py <players-cf.json> <ownership.json> <stats_through_round> [team_id]

Reads the two files pulled from SuperCoach after lockout and writes sc.js:
  - our squad with every SuperCoach scoring component (season totals, already in points)
  - positional per-90 averages, used to steady small samples
  - every eligible free agent's scoring rows for the Watch tab
  - history/sc-NN.json, a snapshot used to work out recent base in later weeks
"""
import json
import os
import sys

TEAM_ID = 5738  # Parched FC
POS = {"GKP": "GK", "DEF": "DEF", "MID": "MID", "FWD": "FWD"}
SWAP_FOR = {"DEF": None, "MID": None, "FWD": None}


def t(s, k):
    return s.get("total_" + k) or 0


def components(s):
    """Split a player's season total into the xSC buckets. Every field is already SuperCoach points."""
    return {
        "app": t(s, "appearances"),
        "def": t(s, "tackles_won") + t(s, "interceptions") + t(s, "clearances") + t(s, "aerials_won") + t(s, "blocked_shots"),
        "att": t(s, "key_passes") + t(s, "acc_crosses") + t(s, "succ_dribbles") + t(s, "shots_on_target"),
        "ga": t(s, "goals") + t(s, "goal_assists"),
        "cs": t(s, "cleansheets"),
        "gc": t(s, "goalsconceded"),
        "saves": t(s, "saves"),
        "neg": t(s, "dispossessed") + t(s, "cards") + t(s, "own_goals") + t(s, "penalties_conceded") + t(s, "penalties"),
    }


def display(p):
    n = p["last_name"]
    return n[0].upper() + n[1:]


def row(p):
    s = p["player_stats"][0]
    g = s.get("total_games") or 0
    m = s.get("total_minutes_played") or 0
    c = components(s)
    total = s.get("total_points") or 0
    return {
        "id": p["id"], "name": display(p), "club": p["team"]["abbrev"], "pos": POS[p["positions"][0]["position"]],
        "games": g, "mins": m, "n60": max(0, c["app"] - g), "total": total,
        "avg": round(s.get("avg") or 0, 2), "avg3": round(s.get("avg3") or 0, 2), "avg5": round(s.get("avg5") or 0, 2),
        "base": round((total - c["ga"] - c["cs"]) / g, 1) if g else 0,
        "mpg": round(m / g) if g else 0, "comp": c,
        "_opp3": s.get("opp3") or {},
    }


def main():
    players_path, owners_path, through = sys.argv[1], sys.argv[2], int(sys.argv[3])
    team = int(sys.argv[4]) if len(sys.argv) > 4 else TEAM_ID
    players = json.load(open(players_path))
    owners = json.load(open(owners_path))
    status = {int(k): v for k, v in owners.items()}
    rows = [row(p) for p in players if p.get("player_stats")]

    # Positional per-90 averages from regular players, to steady small samples.
    pos_avg = {}
    for pos in POS.values():
        pool = [r for r in rows if r["pos"] == pos and r["mins"] >= 450]
        mins = sum(r["mins"] for r in pool) or 1
        pos_avg[pos] = {k: round(sum(r["comp"][k] for r in pool) / mins * 90, 3) for k in ("def", "att", "ga", "saves", "neg")}

    order = {"GK": 0, "DEF": 1, "MID": 2, "FWD": 3}
    teams = {}
    for r in rows:
        owner = status.get(r["id"], {}).get("user_team_id")
        if owner:
            teams.setdefault(str(owner), []).append(r)
    for lst in teams.values():
        lst.sort(key=lambda r: (order[r["pos"]], -r["avg"]))
    squad = teams.get(str(team), [])

    # Snapshot of every player's running totals, so later weeks can work out recent base from the difference.
    root = os.path.join(os.path.dirname(__file__), "..")
    hist = os.path.join(root, "history")
    os.makedirs(hist, exist_ok=True)
    snap = {str(r["id"]): [r["games"], r["mins"], r["total"], r["comp"]["ga"], r["comp"]["cs"], r["n60"]] for r in rows}
    with open(os.path.join(hist, "sc-%02d.json" % through), "w") as f:
        json.dump(snap, f, separators=(",", ":"))
    # Oldest snapshot within the last 3 rounds (needs 2+ rounds back to say anything)
    old = None
    for back in (3, 2):
        fp = os.path.join(hist, "sc-%02d.json" % (through - back))
        if os.path.exists(fp):
            old, window = json.load(open(fp)), back
            break

    # Free agents: every outfield player with real minutes, with full scoring rows so the app can run xSC on them.
    by_id = {p["id"]: p for p in players}
    fa = []
    for r in rows:
        if r["pos"] == "GK" or status.get(r["id"], {}).get("trade_status") != "free_agent":
            continue
        if r["games"] < 3 or r["mins"] < 200 or by_id[r["id"]].get("injury_suspension_status") == "Injury":
            continue
        o = old.get(str(r["id"])) if old else None
        if o:
            dg = r["games"] - o[0]
            if dg >= 2:
                r["baseR"] = round((r["total"] - o[2] - (r["comp"]["ga"] - o[3]) - (r["comp"]["cs"] - o[4])) / dg, 1)
                r["mpgR"] = round((r["mins"] - o[1]) / dg)
                r["gR"], r["win"] = dg, window
        r.pop("_opp3", None)
        fa.append(r)

    for lst in teams.values():
        for r in lst:
            r.pop("_opp3", None)
    out = {"statsThrough": through, "rounds": through, "myTeam": str(team), "posAvg": pos_avg,
           "squad": squad, "teams": teams, "fa": fa}
    path = os.path.join(root, "sc.js")
    with open(path, "w") as f:
        f.write("// Generated by scripts/weekly.py from the SuperCoach pull. Season totals are SuperCoach points.\n")
        f.write("window.PFC_SC = " + json.dumps(out, ensure_ascii=False, indent=1) + ";\n")
    print(f"sc.js: {len(squad)} squad, {len(teams)} teams, {len(fa)} free agents, through GW{through}")


if __name__ == "__main__":
    main()
