# Parched FC

Gameweek planning app for Parched FC (SuperCoach EPL Draft).

- `index.html` — the app (Squad, Lineup, Players to watch)
- `data.js` — this gameweek's data; the only file that changes each week
- `manifest.webmanifest` + `icons/` — Home Screen and desktop install

## Put it online (GitHub Pages, free)

1. Sign in at github.com and create a new **public** repository called `parched-fc`.
2. On the empty repo page, click **uploading an existing file**, drag in everything from this folder (including the `icons` folder), and click **Commit changes**.
3. Go to **Settings › Pages**. Under *Build and deployment*, set Source to **Deploy from a branch**, branch **main**, folder **/ (root)**, then **Save**.
4. After a minute or two the app is live at `https://<your-username>.github.io/parched-fc/`.

## Install it

- **iPhone / iPad:** open the link in Safari › Share › **Add to Home Screen**.
- **Mac:** Safari › File › **Add to Dock**, or Chrome › ⋮ › Cast, save and share › **Install page as app**.
- **Windows:** Chrome or Edge › **Install app** icon in the address bar.

## Weekly update

Replace `data.js` in the repo with the new one (Add file › Upload files › Commit). Installed copies pick it up next time they open.

## Live data

`.github/workflows/refresh.yml` runs `scripts/refresh.py` every 4 hours. It writes `live/solio.json`
(next gameweek's club odds, top-15 lists, previous update for the ▲▼ arrows) and `live/fpl.json`
(kick-off times, injury news, set-piece orders, xG/xA). The app loads these on open and falls back
to `data.js` if they aren't there. The suggested XI is worked out in the app from these numbers.

## League file

`python scripts/league.py <ladder.json>` writes `league.js` from the SuperCoach ladder-and-fixtures response: team names, managers' first names, ladder and that round's draw. Personal account details in the response are never written. When the file's round matches the planning gameweek, the Opponent tab opens on that week's opponent automatically.

## Watch tab

- **This week:** every free agent's GW xSC against our weakest starter in his position; shows up to 3 who gain 1.0+ xSC.
- **Emerging:** top 8 free agents with at least one signal: average up (L3 and L5 above season), base rising and minutes up (from `history/sc-NN.json` snapshots, needs a snapshot 2–3 rounds back), or a top-5 fixture run over the next 5 GWs (`run` in `live/fpl.json`). Classed STRONG ADD / SPECULATIVE ADD / WATCHLIST against our weakest squad player in that position.

## FPL Cat start chances (trial)

The app fetches https://fplcat.com/api/v1/projections in the browser and shows "Start NN%" when a player is under 75%. It is not used in xSC. FPL points fields are ignored. Terms: credit "Projections: FPL Cat model" with a link, poll no faster than every 5 minutes, don't republish the raw data. For that reason the repo holds only owned players' start chances (`live/cat/gwNN.json`, last saved before the FPL deadline). `live/cat/results.json` grades them against a simple yardstick (share of games started x FPL availability) by Brier score, lower is better.

## Lockout tab and times

Every time in the app shows in the device's own time zone. Kick-offs are stored in UTC: `kickoffs_utc` in `live/fpl.json`, with `ko` in `data.js` as the fallback (use UTC ISO format at the weekly update). Team news = kick-off minus 75 minutes (`NEWS_MIN`).

## Injury swaps

When FPL lists one of our XI as out, `myXI()` brings in the best legal cover. `hold_gameweek()` in refresh.py keeps the current gameweek until its last kick-off, even if Solio has moved on.

## Edit XI

On Lineup and Lockout (ours) and Opponent (theirs, `pfc-xi-<team id>`, read by `oppXI()`). Saves his real SuperCoach XI in the browser (`pfc-xi`), per device and per gameweek. While set, `myXI()` returns it untouched, so Lineup, Lockout and the Opponent margin all follow it. Comparisons only show for players who haven't locked.

## Scores

Ours on Lineup, theirs on Opponent, once a match has kicked off. Points typed per player (`pfc-scores`, per device and gameweek); `notes.scores` in data.js pre-fills ours. `liveSide()` = points in + xSC for starters without a score. A starter on 0 did not play and triggers one auto-emergency: the lowest non-zero bench score.

## Weekly data from the Data Vault

Save `Current!A1:AX900` from the Vault as JSON, then `python scripts/vault.py current.json players.json owners.json` and `python scripts/weekly.py players.json owners.json <round>`. The ladder isn't in the Vault.

After any change to data.js, sc.js or league.js, bump the `?v=` stamp on their script tags in index.html, or browsers can keep the old copy for about 10 minutes.

## Gameweek tab

Solio's fixtures (projected goals, clean-sheet chance) and its top 15 for goals, assists and DefCon, tagged with the owner from sc.js. `v` on each list row in live/solio.json is the projected figure. FPL-scored lists (points, captains, bonus, transfers) are left out on purpose.
