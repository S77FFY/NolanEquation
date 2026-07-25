# -*- coding: utf-8 -*-
"""NOLANVERSE dataset v2.0.0 — films, repertory cast, bridge & connector actors."""

# ---------------------------------------------------------------- FILMS
# col = fractional column index on the horizontal time axis
# band: 'spine' (Nolan), 'a' / 'b' (crossover rows), 'hub' (Avengers)
FILMS = [
    # ---- Nolan spine
    dict(id="memento",     title="MEMENTO",                    year="2000", col=0,  band="spine", emblem="polaroid",  dir="Nolan"),
    dict(id="insomnia",    title="INSOMNIA",                   year="2002", col=1,  band="spine", emblem="sun",       dir="Nolan"),
    dict(id="begins",      title="BATMAN BEGINS",              year="2005", col=2,  band="spine", emblem="wing",      dir="Nolan"),
    dict(id="prestige",    title="THE PRESTIGE",               year="2006", col=3,  band="spine", emblem="coil",      dir="Nolan"),
    dict(id="darkknight",  title="THE DARK KNIGHT",            year="2008", col=4,  band="spine", emblem="wing",      dir="Nolan"),
    dict(id="inception",   title="INCEPTION",                  year="2010", col=5,  band="spine", emblem="top",       dir="Nolan"),
    dict(id="rises",       title="THE DARK KNIGHT RISES",      year="2012", col=6,  band="spine", emblem="wing",      dir="Nolan"),
    dict(id="interstellar",title="INTERSTELLAR",               year="2014", col=7,  band="spine", emblem="wormhole",  dir="Nolan"),
    dict(id="dunkirk",     title="DUNKIRK",                    year="2017", col=8,  band="spine", emblem="mole",      dir="Nolan"),
    dict(id="tenet",       title="TENET",                      year="2020", col=9,  band="spine", emblem="turnstile", dir="Nolan"),
    dict(id="oppenheimer", title="OPPENHEIMER",                year="2023", col=10, band="spine", emblem="atom",      dir="Nolan"),
    dict(id="odyssey",     title="THE ODYSSEY",                year="2026", col=11, band="spine", emblem="prow",      dir="Nolan"),
    # ---- Crossovers, row A
    dict(id="lesmis",   title="LES MIS\u00c9RABLES",  year="2012",      col=6.05, band="a", emblem="barricade", dir="Hooper"),
    dict(id="martian",  title="THE MARTIAN",         year="2015",      col=7.55, band="a", emblem="mars",      dir="Scott"),
    dict(id="spiderman",title="SPIDER-MAN",          year="2017\u201321", col=9.0, band="a", emblem="web",     dir="Watts"),
    dict(id="batman22", title="THE BATMAN",          year="2022",      col=10.45, band="a", emblem="wing",     dir="Reeves"),
    # ---- Crossovers, row B
    dict(id="poi",      title="PERSON OF INTEREST",  year="2011\u201316", col=5.25, band="b", emblem="eye",    dir="J. Nolan"),
    dict(id="peaky",    title="PEAKY BLINDERS",      year="2013\u201322", col=6.9,  band="b", emblem="cap",    dir="Knight"),
    dict(id="westworld",title="WESTWORLD",           year="2016\u201322", col=8.35, band="b", emblem="host",   dir="J. Nolan"),
    dict(id="dune",     title="DUNE I \u0026 II",    year="2021\u201324", col=9.75, band="b", emblem="dune",   dir="Villeneuve"),
    dict(id="fallout",  title="FALLOUT",             year="2024",      col=11.0,  band="b", emblem="vault",    dir="J. Nolan"),
]

