// Parched FC — weekly data. Only this file changes each gameweek.
// Sources: SuperCoach (squad, positions, free agency, averages), Solio (club GW odds and tags),
// FPL feed (kick-off times, injury news, set-piece orders, season xG/xA).
window.PFC_DATA = {
  gw: 17,
  statsThrough: 15, // last SuperCoach round included in the season numbers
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
  // plus Melbourne kick-off time from the FPL feed.
  clubs: {
    ARS: { cs: 39, gf: 2.16, ga: 0.94, ko: 'Mon 6:00am', fix: '@ CRY' }, CRY: { cs: 12, gf: 0.94, ga: 2.16, ko: 'Mon 6:00am', fix: 'v ARS' },
    LIV: { cs: 37, gf: 2.07, ga: 1.00, ko: 'Sun 4:30am', fix: '@ HUL' }, HUL: { cs: 13, gf: 1.00, ga: 2.07, ko: 'Sun 4:30am', fix: 'v LIV' },
    BHA: { cs: 33, gf: 1.75, ga: 1.11, ko: 'Sun 2:00am', fix: '@ FUL' }, FUL: { cs: 17, gf: 1.11, ga: 1.75, ko: 'Sun 2:00am', fix: 'v BHA' },
    BRE: { cs: 33, gf: 1.94, ga: 1.12, ko: 'Sun 2:00am', fix: '@ IPS' }, IPS: { cs: 14, gf: 1.12, ga: 1.94, ko: 'Sun 2:00am', fix: 'v BRE' },
    CHE: { cs: 30, gf: 1.99, ga: 1.20, ko: 'Mon 1:00am', fix: '@ COV' }, COV: { cs: 14, gf: 1.20, ga: 1.99, ko: 'Mon 1:00am', fix: 'v CHE' },
    AVL: { cs: 29, gf: 1.46, ga: 1.24, ko: 'Sat 11:30pm', fix: 'v LEE' }, LEE: { cs: 23, gf: 1.24, ga: 1.46, ko: 'Sat 11:30pm', fix: '@ AVL' },
    MUN: { cs: 28, gf: 1.58, ga: 1.27, ko: 'Mon 3:30am', fix: 'v NFO' }, NFO: { cs: 21, gf: 1.27, ga: 1.58, ko: 'Mon 3:30am', fix: '@ MUN' },
    MCI: { cs: 28, gf: 1.94, ga: 1.28, ko: 'Sun 7:00am', fix: '@ NEW' }, NEW: { cs: 14, gf: 1.28, ga: 1.94, ko: 'Sun 7:00am', fix: 'v MCI' },
    TOT: { cs: 28, gf: 1.56, ga: 1.28, ko: 'Sun 2:00am', fix: 'v BOU' }, BOU: { cs: 21, gf: 1.28, ga: 1.56, ko: 'Sun 2:00am', fix: '@ TOT' },
    EVE: { cs: 40, gf: 1.54, ga: 0.91, ko: 'Sun 2:00am', fix: 'v SUN' }, SUN: { cs: 21, gf: 0.91, ga: 1.54, ko: 'Sun 2:00am', fix: '@ EVE' }
  },

  // The previous Solio update's club numbers. The app compares against these to show ▲▼.
  // Empty until the next refresh.
  prevClubs: {},

  // Squad (SuperCoach): position, club, season total, base average (points minus goals, assists and clean sheets, per game),
  // season average, last-3 average and minutes per game.
  // sp = set-piece orders and inj = injury note are fallbacks; the live FPL file overrides them when present.
  squad: [
    { name: 'Verbruggen', club: 'BHA', pos: 'GK', total: 131, base: 3.9, avg: 8.73, avg3: 10.0, mpg: 90 },
    { name: 'Kerkez', club: 'LIV', pos: 'DEF', total: 95, base: 4.3, avg: 6.33, avg3: 6.33, mpg: 81 },
    { name: 'Vuskovic', club: 'BHA', pos: 'DEF', total: 152, base: 5.7, avg: 10.13, avg3: 13.0, mpg: 86 },
    { name: 'Van Hecke', club: 'TOT', pos: 'DEF', total: 146, base: 6.1, avg: 10.43, avg3: 7.0, mpg: 87 },
    { name: 'Gudmundsson', club: 'LEE', pos: 'DEF', total: 104, base: 4.8, avg: 8.67, avg3: 12.67, mpg: 82 },
    { name: 'Truffert', club: 'BOU', pos: 'DEF', total: 111, base: 4.9, avg: 7.4, avg3: 6.33, mpg: 90 },
    { name: 'Palmer', club: 'CHE', pos: 'MID', total: 141, base: 5.1, avg: 9.4, avg3: 11.0, mpg: 88, solio: ['Goals #8', 'Assists #10'], sp: ['Pens'] },
    { name: 'Caicedo', club: 'CHE', pos: 'MID', total: 75, base: 4.8, avg: 6.82, avg3: 12.33, mpg: 74 },
    { name: 'Anderson', club: 'MCI', pos: 'MID', total: 113, base: 5.5, avg: 7.53, avg3: 7.0, mpg: 82 },
    { name: 'Stach', club: 'LEE', pos: 'MID', total: 89, base: 5.6, avg: 6.85, avg3: 4.0, mpg: 59, sp: ['FKs', 'Corners 2nd'] },
    { name: 'Ahoka', club: 'SUN', pos: 'MID', total: 54, base: 6.9, avg: 7.71, avg3: 9.33, mpg: 80 },
    { name: 'Anthony', club: 'BRE', pos: 'FWD', total: 102, base: 4.4, avg: 7.29, avg3: 8.0, mpg: 63 },
    { name: 'Mbeumo', club: 'MUN', pos: 'FWD', total: 115, base: 4.6, avg: 7.67, avg3: 7.67, mpg: 78, sp: ['Pens 2nd', 'Corners 2nd', 'FKs 2nd'] },
    { name: 'Kroupi', club: 'BOU', pos: 'FWD', total: 23, base: 2.1, avg: 2.88, avg3: 1.67, mpg: 30, sp: ['Pens'] }
  ],

  // Legal formations (DEF-MID-FWD). Edit if the league's list differs.
  formations: ['2-5-3', '3-4-3', '3-5-2', '4-3-3', '4-4-2', '4-5-1', '5-2-3', '5-3-2', '5-4-1'],

  // Claude's notes from the weekly update. Shown only while the live data is for this gameweek.
  notes: {
    gw: 17,
    xi: ['Verbruggen', 'Van Hecke', 'Vuskovic', 'Gudmundsson', 'Kerkez', 'Palmer', 'Caicedo', 'Anderson', 'Ahoka', 'Anthony', 'Mbeumo'],
    closeCall: 'Kerkez over Truffert. Kerkez\u2019s fixture is worth about 1.8 points more: roughly 0.96 from the higher clean-sheet chance and 0.8 from fewer goals conceded. That outweighs Truffert\u2019s 0.6 higher base average and his extra 9 minutes a game.'
  },

  // Free agents: top 6 per outfield position by form (season and last-3 average), min 45 mins a game. base = (total - goal, assist and clean-sheet points) / appearances, same as the squad.
  // d17 from Solio club odds, d18 from SuperCoach opponent ranking for the position. xg/xa from FPL where pulled.
  watch: [
    {"name": "Acheampong", "club": "CHE", "full": "10/13", "base": "4.2", "pos": "DEF", "avg": "6.2 · 10.3", "mpg": "73", "gw17": "@ COV", "d17": "Medium", "gw18": "IPS", "d18": "Medium", "swap": "Kerkez"},
    {"name": "Struijk", "club": "BHA", "full": "4/8", "base": "3.0", "pos": "DEF", "avg": "5.2 · 10.7", "mpg": "59", "gw17": "@ FUL", "d17": "Easy", "gw18": "TOT", "d18": "Easy", "swap": "Kerkez"},
    {"name": "Tete", "club": "FUL", "full": "5/10", "base": "4.5", "pos": "DEF", "avg": "5.7 · 10.0", "mpg": "51", "gw17": "v BHA", "d17": "Hard", "gw18": "ARS", "d18": "Hard", "swap": "Kerkez"},
    {"name": "Robertson", "club": "TOT", "full": "11/14", "base": "4.4", "pos": "DEF", "avg": "8.4 · 7.3", "mpg": "68", "gw17": "v BOU", "d17": "Medium", "gw18": "BHA", "d18": "Hard", "swap": "Kerkez", "xg": "0.27", "xa": "2.46"},
    {"name": "Egan", "club": "HUL", "full": "12/13", "base": "5.0", "pos": "DEF", "avg": "7.3 · 8.3", "mpg": "86", "gw17": "v LIV", "d17": "Hard", "gw18": "LEE", "d18": "Medium", "swap": "Kerkez"},
    {"name": "Mings", "club": "AVL", "full": "6/7", "base": "4.1", "pos": "DEF", "avg": "6.7 · 8.7", "mpg": "74", "gw17": "v LEE", "d17": "Medium", "gw18": "LIV", "d18": "Medium", "swap": "Kerkez"},
    {"name": "O'Nien", "club": "SUN", "full": "9/10", "base": "5.4", "pos": "MID", "avg": "7.2 · 9.7", "mpg": "82", "gw17": "@ EVE", "d17": "Hard", "gw18": "MUN", "d18": "Easy", "swap": "Stach", "tag": "Def. activity #13", "xg": "1.33", "xa": "0.31"},
    {"name": "Charles", "club": "FUL", "full": "13/15", "base": "5.6", "pos": "MID", "avg": "6.5 · 9.0", "mpg": "77", "gw17": "v BHA", "d17": "Hard", "gw18": "ARS", "d18": "Hard", "swap": "Stach"},
    {"name": "Gourna-Douath", "club": "HUL", "full": "5/9", "base": "3.2", "pos": "MID", "avg": "5.9 · 8.7", "mpg": "58", "gw17": "v LIV", "d17": "Hard", "gw18": "LEE", "d18": "Hard", "swap": "Stach"},
    {"name": "Sangaré", "club": "BRE", "full": "9/15", "base": "5.0", "pos": "MID", "avg": "5.9 · 7.3", "mpg": "62", "gw17": "@ IPS", "d17": "Easy", "gw18": "COV", "d18": "Easy", "swap": "Stach"},
    {"name": "Torp", "club": "COV", "full": "6/11", "base": "4.2", "pos": "MID", "avg": "4.9 · 8.3", "mpg": "50", "gw17": "v CHE", "d17": "Hard", "gw18": "BRE", "d18": "Hard", "swap": "Stach"},
    {"name": "Buendía", "club": "AVL", "full": "9/13", "base": "4.1", "pos": "MID", "avg": "6.2 · 7.0", "mpg": "63", "gw17": "v LEE", "d17": "Medium", "gw18": "LIV", "d18": "Hard", "swap": "Stach"},
    {"name": "Thomas-Asante", "club": "COV", "full": "8/15", "base": "3.7", "pos": "FWD", "avg": "5.6 · 9.3", "mpg": "52", "gw17": "v CHE", "d17": "Hard", "gw18": "BRE", "d18": "Medium", "swap": "Kroupi", "tag": "Goals #15", "xg": "3.98", "xa": "0.13"},
    {"name": "Fernandez-Pardo", "club": "NEW", "full": "3/8", "base": "2.9", "pos": "FWD", "avg": "4.9 · 8.7", "mpg": "51", "gw17": "v MCI", "d17": "Hard", "gw18": "NFO", "d18": "Medium", "swap": "Kroupi", "tag": "Goals #14"},
    {"name": "Ndoye", "club": "NFO", "full": "8/14", "base": "2.6", "pos": "FWD", "avg": "4.8 · 8.3", "mpg": "58", "gw17": "@ MUN", "d17": "Hard", "gw18": "NEW", "d18": "Medium", "swap": "Kroupi"},
    {"name": "Elanga", "club": "NEW", "full": "7/10", "base": "3.7", "pos": "FWD", "avg": "5.9 · 7.0", "mpg": "63", "gw17": "v MCI", "d17": "Hard", "gw18": "NFO", "d18": "Medium", "swap": "Kroupi"},
    {"name": "Rashford", "club": "MUN", "full": "4/7", "base": "5.4", "pos": "FWD", "avg": "6.3 · 6.3", "mpg": "57", "gw17": "v NFO", "d17": "Medium", "gw18": "SUN", "d18": "Medium", "swap": "Kroupi"},
    {"name": "Isidor", "club": "SUN", "full": "5/13", "base": "2.3", "pos": "FWD", "avg": "4.2 · 8.0", "mpg": "49", "gw17": "@ EVE", "d17": "Hard", "gw18": "MUN", "d18": "Easy", "swap": "Kroupi"}
  ]
};
