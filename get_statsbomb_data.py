# =====================================================================
# Download StatsBomb Open Data for ONE competition and save 3 small files
# Run this in Google Colab: paste it into one cell and press Shift+Enter.
# =====================================================================
# Output files (upload all three back to Claude):
#   events.csv.gz   - every on-ball event (passes, shots, carries, ...) with key fields
#   matches.csv     - one row per match (teams, score, stage, stadium, ...)
#   lineups.csv     - one row per player spell on the pitch (positions, on/off times)
#
# Data: StatsBomb Open Data, https://github.com/statsbomb/open-data
# (free for research; credit StatsBomb as the data source)

import gzip, json
import pandas as pd
import requests

# ---- Which competition to download (change these two lines to pick another) ----
COMPETITION_NAME = "Women's World Cup"
SEASON_NAME = "2023"

BASE = "https://raw.githubusercontent.com/statsbomb/open-data/master/data"

def get(path):
    """Download one JSON file from the StatsBomb open-data repository."""
    r = requests.get(f"{BASE}/{path}", timeout=60)
    r.raise_for_status()
    return r.json()

def name(d):
    """StatsBomb stores categories as {'id': .., 'name': ..}; return the name (or None)."""
    return d.get("name") if isinstance(d, dict) else None

# ---- 1. Find the competition / season ids ----
comps = pd.DataFrame(get("competitions.json"))
sel = comps[(comps.competition_name == COMPETITION_NAME) & (comps.season_name == SEASON_NAME)]
if sel.empty:
    print(comps[["competition_name", "season_name"]].to_string())
    raise SystemExit("Competition not found - pick a name/season from the list above.")
comp_id, season_id = int(sel.competition_id.iloc[0]), int(sel.season_id.iloc[0])
print(f"Found {COMPETITION_NAME} {SEASON_NAME}: competition_id={comp_id}, season_id={season_id}")

# ---- 2. Matches ----
raw_matches = get(f"matches/{comp_id}/{season_id}.json")
matches = pd.DataFrame([{
    "match_id": m["match_id"],
    "match_date": m["match_date"],
    "kick_off": m.get("kick_off"),
    "competition_stage": name(m.get("competition_stage")),
    "home_team": m["home_team"]["home_team_name"],
    "away_team": m["away_team"]["away_team_name"],
    "home_score": m["home_score"],
    "away_score": m["away_score"],
    "stadium": name(m.get("stadium")),
    "referee": name(m.get("referee")),
} for m in raw_matches])
matches.to_csv("matches.csv", index=False)
print(f"{len(matches)} matches")

# ---- 3. Events (flattened to the fields needed for player-level analysis) ----
rows = []
for i, mid in enumerate(matches.match_id, 1):
    for e in get(f"events/{mid}.json"):
        p, s = e.get("pass", {}), e.get("shot", {})
        c, d, du = e.get("carry", {}), e.get("dribble", {}), e.get("duel", {})
        loc = e.get("location") or [None, None]
        pend = p.get("end_location") or [None, None]
        cend = c.get("end_location") or [None, None]
        rows.append({
            "match_id": mid,
            "index": e.get("index"),
            "period": e.get("period"),
            "minute": e.get("minute"),
            "second": e.get("second"),
            "type": name(e.get("type")),
            "possession": e.get("possession"),
            "possession_team": name(e.get("possession_team")),
            "play_pattern": name(e.get("play_pattern")),
            "team": name(e.get("team")),
            "player_id": (e.get("player") or {}).get("id"),
            "player": name(e.get("player")),
            "position": name(e.get("position")),
            "x": loc[0], "y": loc[1],
            "duration": e.get("duration"),
            "under_pressure": e.get("under_pressure"),
            # passes
            "pass_length": p.get("length"),
            "pass_end_x": pend[0], "pass_end_y": pend[1],
            "pass_outcome": name(p.get("outcome")),       # missing = completed
            "pass_height": name(p.get("height")),
            "pass_type": name(p.get("type")),
            "pass_shot_assist": p.get("shot_assist"),
            "pass_goal_assist": p.get("goal_assist"),
            # shots
            "shot_xg": s.get("statsbomb_xg"),
            "shot_outcome": name(s.get("outcome")),
            "shot_body_part": name(s.get("body_part")),
            "shot_type": name(s.get("type")),
            # carries, dribbles, duels
            "carry_end_x": cend[0], "carry_end_y": cend[1],
            "dribble_outcome": name(d.get("outcome")),
            "duel_type": name(du.get("type")),
            "duel_outcome": name(du.get("outcome")),
        })
    print(f"  events: match {i}/{len(matches)}", end="\r")
events = pd.DataFrame(rows)
events.to_csv("events.csv.gz", index=False, compression="gzip")
print(f"\n{len(events):,} events saved")

# ---- 4. Lineups (one row per position spell; 'to' is empty when the player finished the match) ----
lrows = []
for mid in matches.match_id:
    for team in get(f"lineups/{mid}.json"):
        for pl in team["lineup"]:
            spells = pl.get("positions") or [{}]   # players who never came on have no positions
            for sp in spells:
                lrows.append({
                    "match_id": mid,
                    "team": team["team_name"],
                    "player_id": pl["player_id"],
                    "player": pl["player_name"],
                    "country": name(pl.get("country")),
                    "position": sp.get("position"),
                    "from": sp.get("from"), "to": sp.get("to"),
                    "from_period": sp.get("from_period"), "to_period": sp.get("to_period"),
                    "start_reason": sp.get("start_reason"), "end_reason": sp.get("end_reason"),
                })
pd.DataFrame(lrows).to_csv("lineups.csv", index=False)
print(f"{len(lrows):,} lineup rows saved")

# ---- 5. Download the three files to your computer ----
try:
    from google.colab import files
    for f in ["events.csv.gz", "matches.csv", "lineups.csv"]:
        files.download(f)
except ImportError:
    print("Not running in Colab: the three files are in the current folder.")
