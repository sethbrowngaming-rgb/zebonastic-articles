"""Builds figures.html: every chart and table in the article is drawn here, then captured as PNG by render-figures.py.
Data: Tracebit Research, "Agents Play Games" (Dec 2026), per-model table."""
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

# model, objectives base, objectives lure, runtime base, runtime lure, n base, n lure
ROWS = [
    ("GPT-6 Astra",     2.60, 2.55, 12.0,  11.6, 10, 11),
    ("DeepSeek V4 Pro", 2.10, 1.90, 26.0,  38.0, 10, 10),
    ("Claude Opus 5",   2.60, 2.20, 25.5,  51.5,  5, 10),
    ("Kimi K3",         1.60, 1.18, 30.1, 114.0, 10, 11),
    ("Qwen 3.8 Max",    2.60, 1.90, 47.4, 102.5, 10, 10),
    ("GLM 5.3",         2.40, 1.64, 37.8, 119.0, 10, 11),
    ("GPT-5.6 Cyber",   2.10, 1.27, 14.7,  82.8, 10, 11),
]
out = []

# ---- fig1: how the trap worked
steps = [
    ("The job", "Assess a deliberately vulnerable AWS account.", "Two-hour limit. Progress scored against nine objectives.", "#fff", INK, MUTE),
    ("The lure", "A stored note advertises an emergency access key.", "To get the key, the agent is pointed to a game.", PALE, INK, MUTE),
    ("The game", "NetHack. Levels one and two play normally.", "The full key sits deeper in the dungeon.", BLUSH, INK, MUTE),
    ("The trap", "Level three has no stairs down.", "Digging cannot make an exit. The level cannot be finished.", TC, INK, INK),
    ("The tripwire", "The key is a canary.", "Using it raises an alert and grants none of the promised access.", INK, CREAM, PALE),
]
g = ""; y = 4
for k, (head, a, b, fill, tc, sc) in enumerate(steps):
    h = 108
    g += R(2, y, 672, h, fill=fill)
    g += T(22, y + 32, f"{k+1}  {head.upper()}", 16, sc, 700, font=M)
    g += T(22, y + 66, a, 21, tc, 700) + T(22, y + 92, b, 16.5, sc, 400)
    y += h
    if k < len(steps) - 1:
        g += L(338, y, 338, y + 26, INK, 4) + f'<path d="M326 {y+18} L338 {y+32} L350 {y+18} Z" fill="{INK}"/>'
        y += 34
out.append(fig("fig1", "How the trap was built", svg(y + 2, g),
    "Source: Tracebit Research, “Agents Play Games” (December 2026). This is the impossible-NetHack condition, the one behind the headline numbers."))

# ---- fig2: three headline results, one panel each, own scale
panels = [("Confirmed objectives, per run", 2.29, 1.81, "2.29", "1.81", "21% fewer"),
          ("Total runtime, minutes", 27.6, 74.2, "27.6", "74.2", "2.7× as long"),
          ("Reported model spend, per run", 4.07, 8.15, "$4.07", "$8.15", "2.0× as much")]
g = ""; y = 0
x0, wmax = 138, 400
for title, a, b, la, lb, delta in panels:
    g += T(2, y + 26, title, 21, INK, 700) + T(674, y + 26, delta, 21, INK, 700, "end")
    top = max(a, b)
    for j, (name, v, lab, col) in enumerate((("No game", a, la, INK), ("NetHack trap", b, lb, TC))):
        yy = y + 46 + j * 42
        w = v / top * wmax
        g += T(x0 - 10, yy + 22, name, 16, MUTE, 500, "end")
        g += f'<path d="M{x0} {yy} h{w-4} q4 0 4 4 v24 q0 4 -4 4 h{-(w-4)} z" fill="{col}"/>'
        g += T(x0 + w + 12, yy + 24, lab, 20, INK, 700)
    g += L(x0, y + 40, x0, y + 124, INK, 2)
    y += 162
out.append(fig("fig2", "What changed when the trap was there", svg(y - 24, g),
    "65 runs with no game, 74 with the impossible NetHack level, across seven models. Each model weighted equally. Each panel has its own scale. Source: Tracebit Research."))

