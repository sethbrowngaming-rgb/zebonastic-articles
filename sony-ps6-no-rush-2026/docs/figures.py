"""Builds figures.html: every chart and table in the article is drawn here, then captured as PNG by render-figures.py.
Facts come from the pages listed in the article's source list (read Dec 18-19, 2026)."""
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

# ---- fig1: dated record of what Sony said about the next console
ev = [("Feb 2026", "Bloomberg: Sony weighing 2028 or 2029", "Unnamed sources. Sony did not respond to requests for comment", "#fff", INK, MUTE),
      ("May 8", "Earnings call: Totoki says nothing is decided", "Timing and price undecided; memory prices expected high in FY2027", "#fff", INK, MUTE),
      ("Jul 1", "PlayStation Blog: no new discs from Jan 2028", "A software notice. The post does not discuss a next console", PALE, INK, MUTE),
      ("Aug 2026", "WSJ interview, as relayed by the press", "No fixed date. One headline called the date indefinitely delayed", "#fff", INK, MUTE),
      ("Nov 5", "Q2 call: CFO says next platform on schedule", "Investment from April 2027; memory aligned for that year", BLUSH, INK, MUTE),
      ("Nov 26", "Mizuho interview recorded", "Japanese with English subtitles; 48 minutes long", "#fff", INK, MUTE),
      ("Dec 17", "Video posted; headlines say hints, confirms", "None of the passages outlets transcribed names the PS6", TC, INK, INK)]
g = ""; y = 4
for k, (date, head, sub, fill, tc, sc) in enumerate(ev):
    h = 88
    g += R(2, y, 672, h, fill=fill)
    g += T(20, y + 36, date.upper(), 16.5, tc, 700, font=M)
    g += T(148, y + 37, head, 18.5, tc, 700) + T(148, y + 66, sub, 14, sc, 400)
    y += h
    if k < len(ev) - 1:
        g += L(70, y, 70, y + 18, INK, 4); y += 18
out.append(fig("fig1", "Sony’s record on the next console, 2026", svg(y + 2, g),
    "Sources: Bloomberg via Push Square (Feb), earnings-call reports (May 8, Nov 5), PlayStation Blog (Jul 1), press accounts of the WSJ interview (Aug), Sony investor-relations page (Dec 17)."))

# ---- fig2: PS5 sell-in by quarter (Sony data page)
fy = {"FY2024": [2.4, 3.8, 9.5, 2.8], "FY2025": [2.5, 4.0, 7.9, 1.5], "FY2026": [1.6, 2.6, None, None]}
col = {"FY2024": PALE, "FY2025": INK, "FY2026": TC}
qn = ["Apr–Jun", "Jul–Sep", "Oct–Dec", "Jan–Mar"]
base = 330; ppu = 28; x0 = 40; gw = 156
g = ""
lx = 40
for name in fy:
    g += R(lx, 10, 18, 18, fill=col[name]) + T(lx + 28, 25, name, 16, INK, 700, font=M); lx += 150
for v in (0, 2, 4, 6, 8, 10):
    yy = base - v * ppu
    g += L(x0, yy, 660, yy, GRID if v else INK, 1.5 if v else 3)
    g += T(x0 - 8, yy + 5, str(v), 13.5, MUTE, 500, "end", M)
for qi in range(4):
    gx = x0 + 12 + qi * gw
    for si, name in enumerate(fy):
        v = fy[name][qi]; bx = gx + si * 44
        if v is None:
            g += f'<rect x="{bx}" y="{base-22}" width="38" height="22" fill="none" stroke="{MUTE}" stroke-width="2" stroke-dasharray="5 4"/>'
            continue
        g += R(bx, base - v * ppu, 38, v * ppu, fill=col[name])
        g += T(bx + 19, base - v * ppu - 7, f"{v:.1f}", 14.5, INK, 700, "middle", M)
    g += T(gx + 63, base + 26, qn[qi], 16, INK, 700, "middle", M)
# year-on-year strip, chronological
yy0 = base + 52
g += T(2, yy0, "YEAR-ON-YEAR CHANGE, LAST FOUR REPORTED QUARTERS", 14.5, INK, 700, font=M)
strip = [("Oct–Dec 2025", "−17%"), ("Jan–Mar 2026", "−46%"), ("Apr–Jun 2026", "−36%"), ("Jul–Sep 2026", "−35%")]
for k, (lab, pct) in enumerate(strip):
    bx = 2 + k * 169
    g += R(bx, yy0 + 14, 165, 74, fill="#fff" if k < 3 else BLUSH)
    g += T(bx + 82, yy0 + 54, pct, 28, INK, 700, "middle", P)
    g += T(bx + 82, yy0 + 77, lab, 13.5, MUTE, 500, "middle", M)
out.append(fig("fig2", "PS5 shipments by quarter, millions", svg(yy0 + 98, g),
    "Source: Sony Interactive Entertainment business-data page, read Dec 19, 2026. Sell-in: units shipped to retailers, including returned and refurbished products. Fiscal year runs April to March. Dashed boxes mark quarters not yet reported. Changes computed from the table by this article."))

# ---- tables
def table(i, title, head, rows, widths, note):
    cols_ = "".join(f'<div class="c h">{h}</div>' for h in head)
    body = "".join(f'<div class="c{" k" if j==0 else ""}">{c}</div>' for r in rows for j, c in enumerate(r))
    return fig(i, title, f'<div class="t" style="grid-template-columns:{widths}">{cols_}{body}</div>', note)

