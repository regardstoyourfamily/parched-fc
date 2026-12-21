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

  // This gameweek's club numbers from Solio (CS = clean sheet chance %, GF/GA = projected goals),
  // plus Melbourne kick-off time from the FPL feed.
  clubs: {
    ARS: { cs: 39, gf: 2.16, ga: 0.94, ko: 'Sun 6:00am' }, CRY: { cs: 12, gf: 0.94, ga: 2.16, ko: 'Sun 6:00am' },
    LIV: { cs: 37, gf: 2.07, ga: 1.00, ko: 'Sat 4:30am' }, HUL: { cs: 13, gf: 1.00, ga: 2.07, ko: 'Sat 4:30am' },
    BHA: { cs: 33, gf: 1.75, ga: 1.11, ko: 'Sat 2:00am' }, FUL: { cs: 17, gf: 1.11, ga: 1.75, ko: 'Sat 2:00am' },
    BRE: { cs: 33, gf: 1.94, ga: 1.12, ko: 'Sat 2:00am' }, IPS: { cs: 14, gf: 1.12, ga: 1.94, ko: 'Sat 2:00am' },
    CHE: { cs: 30, gf: 1.99, ga: 1.20, ko: 'Sun 1:00am' }, COV: { cs: 14, gf: 1.20, ga: 1.99, ko: 'Sun 1:00am' },
    AVL: { cs: 29, gf: 1.46, ga: 1.24, ko: 'Fri 11:30pm' }, LEE: { cs: 23, gf: 1.24, ga: 1.46, ko: 'Fri 11:30pm' },
    MUN: { cs: 28, gf: 1.58, ga: 1.27, ko: 'Sun 3:30am' }, NFO: { cs: 21, gf: 1.27, ga: 1.58, ko: 'Sun 3:30am' },
    MCI: { cs: 28, gf: 1.94, ga: 1.28, ko: 'Sat 7:00am' }, NEW: { cs: 14, gf: 1.28, ga: 1.94, ko: 'Sat 7:00am' },
    TOT: { cs: 28, gf: 1.56, ga: 1.28, ko: 'Sat 2:00am' }, BOU: { cs: 21, gf: 1.28, ga: 1.56, ko: 'Sat 2:00am' },
    EVE: { cs: 40, gf: 1.54, ga: 0.91, ko: 'Sat 2:00am' }, SUN: { cs: 21, gf: 0.91, ga: 1.54, ko: 'Sat 2:00am' }
  },

  // The previous Solio update's club numbers. The app compares against these to show ▲▼.
  // Empty until the next refresh.
  prevClubs: {},

  // Squad. solio = top-15 Solio tags, sp = set-piece orders (FPL), inj = FPL injury note (e.g. '75%').
  squad: [
    { name: 'Verbruggen', club: 'BHA', pos: 'GK', fix: '@ FUL' },
    { name: 'Kerkez', club: 'LIV', pos: 'DEF', fix: '@ HUL' },
    { name: 'Vuskovic', club: 'BHA', pos: 'DEF', fix: '@ FUL' },
    { name: 'Van Hecke', club: 'TOT', pos: 'DEF', fix: 'v BOU' },
    { name: 'Gudmundsson', club: 'LEE', pos: 'DEF', fix: '@ AVL' },
    { name: 'Truffert', club: 'BOU', pos: 'DEF', fix: '@ TOT' },
    { name: 'Palmer', club: 'CHE', pos: 'MID', fix: '@ COV', solio: ['Goals #8', 'Assists #10'], sp: ['Pens'] },
    { name: 'Caicedo', club: 'CHE', pos: 'MID', fix: '@ COV' },
    { name: 'Anderson', club: 'MCI', pos: 'MID', fix: '@ NEW' },
    { name: 'Stach', club: 'LEE', pos: 'MID', fix: '@ AVL', sp: ['FKs', 'Corners 2nd'] },
    { name: 'Ahoka', club: 'SUN', pos: 'MID', fix: '@ EVE' },
    { name: 'Anthony', club: 'BRE', pos: 'FWD', fix: '@ IPS' },
    { name: 'Mbeumo', club: 'MUN', pos: 'FWD', fix: 'v NFO', sp: ['Pens 2nd', 'Corners 2nd', 'FKs 2nd'] },
    { name: 'Kroupi', club: 'BOU', pos: 'FWD', fix: '@ TOT', sp: ['Pens'] }
  ],

  lineup: {
    formation: '4-4-2',
    closeCall: 'Truffert over Kerkez. Kerkez has the better fixture (37% clean sheet chance at Hull against 21% at Spurs), but Truffert has played every minute and his base points don\u2019t rely on clean sheets. Kerkez goes to the bench.',
    xi: [
      { label: 'GOALKEEPER', players: [['Verbruggen', 'Brighton 33% clean sheet chance']] },
      { label: 'DEFENDERS', players: [
        ['Van Hecke', 'Home to Bournemouth, CS 28%'],
        ['Vuskovic', 'CS 33% at Fulham'],
        ['Gudmundsson', 'In form, despite a CS 23% fixture'],
        ['Truffert', 'Every minute, base points floor']
      ]},
      { label: 'MIDFIELDERS', players: [
        ['Palmer', 'Top 15 for goals and assists'],
        ['Caicedo', 'Chelsea project 1.99 goals'],
        ['Anderson', 'City project 1.94 goals'],
        ['Ahoka', 'Better recent form than Stach']
      ]},
      { label: 'FORWARDS', players: [
        ['Anthony', 'Brentford project 1.94 goals'],
        ['Mbeumo', 'Home to Forest, 1.58 goals for']
      ]}
    ],
    bench: [
      ['Kerkez', 'Best fixture in the squad, CS 37%'],
      ['Stach', 'Leeds project 1.24 goals at Villa'],
      ['Kroupi', 'Bournemouth project 1.28 goals at Spurs']
    ]
  },

  // Free agents: top 6 per outfield position and 2 keepers by form (season and last-3 average), min 45 mins a game.
  // d17 from Solio club odds, d18 from SuperCoach opponent ranking for the position. xg/xa from FPL where pulled.
  watch: [
    {"name": "Acheampong", "club": "CHE", "pos": "DEF", "b90": "2.6", "avg": "6.2 · 10.3", "mpg": "73", "gw17": "@ COV", "d17": "Medium", "gw18": "IPS", "d18": "Medium", "swap": "Kerkez"},
    {"name": "Struijk", "club": "BHA", "pos": "DEF", "b90": "2.1", "avg": "5.2 · 10.7", "mpg": "59", "gw17": "@ FUL", "d17": "Easy", "gw18": "TOT", "d18": "Easy", "swap": "Kerkez"},
    {"name": "Tete", "club": "FUL", "pos": "DEF", "b90": "3.2", "avg": "5.7 · 10.0", "mpg": "51", "gw17": "v BHA", "d17": "Hard", "gw18": "ARS", "d18": "Hard", "swap": "Kerkez"},
    {"name": "Robertson", "club": "TOT", "pos": "DEF", "b90": "2.3", "avg": "8.4 · 7.3", "mpg": "68", "gw17": "v BOU", "d17": "Medium", "gw18": "BHA", "d18": "Hard", "swap": "Kerkez", "xg": "0.27", "xa": "2.46"},
    {"name": "Egan", "club": "HUL", "pos": "DEF", "b90": "2.2", "avg": "7.3 · 8.3", "mpg": "86", "gw17": "v LIV", "d17": "Hard", "gw18": "LEE", "d18": "Medium", "swap": "Kerkez"},
    {"name": "Mings", "club": "AVL", "pos": "DEF", "b90": "2.0", "avg": "6.7 · 8.7", "mpg": "74", "gw17": "v LEE", "d17": "Medium", "gw18": "LIV", "d18": "Medium", "swap": "Kerkez"},
    {"name": "O'Nien", "club": "SUN", "pos": "MID", "b90": "1.9", "avg": "7.2 · 9.7", "mpg": "82", "gw17": "@ EVE", "d17": "Hard", "gw18": "MUN", "d18": "Easy", "swap": "Stach", "tag": "Def. activity #13", "xg": "1.33", "xa": "0.31"},
    {"name": "Charles", "club": "FUL", "pos": "MID", "b90": "2.7", "avg": "6.5 · 9.0", "mpg": "77", "gw17": "v BHA", "d17": "Hard", "gw18": "ARS", "d18": "Hard", "swap": "Stach"},
    {"name": "Gourna-Douath", "club": "HUL", "pos": "MID", "b90": "2.0", "avg": "5.9 · 8.7", "mpg": "58", "gw17": "v LIV", "d17": "Hard", "gw18": "LEE", "d18": "Hard", "swap": "Stach"},
    {"name": "Sangaré", "club": "BRE", "pos": "MID", "b90": "2.8", "avg": "5.9 · 7.3", "mpg": "62", "gw17": "@ IPS", "d17": "Easy", "gw18": "COV", "d18": "Easy", "swap": "Stach"},
    {"name": "Torp", "club": "COV", "pos": "MID", "b90": "2.6", "avg": "4.9 · 8.3", "mpg": "50", "gw17": "v CHE", "d17": "Hard", "gw18": "BRE", "d18": "Hard", "swap": "Stach"},
    {"name": "Buendía", "club": "AVL", "pos": "MID", "b90": "1.8", "avg": "6.2 · 7.0", "mpg": "63", "gw17": "v LEE", "d17": "Medium", "gw18": "LIV", "d18": "Hard", "swap": "Stach"},
    {"name": "Thomas-Asante", "club": "COV", "pos": "FWD", "b90": "2.2", "avg": "5.6 · 9.3", "mpg": "52", "gw17": "v CHE", "d17": "Hard", "gw18": "BRE", "d18": "Medium", "swap": "Kroupi", "tag": "Goals #15", "xg": "3.98", "xa": "0.13"},
    {"name": "Fernandez-Pardo", "club": "NEW", "pos": "FWD", "b90": "1.2", "avg": "4.9 · 8.7", "mpg": "51", "gw17": "v MCI", "d17": "Hard", "gw18": "NFO", "d18": "Medium", "swap": "Kroupi", "tag": "Goals #14"},
    {"name": "Ndoye", "club": "NFO", "pos": "FWD", "b90": "1.0", "avg": "4.8 · 8.3", "mpg": "58", "gw17": "@ MUN", "d17": "Hard", "gw18": "NEW", "d18": "Medium", "swap": "Kroupi"},
    {"name": "Elanga", "club": "NEW", "pos": "FWD", "b90": "1.8", "avg": "5.9 · 7.0", "mpg": "63", "gw17": "v MCI", "d17": "Hard", "gw18": "NFO", "d18": "Medium", "swap": "Kroupi"},
    {"name": "Rashford", "club": "MUN", "pos": "FWD", "b90": "3.4", "avg": "6.3 · 6.3", "mpg": "57", "gw17": "v NFO", "d17": "Medium", "gw18": "SUN", "d18": "Medium", "swap": "Kroupi"},
    {"name": "Isidor", "club": "SUN", "pos": "FWD", "b90": "0.7", "avg": "4.2 · 8.0", "mpg": "49", "gw17": "@ EVE", "d17": "Hard", "gw18": "MUN", "d18": "Easy", "swap": "Kroupi"},
    {"name": "Hornícek", "club": "NEW", "pos": "GK", "b90": "0.1", "avg": "6.3 · 6.7", "mpg": "90", "gw17": "v MCI", "d17": "Hard", "gw18": "NFO", "d18": "Easy", "swap": "Verbruggen"},
    {"name": "Roefs", "club": "SUN", "pos": "GK", "b90": "0.1", "avg": "5.8 · 7.0", "mpg": "90", "gw17": "@ EVE", "d17": "Hard", "gw18": "MUN", "d18": "Easy", "swap": "Verbruggen"}
  ]
};