# ---------------------------------------------------------------- MARVEL MOONS
# Small nodes placed at their own release dates rather than lumped into one entity.
MOONS = [
    ("ironman",       "IRON MAN",           2008, [("rdj", "Tony Stark")]),
    ("thor",          "THOR",               2011, [("hopkins", "Odin"), ("skarsgard", "Erik Selvig")]),
    ("avengers1",     "THE AVENGERS",       2012, [("johansson", "Black Widow"), ("rdj", "Tony Stark"),
                                                   ("skarsgard", "Erik Selvig")]),
    ("wintersoldier", "THE WINTER SOLDIER", 2014, [("sstan", "Bucky Barnes")]),
    ("gotg",          "GUARDIANS VOL. 1",   2014, [("bautista", "Drax")]),
    ("ultron",        "AGE OF ULTRON",      2015, [("ataylorj", "Quicksilver")]),
    ("antman",        "ANT-MAN",            2015, [("dastmal", "Kurt"), ("pena", "Luis")]),
    ("drstrange",     "DOCTOR STRANGE",     2016, [("cumber", "Dr Strange"), ("ejiofor", "Mordo")]),
    ("ragnarok",      "THOR: RAGNAROK",     2017, [("damon", "Actor Loki"), ("tessa", "Valkyrie"),
                                                   ("hopkins", "Odin")]),
    ("gotg2",         "GUARDIANS VOL. 2",   2017, [("debicki", "Ayesha"), ("bautista", "Drax")]),
    ("punisher",      "THE PUNISHER",       2017, [("bernthal", "Frank Castle")]),
    ("blackpanther",  "BLACK PANTHER",      2018, [("nyongo", "Nakia"), ("serkis", "Ulysses Klaue")]),
    ("infinitywar",   "INFINITY WAR",       2018, [("brolin", "Thanos"), ("holland", "Spider-Man"),
                                                   ("cumber", "Dr Strange")]),
    ("endgame",       "ENDGAME",            2019, [("johansson", "Black Widow")]),
    ("blackwidow",    "BLACK WIDOW",        2021, [("pugh", "Yelena Belova")]),
    ("moonknight",    "MOON KNIGHT",        2022, [("isaac", "Marc Spector")]),
    ("loveandthunder","LOVE AND THUNDER",   2022, [("bale", "Gorr"), ("crowe", "Zeus")]),
]

YEAR_COL = {2000: 0, 2002: 1, 2005: 2, 2006: 3, 2008: 4, 2010: 5,
            2012: 6, 2014: 7, 2017: 8, 2020: 9, 2023: 10, 2026: 11}


def col_for_year(y):
    ys = sorted(YEAR_COL)
    if y <= ys[0]:
        return YEAR_COL[ys[0]]
    if y >= ys[-1]:
        return YEAR_COL[ys[-1]]
    for a, b in zip(ys, ys[1:]):
        if a <= y <= b:
            return YEAR_COL[a] + (y - a) / (b - a) * (YEAR_COL[b] - YEAR_COL[a])


for _mid, _mt, _my, _mc in MOONS:
    FILMS.append(dict(id=_mid, title=_mt, year=str(_my), col=col_for_year(_my),
                      band="moon", emblem="shard", dir="Marvel"))

CHARACTER = {(a, m): ch for m, _t, _y, cast in MOONS for a, ch in cast}

FILM_IDS = {f["id"] for f in FILMS}

# ---------------------------------------------------------------- ACTORS
# tier: 'rep'  = 2+ Nolan films (rings + thick streams)
#       'bridge'    = 1 Nolan film, carries a thread out to a crossover
#       'connector' = no Nolan film, links two crossover entities
A = lambda id, name, tier, colour, films, note="": dict(
    id=id, name=name, tier=tier, colour=colour, films=films, note=note)