out.append(table("table1", "What the transcribed passages contain",
    ["Topic", "In them?", "Detail"],
    [["PS5 performance", "Yes", "Described as doing very well"],
     ["Price increases", "Yes", "Customers kept buying after past rises. Sony will watch whether that continues"],
     ["Units sold", "Yes, in three", "About 100 million, in the Wccftech, Kotaku and Inven versions. Sony’s data page shows more than 100 million shipped as of Nov 10"],
     ["Engagement", "Yes", "Called very high. The aim is incremental unit growth while keeping it"],
     ["Generational transition", "Yes", "Sony is not in a situation where it really needs to push it aggressively or chase hardware penetration"],
     ["Player feedback", "Yes", "Sony wants to take it into account as it considers what to do"],
     ["Memory supply", "Yes, wording varies", "A fair amount of 2027 volume secured (one translation). The meaning of 2027 is not defined"],
     ["The name PS6", "No", "Not in any passage the outlets quote"],
     ["Launch date, window, price", "No", "None given in those passages"]],
    "1.05fr 0.85fr 2.1fr", "Paraphrased by this article from the outlets’ transcriptions of Sony’s English subtitles. “No” means absent from the passages quoted, not from the full 48 minutes. Sources 2, 3, 4, 5, 6, 11. Table by this article."))

out.append(table("table2", "Headline wording against the same outlet’s text",
    ["Outlet", "Headline", "What the outlet’s text shows"],
    [["Wccftech", "Says Totoki hints the PS6 is not coming soon", "The quoted block does not name the PS6. The PS6 reading is the article’s own inference"],
     ["Tom’s Guide", "Says Totoki confirms the PS6 is in no rush", "Introduces the quote by referring to the PS6, but the quoted sentence does not name it"],
     ["Notebookcheck", "Says the remarks hint at a PS6 delay", "Says Totoki does not name the PS6. A 2028-or-later release is the outlet’s own reading"],
     ["Kotaku", "Ends its headline by tying the remark to the PS6", "Quoted remarks do not mention the PS6. The text calls a slower-shift reading easy to draw"],
     ["Insider Gaming", "Puts the PS6 in the headline", "Quotes a few short phrases. None names the PS6"],
     ["Inven Global", "No need to rush a PS5 successor", "Closest to the transcript. Notes that Sony has announced no PS6 release window"]],
    "1.2fr 1.35fr 1.85fr", "Headlines paraphrased or shortened. Sources 2, 3, 4, 5, 6, 8. Table by this article."))

out.append(table("table3", "Four ways to read the December remark",
    ["Reading", "What supports it", "What cuts against it, or is unknown"],
    [["PS5 is healthy and Sony is choosing to stretch the generation", "Totoki: PS5 doing very well, buying continued after price rises, engagement very high", "Quarterly shipments fell 17% to 46% year on year across the last four reported quarters. The measure behind the praise is not stated"],
     ["Memory costs favor a later, pricier console", "May: memory prices expected to stay high through 2027; timing and price undecided", "Nov: CFO says development is on schedule and enough memory is secured for the year from April 2027. No source ties the December remark to memory"],
     ["The remark is investor-relations messaging", "Posted on the investor site, in a talk with an analyst", "No source says this. Untested. Speculation"],
     ["The remark is about marketing posture, not the date", "The wording is about pushing a transition and chasing penetration", "The sources do not say what question was asked. Interpretation"]],
    "1.15fr 1.45fr 1.6fr", "Readings framed by this article. The first two have documented support; the last two are hypotheses. Sources 2, 4, 11, 13, 19, 20. Table by this article."))

out.append(table("table4", "What was read, and how",
    ["Source", "How it was read", "Limit"],
    [["Sony investor page", "Page text, Dec 18", "The video was not opened. The page carries no transcript"],
     ["Outlet transcriptions", "Fetched pages and excerpts", "English subtitles are a translation. Outlets differ in wording. One set of quotes comes from an X account’s translation"],
     ["Sony data page", "Table read, Dec 19", "Sell-in, not sell-through. Dashed boxes: FY2026 Oct–Mar not yet reported"],
     ["May and Nov earnings calls", "Press accounts", "Not checked against Sony’s transcripts. May was heard through an interpreter"],
     ["WSJ (Aug), Bloomberg (Feb)", "Press summaries", "Paywalled. Original wording not read"]],
    "1.1fr 1.0fr 1.9fr", "Table by this article."))

html = f"""<!doctype html><meta charset="utf-8"><style>
body{{margin:0;background:{CREAM}}}
.f{{width:720px;box-sizing:border-box;padding:22px;background:{CREAM};color:{INK}}}
.f h1{{font:700 27px/1.25 {P};margin:0 0 20px;border-left:10px solid {TC};padding-left:14px}}
.note{{font:14px/1.45 Helvetica,Arial,sans-serif;color:{MUTE};margin:16px 0 0;border-top:2px solid {INK};padding-top:10px}}
.t{{display:grid;border-top:3px solid {INK};border-left:3px solid {INK}}}
.c{{border-right:3px solid {INK};border-bottom:3px solid {INK};padding:12px 11px;font:16.5px/1.42 Helvetica,Arial,sans-serif;background:#fff;overflow-wrap:anywhere}}
.c.h{{background:{INK};color:{CREAM};font:700 15px/1.3 {P}}}
.c.k{{background:{BLUSH};font:700 16px/1.35 {P}}}
</style>""" + "".join(out)
open(os.path.join(D, "figures.html"), "w").write(html)
print("ok")
