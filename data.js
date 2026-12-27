// Parched FC — weekly data. Only this file changes each gameweek.
// Sources: SuperCoach (squad, positions, free agency, averages), Solio (club GW odds and tags),
// FPL feed (kick-off times, injury news, set-piece orders, season xG/xA).
window.PFC_DATA = {
  gw: 17,
  roundLabel: 'Boxing Day round',
  updated: { solio: '21 Dec 5:29pm', fpl: '21 Dec 6:25pm' },

  // Club colours for the row edge.
  colors: {
    ARS: '#EF0107', AVL: '#95BFE5', BHA: '#0057B8', BOU: '#B50E12', BRE: '#E30613', CHE: '#034694',
    COV: '#7FB2E5', CRY: '#1B458F', EVE: '#274488', FUL: '#F2F2F7', HUL: '#F5A12D', IPS: '#3A64A3',
    LEE: '#FFCD00', LIV: '#C8102E', MCI: '#6CABDD', MUN: '#DA291C', NEW: '#E5E5EA', NFO: '#DD0000',
    SUN: '#EB172B', TOT: '#E5E5EA'
  },

  // Fallback club numbers (Solio) used until the live file loads. The live file replaces these every 4 hours.
  // This gameweek's club numbers from Solio (CS = clean sheet chance %, GF/GA = projected goals),
  // plus kick-off time in UTC from the FPL feed (the app shows device time).
  clubs: {
    ARS: { cs: 39, gf: 2.16, ga: 0.94, ko: '2026-12-27T19:00:00Z', fix: '@ CRY' }, CRY: { cs: 12, gf: 0.94, ga: 2.16, ko: '2026-12-27T19:00:00Z', fix: 'v ARS' },
    LIV: { cs: 37, gf: 2.07, ga: 1.00, ko: '2026-12-26T17:30:00Z', fix: '@ HUL' }, HUL: { cs: 13, gf: 1.00, ga: 2.07, ko: '2026-12-26T17:30:00Z', fix: 'v LIV' },
    BHA: { cs: 33, gf: 1.75, ga: 1.11, ko: '2026-12-26T15:00:00Z', fix: '@ FUL' }, FUL: { cs: 17, gf: 1.11, ga: 1.75, ko: '2026-12-26T15:00:00Z', fix: 'v BHA' },
    BRE: { cs: 33, gf: 1.94, ga: 1.12, ko: '2026-12-26T15:00:00Z', fix: '@ IPS' }, IPS: { cs: 14, gf: 1.12, ga: 1.94, ko: '2026-12-26T15:00:00Z', fix: 'v BRE' },
    CHE: { cs: 30, gf: 1.99, ga: 1.20, ko: '2026-12-27T14:00:00Z', fix: '@ COV' }, COV: { cs: 14, gf: 1.20, ga: 1.99, ko: '2026-12-27T14:00:00Z', fix: 'v CHE' },
    AVL: { cs: 29, gf: 1.46, ga: 1.24, ko: '2026-12-26T12:30:00Z', fix: 'v LEE' }, LEE: { cs: 23, gf: 1.24, ga: 1.46, ko: '2026-12-26T12:30:00Z', fix: '@ AVL' },
    MUN: { cs: 28, gf: 1.58, ga: 1.27, ko: '2026-12-27T16:30:00Z', fix: 'v NFO' }, NFO: { cs: 21, gf: 1.27, ga: 1.58, ko: '2026-12-27T16:30:00Z', fix: '@ MUN' },
    MCI: { cs: 28, gf: 1.94, ga: 1.28, ko: '2026-12-26T20:00:00Z', fix: '@ NEW' }, NEW: { cs: 14, gf: 1.28, ga: 1.94, ko: '2026-12-26T20:00:00Z', fix: 'v MCI' },
    TOT: { cs: 28, gf: 1.56, ga: 1.28, ko: '2026-12-26T15:00:00Z', fix: 'v BOU' }, BOU: { cs: 21, gf: 1.28, ga: 1.56, ko: '2026-12-26T15:00:00Z', fix: '@ TOT' },
    EVE: { cs: 40, gf: 1.54, ga: 0.91, ko: '2026-12-26T15:00:00Z', fix: 'v SUN' }, SUN: { cs: 21, gf: 0.91, ga: 1.54, ko: '2026-12-26T15:00:00Z', fix: '@ EVE' }
  },

  // The previous Solio update's club numbers. The app compares against these to show ▲▼.
  // Empty until the next refresh.
  prevClubs: {},

  // Squad, free agents and season numbers come from sc.js (generated weekly by scripts/weekly.py).

  // Legal formations (DEF-MID-FWD). Edit if the league's list differs.
  formations: ['2-5-3', '3-4-3', '3-5-2', '4-3-3', '4-4-2', '4-5-1', '5-2-3', '5-3-2', '5-4-1'],

  // Next head-to-head opponent (SuperCoach team id) and the league's team names, set at each weekly update.
  opponent: null,
  // Parched FC's H2H order (league reference doc): GW n plays h2hCycle[(n-1) % 9]. GW37-38 repeat GW1-2.
  h2hCycle: ['5703', '6367', '6167', '5702', '5701', '6118', '6368', '5692', '5695'],
  teamNames: {},

  // Claude's notes from the weekly update. Shown only while the live data is for this gameweek.
  notes: {
    gw: 17,
    xi: ['Verbruggen', 'Van Hecke', 'Vuskovic', 'Truffert', 'Kerkez', 'Palmer', 'Caicedo', 'Anderson', 'Ahoka', 'Anthony', 'Mbeumo'],
    // Our points so far, by player id (Tom, 27 Dec). Scores saved on the device win.
    scores: { 87: 13, 618: 15, 620: 15, 123: 5, 404: 4, 424: 8, 812: 8, 127: 7, 371: 0, 384: 0, 112: 3 },
    closeCall: 'Kerkez over Truffert. Kerkez\u2019s fixture (@ HUL) is worth about 1.6 points more: roughly 0.7 from the higher clean-sheet chance (37% v 21%) and 0.9 from fewer goals conceded. That outweighs Truffert\u2019s 0.5 higher base average and his extra 9 minutes a game.'
  }
};