ACTORS = [
    # ---------- THE REPERTORY (2+ Nolan films) — ordered by count
    A("caine",     "Michael Caine",       "rep", "#F5A623",
      ["begins","prestige","darkknight","inception","rises","interstellar","dunkirk","tenet"],
      "Eight Nolan films \u2014 the constant"),
    A("murphy",    "Cillian Murphy",      "rep", "#3DDC84",
      ["begins","darkknight","inception","rises","dunkirk","oppenheimer","peaky"],
      "Scarecrow \u2192 Shelby \u2192 Oppenheimer"),
    A("bale",      "Christian Bale",      "rep", "#E8503A",
      ["begins","prestige","darkknight","rises","loveandthunder"],
      "Gorr in Thor: Love and Thunder"),
    A("oldman",    "Gary Oldman",         "rep", "#3E9BE9",
      ["begins","darkknight","rises","oppenheimer"],
      "Gordon \u2192 Truman"),
    A("freeman",   "Morgan Freeman",      "rep", "#A970E8",
      ["begins","darkknight","rises"]),
    A("hardy",     "Tom Hardy",           "rep", "#F2D024",
      ["inception","rises","dunkirk","peaky"],
      "Reunites with Murphy in Peaky Blinders"),
    A("hathaway",  "Anne Hathaway",       "rep", "#FF62B0",
      ["lesmis","rises","interstellar","odyssey"],
      "Fantine \u2192 Selina \u2192 Brand \u2192 Penelope"),
    A("neeson",    "Liam Neeson",         "rep", "#9AA6AD",
      ["begins","rises"]),
    A("watanabe",  "Ken Watanabe",        "rep", "#FF8A5B",
      ["begins","inception"]),
    A("jgl",       "Joseph Gordon-Levitt","rep", "#5BE3A6",
      ["inception","rises"]),
    A("cotillard", "Marion Cotillard",    "rep", "#C2A3FF",
      ["inception","rises"]),
    A("page",      "Elliot Page",         "rep", "#22D3EE",
      ["inception","odyssey"],
      "Ariadne \u2192 The Odyssey"),
    A("damon",     "Matt Damon",          "rep", "#12C2B0",
      ["interstellar","martian","ragnarok","odyssey"],
      "Mann \u2192 Watney \u2192 Odysseus"),
    A("branagh",   "Kenneth Branagh",     "rep", "#EF7A22",
      ["dunkirk","tenet"],
      "Directed Thor in 2011"),
    A("pattinson", "Robert Pattinson",    "rep", "#8C93FF",
      ["tenet","batman22","odyssey"],
      "Neil \u2192 Batman \u2192 The Odyssey"),
    A("himesh",    "Himesh Patel",        "rep", "#4FD3E0",
      ["tenet","odyssey"]),
    A("carbonell", "Nestor Carbonell",    "rep", "#D98A80",
      ["darkknight","rises"]),
    A("dastmal",   "David Dastmalchian",  "rep", "#FFD166",
      ["darkknight","antman","dune","oppenheimer"],
      "Schiff \u2192 Kurt \u2192 Piter \u2192 Borden"),
    A("affleck",   "Casey Affleck",       "rep", "#9BE35B",
      ["interstellar","oppenheimer"]),
    A("modine",    "Matthew Modine",      "rep", "#F58CB0",
      ["rises","oppenheimer"]),
    A("safdie",    "Benny Safdie",        "rep", "#C7BE58",
      ["oppenheimer","odyssey"]),
    A("jstewart",  "Josh Stewart",        "rep", "#7E92FF",
      ["rises","odyssey"]),
    A("holden",    "Larry Holden",        "rep", "#79B4DE",
      ["memento","begins"],
      "Jimmy Grantz \u2192 Carl Finch"),

    # ---------- BRIDGES (one Nolan film, one thread out)
    A("jackman",   "Hugh Jackman",        "bridge", "#E0A45C", ["prestige","lesmis"]),
    A("johansson", "Scarlett Johansson",  "bridge", "#E05C7A", ["prestige","avengers1","endgame"]),
    A("chastain",  "Jessica Chastain",    "bridge", "#6FD3C2", ["interstellar","martian"]),
    A("pugh",      "Florence Pugh",       "bridge", "#F0A6D2", ["blackwidow","oppenheimer","dune"]),
    A("rdj",       "Robert Downey Jr.",   "bridge", "#D4574E", ["ironman","avengers1","oppenheimer"]),
    A("ataylorj",  "Aaron Taylor-Johnson","bridge", "#7FB069", ["ultron","tenet"]),
    A("debicki",   "Elizabeth Debicki",   "bridge", "#B0C4DE", ["gotg2","tenet"]),
    A("jdw",       "John David Washington","bridge","#C9A227", ["tenet"]),
    A("zendaya",   "Zendaya",             "bridge", "#FF7A45", ["odyssey","dune","spiderman"]),
    A("holland",   "Tom Holland",         "bridge", "#5AA9E6", ["infinitywar","spiderman","odyssey"]),
    A("nyongo",    "Lupita Nyong\u2019o", "bridge", "#C77DFF", ["blackpanther","odyssey"]),
    A("bernthal",  "Jon Bernthal",        "bridge", "#8D8D8D", ["punisher","odyssey"]),
    A("adepo",     "Jovan Adepo",         "bridge", "#4EA8A0", ["odyssey","westworld"]),
    A("theron",    "Charlize Theron",     "bridge", "#DCC7A0", ["odyssey"]),

    # ---------- CONNECTORS (no Nolan film — they stitch the outer world together)
    A("jwright",   "Jeffrey Wright",      "connector", "#7DD3FC", ["westworld","batman22"]),
    A("edharris",  "Ed Harris",           "connector", "#A3B18A", ["westworld","martian"]),
    A("tessa",     "Tessa Thompson",      "connector", "#F4A261", ["ragnarok","westworld"]),
    A("hopkins",   "Anthony Hopkins",     "connector", "#BFA2DB", ["thor","ragnarok","westworld"]),
    A("serkis",    "Andy Serkis",         "connector", "#94A3B8", ["blackpanther","batman22"]),
    A("brolin",    "Josh Brolin",         "connector", "#8B5E3C", ["infinitywar","dune"]),
    A("bautista",  "Dave Bautista",       "connector", "#6B8E23", ["gotg","gotg2","dune"]),
    A("skarsgard", "Stellan Skarsg\u00e5rd","connector","#9FB8C8", ["thor","avengers1","dune"]),
    A("isaac",     "Oscar Isaac",         "connector", "#D9A05B", ["dune","moonknight"]),
    A("sstan",     "Sebastian Stan",      "connector", "#7C9EB2", ["wintersoldier","martian"]),
    A("pena",      "Michael Pe\u00f1a",   "connector", "#C98B6B", ["antman","martian"]),
    A("ejiofor",   "Chiwetel Ejiofor",    "connector", "#8FBF9F", ["martian","drstrange"]),
    A("glover",    "Donald Glover",       "connector", "#C4A484", ["martian","spiderman"]),
    A("crowe",     "Russell Crowe",       "connector", "#B08968", ["lesmis","loveandthunder"]),
    A("cumber",    "Benedict Cumberbatch","connector", "#9DB4C0", ["drstrange","infinitywar","spiderman"]),
    A("chalamet",  "Timoth\u00e9e Chalamet","connector","#D8C3A5", ["dune"]),
    A("farrell",   "Colin Farrell",       "connector", "#A0A0B0", ["batman22"]),
    A("kravitz",   "Zo\u00eb Kravitz",    "connector", "#B7AFA3", ["batman22"]),
    A("keaton",    "Michael Keaton",      "connector", "#9C9C9C", ["spiderman"]),
    A("erwood",    "Evan Rachel Wood",    "connector", "#B9C6AE", ["westworld"]),
    A("newton",    "Thandiwe Newton",     "connector", "#C7A9A0", ["westworld"]),
]

