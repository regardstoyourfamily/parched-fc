"""Build the separate league-wide squads app from this app's shared model code.

Usage: python scripts/build_league.py <output folder>
Carries over: styling, live data, xSC model, player rows, all ten squads.
Leaves out: opponent, free agents, notes and anything else specific to our team.
"""
import json, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
rd = lambda p: open(os.path.join(ROOT, p), encoding="utf-8").read()
obj = lambda t: json.loads(t[t.index("{"):t.rindex("}") + 1])
between = lambda t, a, b: t[t.index(a):t.index(b, t.index(a))]


def swap(text, pairs):
    for a, b in pairs:
        if a not in text:
            sys.exit("build_league: expected text not found: " + a[:70])
        text = text.replace(a, b)
    return text


def main():
    out = sys.argv[1]
    for d in ("live", "scripts", "icons", ".github/workflows"):
        os.makedirs(os.path.join(out, d), exist_ok=True)
    def wr(path, text):
        with open(os.path.join(out, path), "w", encoding="utf-8") as f:
            f.write(text)

    html, data = rd("index.html"), rd("data.js")
    sc, lg = obj(rd("sc.js")), obj(rd("league.js"))

    # Squads: owned players and position averages only. Free agents and "my team" stay out.
    teams = {i: {"name": lg["teams"][i]["name"], "players": rows} for i, rows in sc["teams"].items()}
    wr("squads.js", "window.LEAGUE_SQUADS = " + json.dumps(
        {"statsThrough": sc["statsThrough"], "posAvg": sc["posAvg"], "teams": teams}, ensure_ascii=False, separators=(",", ":")) + ";\n")
    colors = between(data, "  colors: {", "  // Fallback club numbers")
    clubs = between(data, "  clubs: {", "  // The previous Solio")
    forms = re.search(r"  formations: \[.*?\],\n", data).group(0)
    upd = re.search(r"  updated: \{.*?\},\n", data).group(0)
    gw = re.search(r"  gw: \d+,\n", data).group(0)
    wr("data.js", "// Club colours, legal formations and fallback numbers used until the live files load.\nwindow.LEAGUE_DATA = {\n" + gw + upd + colors + clubs + forms + "  prevClubs: {}\n};\n")

    css = between(html, "<style>", "</style>")
    css = swap(css, [("padding-bottom: calc(84px + env", "padding-bottom: calc(32px + env")])
    css += """  .pick { margin: 14px 20px 0; position: relative; }
  .pick select { -webkit-appearance: none; appearance: none; width: 100%; font: inherit; font-size: 17px; font-weight: 600; color: var(--text);
    background: var(--card); border: 1px solid #3A3A3C; border-radius: 14px; min-height: 52px; padding: 0 44px 0 16px; cursor: pointer; }
  .pick select:focus-visible { outline: 2px solid var(--orange); outline-offset: 2px; }
  .pick svg { position: absolute; right: 16px; top: 50%; transform: translateY(-50%); pointer-events: none; }
"""
    core = between(html, "  const D = window.PFC_DATA;", "  // ---------- Lineup: recommended XI")
    core = swap(core, [
        ("window.PFC_DATA", "window.LEAGUE_DATA"), ("window.PFC_SC", "window.LEAGUE_SQUADS"),
        ("  D.squad = SC.squad; D.fa = SC.fa || []; D.statsThrough = SC.statsThrough;\n", ""),
        ("'https://raw.githubusercontent.com/regardstoyourfamily/parched-fc/main/live/'",
         "/\\.github\\.io$/.test(location.hostname)\n    ? `https://raw.githubusercontent.com/${location.hostname.split('.')[0]}/${location.pathname.split('/')[1]}/main/live/` : 'live/'"),
        ('<div class="brand">PARCHED FC</div>', '<div class="brand">WHATSAPP STINKS</div>'),
        ("Send the new SuperCoach data to refresh your squad and free agents.", "Squads update after the next weekly data drop."),
        ("(squadList || D.squad)", "squadList"),
        ("  // My written note only counts if it is about the pair on show\n  const noteFits = (note, a, b) => !!note && [a, b].every(p => note.toLowerCase().includes(p.name.toLowerCase()));\n", ""),
    ])
    helpers = between(html, "  const CS_PTS = {", "  function lineup() {")
    page = f"""<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>WhatsApp Stinks · Squads</title>
<meta name="description" content="Every squad's best XI for the coming gameweek">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Squads">
<meta name="theme-color" content="#000000">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
<link rel="manifest" href="manifest.webmanifest">
{css}</style>
</head>
<body>
<div class="wrap"><main id="squads"></main></div>
<script src="data.js"></script>
<script src="squads.js"></script>
<script>
(function () {{
{core}{helpers}
  // ---------- One tab: any squad's best XI and bench ----------
  const IDS = Object.keys(SC.teams).sort((a, b) => SC.teams[a].name.localeCompare(SC.teams[b].name));
  let sel = null;
  try {{ sel = localStorage.getItem('league-squad'); }} catch (e) {{ /* storage unavailable */ }}
  if (!SC.teams[sel]) sel = IDS[0];
  function squads() {{
    const A = autoLineup(SC.teams[sel].players), t = A.tight;
    const counts = {{ easy: 0, tags: 0, flags: 0 }};
    const list = ps => `<div class="list">${{ps.map(p => fixtureRow(p, counts)).join('')}}</div>`;
    const xi = GROUPS.map(([label, pos]) => {{
      const ps = A.xi.filter(p => p.pos === pos);
      return ps.length ? `<div class="section"><div class="label">${{label}}</div>${{list(ps)}}</div>` : '';
    }}).join('');
    const bench = `<div class="section" style="padding-top:24px"><div class="label">BENCH</div>${{list(A.bench.slice().sort((a, b) => ORDER[a.pos] - ORDER[b.pos]))}}</div>`;
    const tile = (label, v, on) => `<div class="tile"><small>${{label}}</small><b style="color:${{v ? on : 'var(--text)'}}">${{v}}</b></div>`;
    const tiles = `<div class="tiles">${{tile('Cautions', counts.easy, '#FFD60A')}}${{tile('Solio tags', counts.tags, 'var(--orange)')}}${{tile('Flagged', counts.flags, '#FF6961')}}</div>`;
    const pick = `<div class="pick"><select id="squad" aria-label="Choose a squad">${{IDS.map(i => `<option value="${{i}}"${{i === sel ? ' selected' : ''}}>${{esc(SC.teams[i].name)}}</option>`).join('')}}</select>
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#98989F" stroke-width="2.4" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></div>`;
    const card = t ? `<div class="callout"><b>Closest call</b>${{compareCard(t.s, t.b)}}${{(x => x ? `<p style="margin-top:10px">${{esc(x)}}</p>` : '')(explain(t.s, t.b))}}</div>` : '';
    const foot = `<p class="why" style="padding:16px 20px 0;font-size:12px">The best XI on paper, not the manager's actual pick. xSC = expected SuperCoach points, from each player's season scoring, minutes and availability, plus Solio's clean-sheet chance and goals for and against. Tap a player for the breakdown. SuperCoach stats through GW${{SC.statsThrough}}. Squads can be out of date if someone has made a move since.</p>`;
    return header('Squads', `GW${{L.gw}} · ${{A.f}} · ${{A.total.toFixed(1)}} xSC`, updatedLine()) + staleBanner() + pick + tiles + card + xi + bench + foot + catCredit();
  }}
  const el = document.getElementById('squads');
  const show = () => {{ if (document.activeElement && document.activeElement.id === 'squad' && el.dataset.open) return; el.innerHTML = squads(); }};
  el.addEventListener('focusin', e => {{ if (e.target.id === 'squad') el.dataset.open = '1'; }});   // don't redraw under an open dropdown
  el.addEventListener('focusout', () => {{ delete el.dataset.open; }});
  el.addEventListener('change', e => {{
    if (e.target.id !== 'squad') return;
    sel = e.target.value; delete el.dataset.open;
    try {{ localStorage.setItem('league-squad', sel); }} catch (err) {{ /* storage unavailable */ }}
    el.innerHTML = squads(); window.scrollTo(0, 0);
  }});
  const refresh = () => {{
    loadCat().then(ok => {{ if (ok) show(); }});
    Promise.all([getJSON('solio.json'), getJSON('fpl.json')]).then(([s, f]) => {{ if (s || f) {{ L = buildLive(s, f); show(); }} }});
  }};
  L = buildLive(null, null);
  show(); refresh();
  document.addEventListener('visibilitychange', () => {{ if (document.visibilityState === 'visible') refresh(); }});
}})();
</script>
</body>
</html>
"""
    wr("index.html", page)

    # Its own 4-hourly refresh, without the FPL Cat trial.
    ref = rd("scripts/refresh.py")
    ref = ref.replace(between(ref, 'CAT_URL = "', "def main():"), "")
    ref = ref.replace(between(ref, "        for step in (save_cat", "    except Exception as exc:  # FPL"), "")
    ref = swap(ref, [("Parched FC app", "league squads app"), ("(parched-fc refresh)", "(league squads refresh)"), ("import unicodedata\n", ""),
                     ("  live/cat/        FPL Cat trial: start chances for owned players saved before the deadline, then graded\n", ""),
                     ("from datetime import datetime, timezone\n", "from datetime import datetime\n"),
                     ('            write(os.path.join("history", "solio-%s.json" % stamp), new)  # kept for backtesting\n', ""),
                     ('        stamp = (new["generated"] or "").replace(":", "").replace("-", "")[:13]\n        if stamp:\n', "")])
    wr("scripts/refresh.py", ref)
    wr(".github/workflows/refresh.yml", rd(".github/workflows/refresh.yml").replace("17 */4", "27 */4"))
    for f in ("solio.json", "fpl.json"):
        wr("live/" + f, rd("live/" + f))
    man = json.loads(rd("manifest.webmanifest"))
    man.update(name="WhatsApp Stinks Squads", short_name="Squads")
    wr("manifest.webmanifest", json.dumps(man, indent=2) + "\n")
    wr(".gitignore", "__pycache__/\n")
    wr("README.md", "# WhatsApp Stinks Squads\n\nEvery squad's best XI for the coming gameweek, for our SuperCoach EPL Draft league.\n\nSquads update weekly. Club odds and injury news refresh every 4 hours by GitHub Action.\n\nData: SuperCoach, Solio Analytics, FPL. Projections: [FPL Cat model](https://fplcat.com).\n")
    print("built", out, len(teams), "squads, through GW%d" % sc["statsThrough"])


if __name__ == "__main__":
    main()
