"""Build league.js from the SuperCoach ladder-and-fixtures response.

Usage: python scripts/league.py <ladder.json>

Keeps only team names, managers' first names, ladder numbers and the round's
fixtures. Personal account details in the response (email, phone, address)
are never written, because the repo is public.
"""
import json, sys

def main():
    src = json.load(open(sys.argv[1], encoding="utf-8"))
    teams, rnd = {}, None
    for r in src["ladder"]:
        t = r["userTeam"]; rnd = r["round"]
        teams[str(t["id"])] = {
            "name": t["teamname"], "manager": t["user"]["first_name"],
            "pos": r["position"], "w": r["wins"], "l": r["losses"], "d": r["draws"],
            "pts": r["points"], "pf": r["points_for"], "pa": r["points_against"],
            "w5": r["wins_last5"], "l5": r["losses_last5"],
        }
    fixtures = [[str(f["user_team1"]["id"]), str(f["user_team2"]["id"]),
                 f["user_team1"]["stats"][0]["points"], f["user_team2"]["stats"][0]["points"]]
                for f in src["fixtures"]]
    out = {"round": rnd, "teams": teams, "fixtures": fixtures}
    with open("league.js", "w", encoding="utf-8") as fh:
        fh.write("window.PFC_LEAGUE = " + json.dumps(out, ensure_ascii=False, indent=1) + ";\n")
    print(f"round {rnd}: {len(teams)} teams, {len(fixtures)} fixtures")

if __name__ == "__main__":
    main()
