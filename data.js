// Parched FC — weekly data. Only this file changes each gameweek.
// Sources: SuperCoach (squad, positions, free agency, averages), Solio (club GW odds and tags),
// FPL feed (kick-off times, injury news, set-piece orders, season xG/xA).
window.PFC_DATA = {
  gw: 18,
  roundLabel: 'Midweek round',
  updated: { solio: '28 Dec 8:46am', fpl: '28 Dec 8:46am' },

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
    ARS: { cs: 43, gf: 2.02, ga: 0.84, ko: '2026-12-30T19:30:00Z', fix: '@ FUL' },
    AVL: { cs: 17, gf: 1.70, ga: 1.77, ko: '2026-12-30T20:15:00Z', fix: 'v LIV' },
    BHA: { cs: 25, gf: 1.46, ga: 1.40, ko: '2026-12-29T19:30:00Z', fix: '@ TOT' },
    BOU: { cs: 29, gf: 1.76, ga: 1.23, ko: '2026-12-30T19:30:00Z', fix: '@ CRY' },
    BRE: { cs: 30, gf: 1.91, ga: 1.20, ko: '2026-12-30T19:30:00Z', fix: '@ COV' },
    CHE: { cs: 34, gf: 2.10, ga: 1.09, ko: '2026-12-30T20:15:00Z', fix: '@ IPS' },
    COV: { cs: 15, gf: 1.20, ga: 1.91, ko: '2026-12-30T19:30:00Z', fix: 'v BRE' },
    CRY: { cs: 17, gf: 1.23, ga: 1.76, ko: '2026-12-30T19:30:00Z', fix: 'v BOU' },
    EVE: { cs: 14, gf: 1.06, ga: 1.97, ko: '2026-12-29T20:15:00Z', fix: 'v MCI' },
    FUL: { cs: 13, gf: 0.84, ga: 2.02, ko: '2026-12-30T19:30:00Z', fix: 'v ARS' },
    HUL: { cs: 20, gf: 0.88, ga: 1.61, ko: '2026-12-29T19:30:00Z', fix: 'v LEE' },
    IPS: { cs: 12, gf: 1.09, ga: 2.10, ko: '2026-12-30T20:15:00Z', fix: 'v CHE' },
    LEE: { cs: 41, gf: 1.61, ga: 0.88, ko: '2026-12-29T19:30:00Z', fix: '@ HUL' },
    LIV: { cs: 18, gf: 1.77, ga: 1.70, ko: '2026-12-30T20:15:00Z', fix: '@ AVL' },
    MCI: { cs: 35, gf: 1.97, ga: 1.06, ko: '2026-12-29T20:15:00Z', fix: '@ EVE' },
    MUN: { cs: 37, gf: 2.06, ga: 0.98, ko: '2026-12-30T19:30:00Z', fix: 'v SUN' },
    NEW: { cs: 31, gf: 1.59, ga: 1.16, ko: '2026-12-30T19:30:00Z', fix: 'v NFO' },
    NFO: { cs: 20, gf: 1.16, ga: 1.59, ko: '2026-12-30T19:30:00Z', fix: '@ NEW' },
    SUN: { cs: 13, gf: 0.98, ga: 2.06, ko: '2026-12-30T19:30:00Z', fix: '@ MUN' },
    TOT: { cs: 23, gf: 1.40, ga: 1.46, ko: '2026-12-29T19:30:00Z', fix: 'v BHA' }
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
  // Optional fields: xi (11 names), closeCall, scores (our points by player id during a live round).
  notes: {
    gw: 18,
    xi: ['Verbruggen', 'Vuskovic', 'Van Hecke', 'Burn', 'Palmer', 'Caicedo', 'Anderson', 'Ahoka', 'Anthony', 'Mbeumo', 'Kroupi'],  // Tom's SuperCoach XI, 28 Dec 11:53am AEDT
    closeCall: 'Kroupi holds the spot until Leeds name their team. If Gudmundsson starts at Hull, play him instead of Kroupi. Kroupi doesn\u2019t kick off until the next day, so waiting costs nothing.'
  }
};