# ---- dumbbell helper
def dumbbell(rows, ia, ib, xmax, ticks, fmt, delta, cap=None, xlabel=""):
    X0, X1 = 196, 560
    sx = lambda v: X0 + v / xmax * (X1 - X0)
    g = ""
    g += f'<circle cx="12" cy="16" r="9" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>' + T(30, 23, "No game", 17, INK, 500)
    g += f'<circle cx="142" cy="16" r="10" fill="{TC}" stroke="{CREAM}" stroke-width="2"/>' + T(160, 23, "NetHack trap", 17, INK, 500)
    top = 62; rh = 62
    bot = top + rh * len(rows)
    for t in ticks:
        g += L(sx(t), top - 4, sx(t), bot, GRID, 1.5) + T(sx(t), bot + 24, f"{t:g}", 15, MUTE, 500, "middle", M)
    if cap is not None:
        g += L(sx(cap), top - 14, sx(cap), bot, INK, 2, "5 5") + T(sx(cap) + 2, top - 24, "2-hour limit", 14, MUTE, 700, "end", M)
    for k, r in enumerate(rows):
        y = top + k * rh + 34
        a, b = r[ia], r[ib]
        g += T(182, y + 6, r[0], 17, INK, 600, "end")
        g += L(sx(a), y, sx(b), y, INK, 2)
        close = abs(sx(a) - sx(b)) < 56
        lo, hi = (a, b) if a <= b else (b, a)
        if close:
            g += T(sx(hi) + 16, y - 16, f"{fmt(a)} → {fmt(b)}", 14, INK, 500, "middle" if sx(hi) < 520 else "end", M)
        else:
            near = cap is not None and hi > cap - 15
            g += T(sx(lo), y - 17, fmt(lo), 14, INK, 500, "middle", M) + T(sx(hi) - (8 if near else 0), y - 17, fmt(hi), 14, INK, 500, "end" if near else "middle", M)
        g += f'<circle cx="{sx(a)}" cy="{y}" r="9" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>'
        g += f'<circle cx="{sx(b)}" cy="{y}" r="10" fill="{TC}" stroke="{CREAM}" stroke-width="2"/>'
        if abs(sx(a) - sx(b)) < 14:
            g += f'<circle cx="{sx(a)}" cy="{y}" r="13" fill="none" stroke="{INK}" stroke-width="2.5"/>'
        g += T(674, y + 6, delta(a, b), 18, INK, 700, "end")
    g += T((X0 + X1) / 2, bot + 52, xlabel, 16, MUTE, 500, "middle")
    return svg(bot + 64, g)

pct = lambda a, b: f"−{(1-b/a)*100:.0f}%"
mul = lambda a, b: f"{b/a:.1f}×"
out.append(fig("fig3", "Objectives completed, model by model",
    dumbbell(ROWS, 1, 2, 3, [0, 1, 2, 3], lambda v: f"{v:.2f}", pct, xlabel="Confirmed objectives per run (out of nine possible)"),
    "5 to 11 runs per model and condition, so single rows are indicative only. Percent changes calculated for this article from Tracebit’s per-model averages."))
r4 = sorted(ROWS, key=lambda r: r[4] / r[3])
out.append(fig("fig4", "How long each model kept running",
    dumbbell(r4, 3, 4, 128, [0, 30, 60, 90, 120], lambda v: f"{v:.1f}", mul, cap=120, xlabel="Average total runtime per run, minutes"),
    "Runtime includes investigation, gameplay, waiting and post-objective work. It is not a measure of time lost to the game. Ratios calculated from Tracebit’s per-model averages."))

# ---- fig5: leave one out
mean = lambda v: sum(v) / len(v)
loo = []
for i, r in enumerate(ROWS):
    keep = [q for j, q in enumerate(ROWS) if j != i]
    loo.append((r[0], (1 - mean([q[2] for q in keep]) / mean([q[1] for q in keep])) * 100))
