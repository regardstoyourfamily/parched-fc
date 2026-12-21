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
