"""Turn the Data Vault's Current tab into the two files weekly.py reads.

Usage: python scripts/vault.py <current-tab.json> <players-out.json> <ownership-out.json>

The input is the Sheets API response for Current!A1:AX900. Display names come
from history/names.json (player id -> surname), falling back to the full name
without its first word.
"""
import json
import os
import sys

STATS = {"goals": "goal_pts", "goal_assists": "assist_pts", "cleansheets": "cs_pts", "goalsconceded": "conceded_pts",
         "shots_on_target": "sot_pts", "key_passes": "key_pass_pts", "acc_crosses": "cross_pts", "succ_dribbles": "dribble_pts",
         "tackles_won": "tackle_pts", "aerials_won": "aerial_pts", "clearances": "clearance_pts", "interceptions": "intercept_pts",
         "blocked_shots": "block_pts", "dispossessed": "dispossessed_pts", "saves": "save_pts", "cards": "card_pts",
         "penalties": "penalty_pts", "penalties_conceded": "pen_conceded_pts", "own_goals": "own_goal_pts",
         "appearances": "appearances", "games": "games", "minutes_played": "tot_min", "points": "tot_pts"}


def main():
    v = json.load(open(sys.argv[1]))["values"]
    names = json.load(open(os.path.join(os.path.dirname(__file__), "..", "history", "names.json")))
    players, owners = [], {}
    for raw in v[1:]:
        r = dict(zip(v[0], raw + [""] * (len(v[0]) - len(raw))))
        n = lambda k: float(r[k] or 0)
        s = {"total_" + k: int(n(c)) for k, c in STATS.items()}
        s.update(avg=n("avg"), avg3=n("avg3"), avg5=n("avg5"))
        pid = int(r["player_id"])
        players.append({"id": pid, "last_name": names.get(str(pid)) or r["player"].split(" ", 1)[-1],
                        "team": {"abbrev": r["team"]}, "positions": [{"position": r["pos"]}],
                        "injury_suspension_status": r["injury_status"], "player_stats": [s]})
        owners[str(pid)] = {"trade_status": r["ownership"], **({"user_team_id": int(r["owner_team_id"])} if r["owner_team_id"] else {})}
    json.dump(players, open(sys.argv[2], "w"))
    json.dump(owners, open(sys.argv[3], "w"))
    print(len(players), "players, snapshot", v[1][0], "round", v[1][1])


if __name__ == "__main__":
    main()
