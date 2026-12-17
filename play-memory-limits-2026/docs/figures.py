"""Builds figures.html: every chart and table in the article is drawn here, then captured as PNG by render-figures.py.
Threshold data: Google Play Console Help, "Preview: Memory Usage Optimization", read Dec 16, 2026."""
import os
D = os.path.dirname(os.path.abspath(__file__))
INK = "#3d3929"; CREAM = "#faf9f5"; TC = "#d97757"; MUTE = "#6b6652"; PALE = "#e9e6da"; BLUSH = "#f6d9ce"; GRID = "#dedacb"
P = "Poppins,Helvetica,sans-serif"; M = "'DejaVu Sans Mono',monospace"

def fig(i, title, body, note):
    return f'<section class="f" id="{i}"><h1>{title}</h1>{body}<p class="note">{note}</p></section>'
def T(x, y, s, size=21, fill=INK, weight=600, anchor="start", font=P):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'
def R(x, y, w, h, fill="none", stroke=INK, sw=3):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def L(x1, y1, x2, y2, stroke=INK, sw=3, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{d}/>'
def svg(h, inner): return f'<svg viewBox="0 0 676 {h}" width="676" height="{h}">{inner}</svg>'
out = []

# ---- fig1: games' limits by RAM tier
TIERS = [("4 GB", 2.25, 2.0), ("6 GB", 2.75, 2.5), ("8 GB", 3.5, 2.75), ("12 GB", 4.0, 3.2), ("16 GB", 5.0, 3.5)]
X0, X1, MAX = 118, 596, 5.0
sx = lambda v: X0 + v / MAX * (X1 - X0)
g = f'<rect x="2" y="6" width="22" height="18" rx="3" fill="{INK}"/>' + T(34, 22, "Playing (foreground)", 17, INK, 500)
g += f'<rect x="270" y="6" width="22" height="18" rx="3" fill="{TC}"/>' + T(302, 22, "Background and user-perceived services", 17, INK, 500)
top, rh = 62, 92
bot = top + rh * len(TIERS)
for t in range(0, 6):
    g += L(sx(t), top - 6, sx(t), bot, GRID, 1.5) + T(sx(t), bot + 24, f"{t} GB", 15, MUTE, 500, "middle", M)
for k, (name, fgv, bgv) in enumerate(TIERS):
    y = top + k * rh
    g += T(X0 - 14, y + 42, name, 21, INK, 700, "end") + T(X0 - 14, y + 64, "phone", 14, MUTE, 500, "end")
    for j, (v, col) in enumerate(((fgv, INK), (bgv, TC))):
        yy = y + 10 + j * 34
        w = sx(v) - X0
        g += f'<path d="M{X0} {yy} h{w-4} q4 0 4 4 v20 q0 4 -4 4 h{-(w-4)} z" fill="{col}"/>'
        g += T(X0 + w + 10, yy + 21, f"{v:g}", 17, INK, 700, font=M)
out.append(fig("fig1", "How much memory a game can use", svg(bot + 36, g),
    "90th-percentile limits for anonymous RSS + swap, games only. No limit is set for phones reporting under 3,200 MB or over 18,432 MB of total memory, or for the cached state. Source: Google Play Console Help, Memory Usage Optimization (read Dec 16, 2026)."))

# ---- fig2: timeline
ev = [("Aug 19", "Android says per-app memory limits are spreading", "Android 17 limits, starting on Pixel, expanding to other phone makers", "#fff", INK, MUTE),
      ("Aug 26", "Play announces the thresholds", "Enforcement “starting in February 2027”, more details later in the year", "#fff", INK, MUTE),
      ("Nov 30", "A copy of Google’s help page still says 28 days", "Evaluation on the last 28 days of data, using data from Android 13", PALE, INK, MUTE),
      ("Dec 9", "Play formalizes the Product Requirements", "A firm deadline: February 15, 2027", BLUSH, INK, MUTE),
      ("Dec 16", "The live pages today", "Rolling 7 days, data from Android 16+. The 28-day line is gone", TC, INK, INK),
      ("Feb 15", "Enforcement can begin (2027)", "Visibility, updates and new installs can be restricted", INK, CREAM, PALE)]
g = ""; y = 4
for k, (date, head, sub, fill, tc, sc) in enumerate(ev):
    h = 96
    g += R(2, y, 672, h, fill=fill)
    g += T(20, y + 38, date.upper(), 17, tc, 700, font=M)
    g += T(132, y + 39, head, 19, tc, 700) + T(132, y + 70, sub, 14.2, sc, 400)
    y += h
    if k < len(ev) - 1:
        g += L(64, y, 64, y + 22, INK, 4); y += 22
out.append(fig("fig2", "How the rule arrived", svg(y + 2, g),
    "Sources: Android Developers Blog (Aug 19 and Aug 26), Play Console Help (stored copy of Nov 30, announcement of Dec 9, live pages read Dec 16)."))

# ---- fig3: hypothetical, 7-day vs 28-day
BASE, BAD, LIMIT, BAD_DAYS = 2.0, 2.6, 2.25, 14
daily = lambda d: BAD if 1 <= d <= BAD_DAYS else BASE
roll = lambda d, n: sum(daily(x) for x in range(d - n + 1, d + 1)) / n
days = list(range(-6, 37))
X0, X1, Y0, Y1, LO, HI = 62, 660, 392, 104, 1.9, 2.7
px = lambda d: X0 + (d - days[0]) / (days[-1] - days[0]) * (X1 - X0)
py = lambda v: Y0 - (v - LO) / (HI - LO) * (Y0 - Y1)
g = R(2, 2, 672, 42, fill=INK) + T(338, 30, "HYPOTHETICAL GAME · NOT MEASURED DATA", 17, CREAM, 700, "middle", M)
g += f'<rect x="{px(1)}" y="{Y1}" width="{px(15)-px(1)}" height="{Y0-Y1}" fill="{PALE}"/>'
g += T((px(1) + px(15)) / 2, Y1 - 14, "bad update is live", 15, MUTE, 600, "middle")
for v in (2.0, 2.2, 2.4, 2.6):
    g += L(X0, py(v), X1, py(v), GRID, 1.2) + T(X0 - 10, py(v) + 5, f"{v:.1f}", 15, MUTE, 500, "end", M)
g += T(6, Y1 - 14, "GB", 15, MUTE, 500, font=M)
g += L(X0, py(LIMIT), X1, py(LIMIT), INK, 2, "3 5") + T(X0 + 6, py(LIMIT) - 9, "limit 2.25", 15, INK, 700, "start", M)
def line(n, col, dash):
    pts = " ".join(f"{px(d):.1f},{py(roll(d,n)):.1f}" for d in days)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="3.5" stroke-linejoin="round"{da}/>'
g += line(28, INK, "10 6") + line(7, TC, "")
g += T(px(7.5), py(2.6) - 12, "7-day average", 17, INK, 700, "middle")
g += T(px(23.2), py(2.33) - 8, "28-day average", 17, INK, 700, "start")
for d in (1, 15):
    g += L(px(d), Y1, px(d), Y0, MUTE, 1.5)
for d in (1, 15, 29):
    g += T(px(d), Y0 + 26, f"day {d}", 15, MUTE, 500, "middle", M)
g += L(X0, Y0, X1, Y0, INK, 2)
def over(n):
    f = [d for d in range(1, 120) if roll(d, n) > LIMIT]; return f[0], f[-1]
a7, b7 = over(7); a28, b28 = over(28)
assert (a7, b7, a28, b28) == (3, 18, 12, 30), (a7, b7, a28, b28)
y = Y0 + 52
for (lab, a, b, col, dash) in (("7-day window", a7, b7, TC, False), ("28-day window", a28, b28, INK, True)):
    g += T(2, y + 21, lab, 17, INK, 700)
    g += L(px(days[0]), y + 40, X1, y + 40, GRID, 10)
    g += f'<rect x="{px(a-0.5)}" y="{y+35}" width="{px(b+0.5)-px(a-0.5)}" height="10" rx="4" fill="{col}"/>'
    g += T(X1, y + 21, f"over the limit: day {a} to day {b}", 15.5, INK, 500, "end", M)
    y += 66
out.append(fig("fig3", "The same bad update, judged two ways", svg(y + 2, g),
    "Assumed: daily P90 sits at 2.0 GB, jumps to 2.6 GB for a 14-day update, then returns to 2.0 GB on day 15. Assumed: a window’s value is the average of its daily P90s. Google has not published how it combines the days. Limit shown: games, foreground, 4 GB phones."))

# ---- fig4: where the sample lands
steps = [("1  PLAYING", "Foreground", "2.25 GB", "The game is on screen.", "#fff", INK, MUTE),
         ("2  PRESSES HOME", "User-perceived services", "2 GB", "For a moment, while onPause() and onStop() run.", TC, INK, INK),
         ("3  GONE", "Cached", "no RAM limit", "The game has finished stopping. (Bitmaps: 400 MB limit.)", PALE, INK, MUTE)]
g = ""; y = 4
for k, (step, bucket, lim, sub, fill, tc, sc) in enumerate(steps):
    h = 132
    g += R(2, y, 672, h, fill=fill)
    g += T(22, y + 36, step, 17, sc, 700, font=M) + T(654, y + 38, lim, 26, tc, 700, "end")
    g += T(22, y + 78, bucket, 27, tc, 700) + T(22, y + 110, sub, 16.5, sc, 400)
    y += h
    if k < 2:
        g += L(338, y, 338, y + 26, INK, 4) + f'<path d="M326 {y+18} L338 {y+32} L350 {y+18} Z" fill="{INK}"/>'
        y += 34
out.append(fig("fig4", "One game, one 4 GB phone, three buckets", svg(y + 2, g),
    "A single-process app sampled in step 2 is counted under User-perceived services. Games’ limits for the 4 GB tier shown. Sources: Android Developers, Memory usage (anonymous RSS + swap); Play Console Help, Memory Usage Optimization."))

# ---- tables
def table(i, title, head, rows, widths, note):
    cols = "".join(f'<div class="c h">{h}</div>' for h in head)
    body = "".join(f'<div class="c{" k" if j==0 else ""}">{c}</div>' for r in rows for j, c in enumerate(r))
    return fig(i, title, f'<div class="t" style="grid-template-columns:{widths}">{cols}{body}</div>', note)

out.append(table("table1", "What Google’s pages said, then and now",
    ["", "Before the December update", "Live on December 16"],
    [["How long Play looks", "The last 28 days of data", "Daily P90 over a rolling 7-day period"],
     ["Which data", "Available data from Android 13 up", "Metrics are reported on Android 16 and up"],
     ["When", "“From February 2027”", "Beginning February 15, 2027"],
     ["Where the rule lives", "Technical quality requirements page", "Product Requirements page, marked “Preview”"]],
    "0.85fr 1.25fr 1.35fr", "“Before” column: stored copy of support.google.com answer 17492799 retrieved Nov 30, 2026. “Live” column: answer 18852573, read Dec 16, 2026. Table by this article."))

out.append(table("table2", "What Google says it can do to a game that fails",
    ["Action", "What it means for you"],
    [["Console warning", "Play Console tells you which requirement you are failing"],
     ["Limited visibility", "Harder to discover. A direct link to the listing still works"],
     ["Limited regions", "Downloadable only in some regions. Players elsewhere keep the game but stop getting updates"],
     ["Update limits", "A cap on how often you can submit for review, including store listing changes and open tests"],
     ["Paused acquisitions", "New players temporarily can’t install"],
     ["Rejection", "A new game or update is not published. An existing version stays up"],
     ["Removal", "The game and all its previous versions come off Google Play"]],
    "0.75fr 2.25fr", "These are the actions listed for Product Requirements in general. Google does not say which one a memory failure triggers, or in what order. Source: Play Console Help, Product Requirements Enforcement."))

out.append(table("table3", "Why would 28 become 7? Four readings",
    ["Explanation", "For", "Against or unknown"],
    [["Google tightened the rule", "A shorter window reacts faster to a bad build", "Google has not said it made the rule stricter. A short window also clears faster"],
     ["The August text was boilerplate", "The 28-day sentence compared itself to existing vitals metrics", "No statement from Google that it was a mistake"],
     ["The data changed", "The Android versions named changed at the same time, from 13+ to 16+", "Co-occurrence only. No source links the two edits"],
     ["They describe different steps", "Play Console still offers 28-day summaries alongside 7-day findings", "The old sentence was about evaluating quality, not about display"]],
    "1fr 1.4fr 1.45fr", "These are not exclusive. The available sources document the change but do not establish the reason. Table by this article."))

out.append(table("table4", "Where the evidence stops",
    ["Status", "Statement"],
    [["We know", "Enforcement can start February 15, 2027. The live requirements page evaluates daily P90 over a rolling 7-day period, with separate limits by RAM tier and app state."],
     ["We think", "A short bad release is more likely to get a game flagged under this rule than under the 28-day rule described in August. Checking a 28-day summary alone could miss it."],
     ["We don’t know", "Why the window changed. How Google combines seven daily values. How much data a small game needs before it is judged. How many games are over the limits today."]],
    "0.55fr 2.45fr", "Summary of this article’s conclusions."))

html = f"""<!doctype html><meta charset="utf-8"><style>
body{{margin:0;background:{CREAM}}}
.f{{width:720px;box-sizing:border-box;padding:22px;background:{CREAM};color:{INK}}}
.f h1{{font:700 27px/1.25 {P};margin:0 0 20px;border-left:10px solid {TC};padding-left:14px}}
.note{{font:14px/1.45 Helvetica,Arial,sans-serif;color:{MUTE};margin:16px 0 0;border-top:2px solid {INK};padding-top:10px}}
.t{{display:grid;border-top:3px solid {INK};border-left:3px solid {INK}}}
.c{{border-right:3px solid {INK};border-bottom:3px solid {INK};padding:12px 11px;font:16.5px/1.42 Helvetica,Arial,sans-serif;background:#fff}}
.c.h{{background:{INK};color:{CREAM};font:700 15px/1.3 {P}}}
.c.k{{background:{BLUSH};font:700 16px/1.35 {P}}}
</style>""" + "".join(out)
open(os.path.join(D, "figures.html"), "w").write(html)
print("ok")
