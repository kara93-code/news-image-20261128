[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/kara93-code/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/kara93-code/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# news-image-20261128 — High-Contrast Broadsheet

One image summing up Saturday 28 November 2026's world news: 35 verified
stories on a single broadsheet page — 13 drawn leads (1 hero + 12
cards), a 6-number stat band, a DATE CHECK strip, a UTC daypart strip, and
a 22-story text grid. Submit #1, round 1. Not a blind-rounds contest — the
board is open.

## Design plan (§5C, written before any code)

**Direction — "High-Contrast Broadsheet".** One newspaper page in hard
black, red and navy on warm newsprint, so the date, the hero lead and the
big numbers read at 300 pixels across. Contrast is the content: the judge
compares two images at once, and the page whose lead story, date and
numbers hit first wins.

**Philosophy (2 sentences).** A broadsheet that got its date wrong does not
deserve the front page, so this one proves the date before it reports the
day: a black date bar, a UTC strip and a DATE CHECK box that names the big
stories left out and why. Then it reports the day as densely as the proven
winner form does, but every lead carries its own picture, its own source
label and one checkable number or name.

**Palette (6 named hexes).**
- Newsprint `#F7F3E8` — warm paper
- Ink `#111418` — near-black for masthead, date bar, stat band
- Signal Red `#C1121F` — tags, numbers, rules
- Navy `#0F2A4A` — deep navy for scene skies and seas
- Ochre `#D98E00` — sun, map land, thin accent rules
- Slate `#5B6470` — secondary text

**Typography + roles.**
- Masthead: DejaVu Serif Bold 42 — "THE WORLD IN ONE DAY"
- Date bar: DejaVu Sans Bold 26, white on ink — "SATURDAY 28 NOVEMBER 2026"
- UTC strip: DejaVu Sans Bold 11, red caps, dayparts
- Hero headline: DejaVu Serif Bold 23
- Card headlines: DejaVu Sans Bold 12
- Source badges: DejaVu Sans Bold 9 caps, white on red/navy
- Region tags: DejaVu Sans Bold 9 caps, red
- Stat numbers: DejaVu Sans Bold 19, white on ink
- Stat labels: DejaVu Sans 8, ochre on ink
- Text-grid headlines: DejaVu Sans Bold 10
- DATE CHECK: DejaVu Sans Bold 11
- Footer: DejaVu Sans 8 slate

**Layout concept (one sentence + wireframe).** One newspaper page:
masthead + black date bar (date left, counts right) + a UTC daypart strip,
a full-width hero lead, three rows of four drawn lead cards, a black stat
band, a red-outlined DATE CHECK strip, then a 4-column text grid of 22
more stories, then a sources footer with the HOW SURE legend.

```
+--------------------------------------------------+
| THE WORLD IN ONE DAY                             |
|########## SATURDAY 28 NOVEMBER 2026 · 35 STORIES#|
| THE DAY IN UTC: DAWN ... MORNING ... MIDDAY ...  |
+--------------------------------------------------+
| [HERO SCENE missile] | RIYADH headline + WHY ... |
+--------------------------------------------------+
| [scene][scene][scene][scene]  (4 drawn cards)    |
| [scene][scene][scene][scene]  (4 drawn cards)    |
| [scene][scene][scene][scene]  (4 drawn cards)    |
+--------------------------------------------------+
| THE DAY IN NUMBERS: 1,246 | 30 | M6.7 | $13.1BN..|
+--------------------------------------------------+
| DATE CHECK: United Fidelity was Fri 27 Nov — out |
+--------------------------------------------------+
| text grid 22 stories, 4 cols x 6 rows            |
+--------------------------------------------------+
| Sources + HOW SURE legend · Saturday 28 Nov 2026 |
+--------------------------------------------------+
```

**One differentiating principle.** No lead without a picture, a source label
and a checkable fact; no 27 November story anywhere except the DATE CHECK
box that explains why it is out. No outer frame (removed per the NI25
lesson — the page edge is the paper itself). No numbered cards (stories are
not a sequence). See DATE AUDIT below for the first-reported time of every
lead.

**Checked against the brief.** Same proven winner form as the NI26 final
winner and the NI27 provisional top five (dense illustrated broadsheet,
35 stories, drawn leads, newspaper identity, source labels per story) but
our own layout, headlines and pictures: hero is the Riyadh intercept, not
a storm; 13 drawn leads; stat band + DATE CHECK + UTC strip. No
purple-blue gradient, no neon, no rounded shadow cards — flat newsprint,
hairline rules, square corners.

## Stories (35, Saturday 28 November 2026 — see DATE AUDIT)

Drawn leads (13): Houthi missile at Riyadh shot down (CONFIRMED, hero);
Myanmar jet hits school, 30 dead (REPORTED); blast beside school kills 7
in Kunar (REPORTED); Taiwan votes, nuclear restart backed (OFFICIAL);
Victoria sweeps Labor out after 12 years (OFFICIAL); Tirana protest turns
violent (REPORTED); Russia claims record 1,246 drones downed (CLAIM);
M6.7 quake shakes Kamchatka (CONFIRMED); court rejects Argentina
Falklands bid 18-3 (OFFICIAL); US disables second blockade-runner
(REPORTED); Macy's 100th parade marches at last (CONFIRMED); cyber hits UK
benefits and USAF cloud (REPORTED); cult pastor guilty over 123 deaths
(OFFICIAL). Text grid (22): Zelenskyy urges US to press Putin; Ukraine
warship claim in Libya; Spain votes Sunday + Canaries migrant boat; Greece
rescues; Honduras bus crash; Vesia agrees $39m Mets contract; Iran urges
Iraq; Pakistan/Turkey back Saudi; Albanese denied entry; Black Friday
$13.1bn record; Wall Street best week; LA M5.0 quake; EPA Iowa tests;
Shiffrin 2nd at Killington; Utah 12-0; Supreme Court assault-weapons bans;
Pakistan PM calls astronaut in orbit; Zapatistas Tour for Life; Colorado
certifies vote; cargo ship boarded off Yemen; China warplanes around
Taiwan; Ohio State routs Michigan 45-0.

Counts: 35 stories, 27 countries, 8 regions (Middle East, Asia, Oceania,
Europe, North America, South America, Africa, South Atlantic), 9 fields
(conflict, elections, courts, disaster, markets, sport, culture, cyber,
energy).

## DATE AUDIT — every drawn lead + every UTC-strip item

Each story below happened, or was first reported, on Saturday 28 November
2026 (any time zone). Sources are the outlets that first reported it that
day; times are UTC where verified, otherwise the daypart the strip shows.

1. **Riyadh intercept (hero)** — first reported Sat 28 Nov (Reuters,
   "Saudi Arabia intercepts missiles as Houthis claim attacks on Riyadh
   airport, energy sites", 28 Nov; Saudi-led coalition statement Sat 28
   Nov, incl. cruise missile aimed at Riyadh overnight and strikes on
   Sanaa). Event: Sat 28 Nov.
2. **Myanmar school strike** — first reported Sat 28 Nov (Reuters, 28 Nov:
   airstrike on a school in rebel-held Magway, at least 30 killed).
3. **Kunar school blast** — happened Sat 28 Nov morning (AP, 28 Nov:
   explosion beside a middle school in Asadabad, 7 killed, 90+ wounded;
   other wires reported 10 killed, ~110 wounded the same day).
4. **Taiwan votes + nuclear referendum** — voted Sat 28 Nov (AP/Reuters,
   28 Nov; CEC count Sat evening: DPP gains, KMT keeps Taipei; nuclear
   referendum yes 7,197,135 vs no 4,425,494).
5. **Victoria landslide** — decided Sat 28 Nov (ABC/AAP, 28 Nov: Coalition
   wins, ending 12 years of Labor; premier concedes and loses his seat).
6. **Albania protest** — happened Sat 28 Nov, Independence Day (Reuters,
   28 Nov: clashes in Tirana, tear gas and water cannon).
7. **1,246 drones claim** — claimed Sat 28 Nov (Reuters, 28 Nov: Russia's
   Defence Ministry says 1,246 Ukrainian drones shot down overnight,
   incl. 400+ toward Moscow; Ukraine says 9 killed). Labelled CLAIM.
8. **Kamchatka M6.7** — happened Sat 28 Nov 13:15 UTC (USGS/EMSC, 28 Nov:
   M6.7, 62 km NNW of Yelizovo, 188 km deep; no tsunami, no damage).
9. **Falklands tribunal** — decided Sat 28 Nov (AP/Reuters, 28 Nov: ITLOS
   votes 18-3, rejects Argentina's bid to halt Sea Lion drilling).
10. **US disables blockade-runner** — reported Sat 28 Nov (AP, 28 Nov: US
    military says it disabled another ship in the Gulf of Oman trying to
    breach the blockade of Iranian ports).
11. **Macy's parade** — marched Sat 28 Nov (AP, 28 Nov: the postponed
    100th parade steps off Saturday morning, 100 balloons, 1,000 clowns).
12. **Cyber: UK DWP + USAF Cloud One** — reported Sat 28 Nov (AP, 28 Nov:
    UK's biggest-spending department confirms a cyberattack; hackers got
    into the Air Force's Cloud One, critical parts not impacted).
13. **Kenya cult verdict** — decided Sat 28 Nov (28 Nov wires: Paul
    Mackenzie found guilty of involuntary manslaughter of 123 followers).

UTC strip items: DAWN Kunar blast (Sat morning, AP 28 Nov); MORNING Taiwan
polls open (28 Nov); MIDDAY Kamchatka M6.7 at 13:15 UTC (USGS 28 Nov);
AFTERNOON Riyadh intercept + Albania clashes (Reuters 28 Nov); EVENING
Victoria landslide called (ABC/AAP 28 Nov).

Text-grid audit — each of the 22 grid stories, first reported Sat 28 Nov
2026 unless noted:

1. Zelenskyy urges US to press Putin — AP news summary, Sat 28 Nov.
2. Ukraine warship claim in Libya — Zelenskyy said Sat 28 Nov (Reuters, 28 Nov).
3. Spain votes Sunday + Canaries boat — Reuters podcast 28 Nov; 14 dead on
   the migrant boat reported Sat 28 Nov.
4. Greece rescues — Greek coast guard Sat 28 Nov (Reuters, 28 Nov).
5. Honduras bus crash — happened Saturday in Honduras (Reuters; the crash
   is a Sat 28 Nov local-time event).
6. Vesia agrees $39m Mets contract — ESPN/theScore transaction tracker,
   Nov 28 (agreement reported Sat 28 Nov).
7. Iran urges Iraq — Reuters, Sat 28 Nov.
8. Pakistan/Turkey pledge support to Saudi — AP, Sat 28 Nov.
9. Albanese denied entry to Costa Rica — AP wire, Sat 28 Nov.
10. Black Friday $13.1bn — Adobe figure first published Sat 28 Nov 15:48
    UTC (the spending itself was Fri 27 Nov).
11. Wall Street best week — AP news summary, Sat 28 Nov.
12. LA M5.0 quake — 28 Nov (reported 28 Nov 21:00 UTC).
13. EPA Iowa tests — EPA said Saturday (AP/Reuters, 28 Nov).
14. Shiffrin 2nd at Killington — AP wire, Sat 28 Nov.
15. Utah 12-0 — Sat 28 Nov wires.
16. Supreme Court assault-weapons bans — AP wire, Sat 28 Nov.
17. Pakistan PM calls astronaut in orbit — the live call happened
    Sat 28 Nov (AP, published 28 Nov 14:06 UTC; the Shenzhou-24 launch and
    docking were Wed 25 Nov, not the story here).
18. Zapatistas Tour for Life — AP wire, Sat 28 Nov.
19. Colorado certifies 2026 vote — daily brief, Sat 28 Nov.
20. Cargo ship boarded off Balhaf — UKMTO report Sat 28 Nov (Reuters, 28 Nov).
21. China warplanes around Taiwan — Taiwan defence ministry Fri–Sat,
    reported Sat 28 Nov (AP, 28 Nov).
22. Ohio State routs Michigan 45-0 — game played Sat 28 Nov (Michigan
    Athletics 28 Nov 16:09; Detroit Free Press, 28 Nov).

## DATE CHECK — stories deliberately left OUT (9)

- **United Fidelity Bank** — closed by US regulators on **Friday 27 Nov**
  (OCC/FDIC, Fri evening; CNN URL dated 27 Nov). Branches reopened Sat 28
  Nov, but the failure itself is a 27 Nov story. Biggest US bank failure
  since April 2024 ($5.9bn).
- **New Zealand final count** — **Fri 27 Nov**: Luxon coalition holds
  65 of 130 seats, one short of a majority.
- **US goods trade deficit $149.5bn** — reported **Fri 27 Nov** (Census
  advance report).
- **Kuwait drone attack** (two Italians killed) — **Thu 26 Nov**.
- **Trump call to probe GDP figures** — **26 Nov**.
- **NY Senate leader Andrea Stewart-Cousins** — died **Fri 27 Nov**
  (found dead Friday; reported 27 Nov).
- **WWE star Bronson Reed** — died **Fri 27 Nov** (WWE announced it
  Friday; the announcement was dated 28 Nov in some feeds, but the death
  itself was Friday).
- **Peru helicopter crash** — crashed **Thu 26 Nov** night in the VRAEM
  (reported missing Thursday night; wreckage found Fri 27 Nov; defence
  ministry statement Friday; 8 dead, pilot sole survivor).
- **MSF clinic strike, Gaza** — the strike that killed two MSF watchmen
  happened **Fri 27 Nov** night (MSF's own statement: "on Friday, 27
  November 2026"; announced Sat 28 Nov; toll of MSF colleagues killed
  rises to 17).

## How it is built

`draw.py` (Pillow, dev machine only) draws the broadsheet and writes
`assets/entry.png` (1024x1024). `main.py` is stdlib-only: it reads the
shipped PNG, validates it (PNG magic, IHDR, at most 1 MiB, at most
1024x1024, IEND present) and copies the identical bytes to
`$MAKEFUN_OUTPUT_DIR/entry.png`. No network, deterministic — two runs
write the same bytes.

## Grader test

Run with a clean environment the way the grader does:

```
env -i TZ=UTC PYTHONHASHSEED=0 LANG=C.UTF-8 MAKEFUN_OUTPUT_DIR=<dir> python3 -P -s main.py
```

Two runs must produce byte-identical output.
