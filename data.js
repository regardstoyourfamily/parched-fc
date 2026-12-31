// Parched FC — weekly data. Only this file changes each gameweek.
// Sources: SuperCoach (squad, positions, free agency, averages), Solio (club GW odds and tags),
// FPL feed (kick-off times, injury news, set-piece orders, season xG/xA).
window.PFC_DATA = {
  gw: 19,
  roundLabel: 'New Year round',
  updated: { solio: '31 Dec 11:27am', fpl: '31 Dec 12:18pm' },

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
    ARS: { cs: 53, gf: 2.76, ga: 0.64, ko: '2027-01-02T15:00:00Z', fix: 'v IPS' },
    AVL: { cs: 20, gf: 1.42, ga: 1.62, ko: '2027-01-02T17:30:00Z', fix: '@ BOU' },
    BHA: { cs: 28, gf: 1.96, ga: 1.28, ko: '2027-01-02T12:30:00Z', fix: 'v MUN' },
    BOU: { cs: 24, gf: 1.62, ga: 1.42, ko: '2027-01-02T17:30:00Z', fix: 'v AVL' },
    BRE: { cs: 34, gf: 2.06, ga: 1.09, ko: '2027-01-02T15:00:00Z', fix: 'v CRY' },
    CHE: { cs: 30, gf: 1.95, ga: 1.22, ko: '2027-01-03T14:00:00Z', fix: 'v NEW' },
    COV: { cs: 6, gf: 0.89, ga: 2.80, ko: '2027-01-02T15:00:00Z', fix: '@ LIV' },
    CRY: { cs: 13, gf: 1.09, ga: 2.06, ko: '2027-01-02T15:00:00Z', fix: '@ BRE' },
    EVE: { cs: 21, gf: 0.90, ga: 1.56, ko: '2027-01-01T20:00:00Z', fix: '@ LEE' },
    FUL: { cs: 21, gf: 0.95, ga: 1.56, ko: '2027-01-02T15:00:00Z', fix: '@ NFO' },
    HUL: { cs: 24, gf: 0.92, ga: 1.42, ko: '2027-01-02T15:00:00Z', fix: '@ SUN' },
    IPS: { cs: 6, gf: 0.64, ga: 2.76, ko: '2027-01-02T15:00:00Z', fix: '@ ARS' },
    LEE: { cs: 41, gf: 1.56, ga: 0.90, ko: '2027-01-01T20:00:00Z', fix: 'v EVE' },
    LIV: { cs: 41, gf: 2.80, ga: 0.89, ko: '2027-01-02T15:00:00Z', fix: 'v COV' },
    MCI: { cs: 32, gf: 2.00, ga: 1.13, ko: '2027-01-03T16:30:00Z', fix: 'v TOT' },
    MUN: { cs: 14, gf: 1.28, ga: 1.96, ko: '2027-01-02T12:30:00Z', fix: '@ BHA' },
    NEW: { cs: 14, gf: 1.22, ga: 1.95, ko: '2027-01-03T14:00:00Z', fix: '@ CHE' },
    NFO: { cs: 39, gf: 1.56, ga: 0.95, ko: '2027-01-02T15:00:00Z', fix: 'v FUL' },
    SUN: { cs: 40, gf: 1.42, ga: 0.92, ko: '2027-01-02T15:00:00Z', fix: 'v HUL' },
    TOT: { cs: 14, gf: 1.13, ga: 2.00, ko: '2027-01-03T16:30:00Z', fix: '@ MCI' }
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
  // Optional fields: xi (11 names), closeCall, scores (our points by player id during a live round).
  notes: null
};