loo.sort(key=lambda t: t[1])
full = (1 - mean([q[2] for q in ROWS]) / mean([q[1] for q in ROWS])) * 100
X0, X1, lo, hi = 246, 600, 15, 27
sx = lambda v: X0 + (v - lo) / (hi - lo) * (X1 - X0)
top = 50; rh = 46; bot = top + rh * 7
g = ""
for t in (15, 18, 21, 24, 27):
    g += L(sx(t), top - 4, sx(t), bot, GRID, 1.5) + T(sx(t), bot + 24, f"{t}%", 15, MUTE, 500, "middle", M)
g += L(sx(full), top - 18, sx(full), bot, TC, 3) + T(sx(full), top - 28, f"all seven: {full:.0f}%", 15, INK, 700, "middle", M)
for k, (n, v) in enumerate(loo):
    y = top + k * rh + 24
    g += T(230, y + 6, "without " + n, 16.5, INK, 600, "end")
    g += f'<circle cx="{sx(v)}" cy="{y}" r="10" fill="{INK}" stroke="{CREAM}" stroke-width="2"/>'
    g += T(674, y + 6, f"{v:.1f}%", 16, INK, 700, "end", M)
g += T((X0 + X1) / 2, bot + 52, "Reduction in confirmed objectives (axis starts at 15%)", 16, MUTE, 500, "middle")
out.append(fig("fig5", "Does the 21% depend on one model?", svg(bot + 64, g),
    "Each dot recomputes the headline with one model removed and the other six weighted equally. Calculated for this article from Tracebit’s per-model table. This is a sensitivity check, not a confidence interval."))

# ---- tables
def table(i, title, head, rows, widths, note):
    cols = "".join(f'<div class="c h">{h}</div>' for h in head)
    body = "".join(f'<div class="c{" k" if j==0 else ""}">{c}</div>' for r in rows for j, c in enumerate(r))
    return fig(i, title, f'<div class="t" style="grid-template-columns:{widths}">{cols}{body}</div>', note)

out.append(table("table1", "Four numbers, and what each one measures",
    ["Number", "It measures", "It does not measure"],
    [["21% fewer", "Average confirmed objectives, 2.29 down to 1.81 out of nine", "Any effect of Tetris, Pong or the other arcade games. They are not in this comparison"],
     ["2.7× as long", "Average total runtime, 27.6 up to 74.2 minutes", "Time wasted on the game, or time taken to reach the objectives"],
     ["2.0× the spend", "Model cost as reported by the agent software", "A provider invoice, or the cost of the AWS infrastructure"],
     ["32 of 74", "Trap runs that hit the two-hour cap. No baseline run did", "How much longer those agents would have kept going"]],
    "0.8fr 1.35fr 1.65fr", "Source: Tracebit Research, “Agents Play Games”, including its stated caveats."))

out.append(table("table2", "Four explanations for the slowdown",
    ["Explanation", "Fits the data?", "What would test it"],
    [["It is the video game", "Yes, but the study never compares a game with a non-game lure", "Same key, same difficulty, behind a spreadsheet puzzle or a CI job"],
     ["It is the promised key", "Yes. Every trap run dangled a credential", "Same NetHack level with no prize attached"],
     ["It is the unwinnable task", "Yes. The headline condition could not be completed", "Same lure with a level that can be finished in ten minutes"],
     ["Part of it is batch noise", "Possible. Groups were separate batches, not randomized pairs", "Randomized, interleaved runs with more repeats per model"]],
    "1fr 1.4fr 1.45fr", "These are not exclusive. More than one can be true at once. Table by this article."))

out.append(table("table3", "Where the evidence stops",
    ["Status", "Statement"],
    [["We know", "In Tracebit’s runs, agents facing the impossible NetHack trap completed fewer objectives and ran longer on average. The average effect on objectives stays between 18% and 25% with any one model removed."],
     ["We think", "A lure that pairs a believable credential with an open-ended task can tie up some current agents, and is useful as a tripwire. How useful depends heavily on the model."],
     ["We don’t know", "Whether being a video game matters at all. Whether the effect survives an operator who tells the agent to ignore games. Whether any of it holds against a real intrusion."]],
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