ACTOR_BY_ID = {a["id"]: a for a in ACTORS}

# ---------------------------------------------------------------- WRITER STREAM
JONATHAN = dict(
    name="JONATHAN NOLAN",
    role="story \u0026 screenplay",
    colour="#EDEDED",
    films=["memento","prestige","darkknight","rises","interstellar","poi","westworld","fallout"],
    notes={
        "memento":     "Short story \u2018Memento Mori\u2019",
        "prestige":    "Co-writer",
        "darkknight":  "Story \u0026 screenplay",
        "rises":       "Story \u0026 screenplay",
        "interstellar":"Co-writer \u2014 original draft was his",
        "poi":         "Creator",
        "westworld":   "Co-creator, wrote \u0026 directed the pilot",
        "fallout":     "Co-creator \u0026 director",
    },
)

# ---------------------------------------------------------------- ANNOTATIONS
# Empire-style marginal notes: (film_id, text, dx, dy)
NOTES = [
    ("memento",     "Jonathan Nolan\u2019s short story\nbecomes the first thread", -10, 190),
    ("begins",      "Larry Holden carries over\nfrom Memento", 0, 170),
    ("prestige",    "Bale and Caine\nreunite one year\nbefore The Dark Knight", 0, -165),
    ("inception",   "Caine, Murphy, Hardy,\nCotillard and Gordon-Levitt\nall recur in Rises", 0, -206),
    ("interstellar","Damon\u2019s ice planet leads\nstraight to Mars", 10, 165),
    ("dunkirk",     "Branagh joins here \u2014 but he\nhad already directed Thor", 0, -170),
    ("tenet",       "Pattinson goes from\nNeil to the cowl", 0, 165),
    ("oppenheimer", "Murphy\u2019s sixth Nolan film;\nOldman\u2019s fourth", 0, -170),
    ("odyssey",     "Every outer thread\nreturns here", -20, 175),
    ("westworld",   "Jonathan Nolan\u2019s\nsecond universe", 0, -150),
    ("peaky",       "Murphy and Hardy,\noff the Nolan payroll", 0, 200),
]

# Speculative / thematic dotted links (not cast connections)
THEMATIC = [
    ("begins", "batman22", "The cowl passes:\nBale \u2192 Pattinson"),
    ("interstellar", "martian", "Damon and Chastain,\nstranded twice", -34, 290),
    ("dunkirk", "thor", "Branagh directed Thor", 120),
]
