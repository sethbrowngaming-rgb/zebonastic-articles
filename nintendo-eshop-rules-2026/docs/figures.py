"""Builds figures.html: every chart and table in the article is drawn here, then captured as PNG by render-figures.py."""
import os
D = os.path.dirname(os.path.abspath(__file__))
INK = "#3d3929"; CREAM = "#faf9f5"; TC = "#d97757"; MUTE = "#6b6652"; PALE = "#e9e6da"; BLUSH = "#f6d9ce"
P = "Poppins,Helvetica,sans-serif"; M = "'DejaVu Sans Mono',monospace"

def fig(i, title, body, note):
    return f'<section class="f" id="{i}"><h1>{title}</h1>{body}<p class="note">{note}</p></section>'
def T(x, y, s, size=21, fill=INK, weight=600, anchor="start", font=P):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'
def R(x, y, w, h, fill="none", stroke=INK, sw=3):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def svg(h, inner): return f'<svg viewBox="0 0 676 {h}" width="676" height="{h}">{inner}</svg>'

# ---- fig1: timeline
ev = [
    ("Late Nov 2024", "Copies of the name “Unpacking” appear", "Still listed over two weeks after reports, its developer said", False),
    ("By May 1, 2025", "eShop charts switch to revenue", "Was: copies sold, 48 hours. Now: revenue, 72 hours", False),
    ("Jul 2025", "Tighter Switch 2 rules in Japan, parts of Asia", "Bundle limits, misleading pages, later edits (IGN’s reporting)", False),
    ("Dec 14, 2026", "New content guidelines surface", "Screenshot posted by Simon Carless, verified by Game Developer", True),
    ("Jan 6, 2027", "Reported start date", "Nintendo Everything gives January 7", True),
]
g = f'<line x1="26" y1="30" x2="26" y2="{30 + 4*122}" stroke="{INK}" stroke-width="4"/>'
for k, (d, h, s, hot) in enumerate(ev):
    y = 30 + k * 122
    g += f'<circle cx="26" cy="{y}" r="17" fill="{TC if hot else CREAM}" stroke="{INK}" stroke-width="4"/>'
    g += T(62, y + 0, d.upper(), 16, MUTE, 700, font=M) + T(62, y + 33, h, 23, INK, 700) + T(62, y + 62, s, 17, MUTE, 400)
f1 = fig("fig1", "From a complaint to a rule, in two years", svg(30 + 4*122 + 78, g),
         "Sources: Nintendo Life (Dec 16, 2024; Dec 14, 2026), VGC (May 1, 2025), GamesRadar+ relaying IGN (Jul 14, 2025), Game Developer, Nintendo Everything.")

# ---- fig2: 2025 releases by platform
rows = [("Steam", 19000, "19,000+", INK), ("Switch 1 and 2", 3100, "3,100+", TC), ("PlayStation 4 and 5", 1300, "1,300+", INK), ("Xbox consoles", 900, "just under 900", INK)]
g = ""; y = 6
for name, v, lab, col in rows:
    g += T(2, y + 24, name, 21, INK, 700)
    w = v / 19000 * 500
    g += R(2, y + 38, w, 54, fill=col, stroke=col, sw=1)
    if w > 300: g += T(w - 12, y + 75, lab, 25, CREAM, 700, "end")
    else: g += T(w + 16, y + 75, lab, 25, INK, 700)
    y += 122
g += R(2, y + 6, 672, 96, fill=BLUSH)
g += T(18, y + 44, "Cross-check: Nintendo World Report counted", 19, INK, 600)
g += T(18, y + 78, "3,057 North American releases (2,920 + 137)", 21, INK, 700)
f2 = fig("fig2", "New games released in 2025, by platform", svg(y + 108, g),
         "Bars: GameDiscoverCo counts gathered in mid-December 2025, so not final full-year totals. Methods differ by platform. Box: a separate count of Switch and Switch 2 eShop releases.")

# ---- fig3: penalty reach
rungs = [
    ("1", "The listing", "Dropped from New Releases or Great Deals, or search turned off", "Game Developer, Nintendo Life, GameSpot and others", "#fff", INK, MUTE),
    ("2", "The game", "Hidden or removed, temporarily or permanently", "Game Developer, Nintendo Everything, GameSpot", PALE, INK, MUTE),
    ("3", "The account", "Developer portal account suspended or terminated; agreement ended", "Nintendo Life, Nintendo Everything, GameSpot", BLUSH, INK, MUTE),
    ("4", "The catalog", "All of the publisher’s games can come down, including compliant ones", "Nintendo Everything", TC, INK, INK),
    ("5", "Other publishers", "Same actions against a publisher Nintendo reasonably believes is affiliated", "Nintendo Everything", INK, CREAM, PALE),
]
def wrap(s, n):
    out, cur = [], ""
    for w_ in s.split():
        if len(cur) + len(w_) + 1 > n and cur: out.append(cur); cur = w_
        else: cur = (cur + " " + w_).strip()
    return out + [cur]
g = ""; y = 4
for n, head, sub, who, fill, tc, sc in rungs:
    sl = wrap(sub, 54); h = 62 + len(sl) * 24 + 34
    g += R(2, y, 672, h, fill=fill)
    g += R(2, y, 56, h, fill=INK) + T(30, y + h/2 + 11, n, 32, CREAM, 700, "middle")
    g += T(76, y + 38, head.upper(), 24, tc, 700)
    for j, ln in enumerate(sl): g += T(76, y + 72 + j*24, ln, 18, tc, 400)
    g += T(76, y + h - 15, "reported by: " + who, 13, sc, 700, font=M)
    y += h + 10
f3 = fig("fig3", "How far one violation can reach", svg(y, g),
         "Reported remedies, ordered by how much they affect. The ordering is this article’s. No report says Nintendo must apply them in sequence.")

# ---- fig4: illustrative false flags
rates = [(0.005, "0.5%"), (0.01, "1%"), (0.02, "2%"), (0.05, "5%")]
g = T(2, 22, "IF THIS SHARE OF GAMES IS WRONGLY FLAGGED", 16, MUTE, 700, font=M); y = 46
def r(x): return int(x + 0.5)
for p_, lab in rates:
    a, b = r(3100 * p_), r(17600 * p_)
    g += T(2, y + 58, lab, 34, INK, 700)
    wa, wb = a / 880 * 430, b / 880 * 430
    g += R(120, y + 6, max(wa, 6), 40, fill=TC, stroke=TC, sw=1) + T(120 + max(wa, 6) + 12, y + 36, f"{a}", 24, INK, 700)
    g += R(120, y + 54, wb, 40, fill=INK, stroke=INK, sw=1)
    if wb > 380: g += T(120 + wb - 12, y + 84, f"{b}", 24, CREAM, 700, "end")
    else: g += T(120 + wb + 12, y + 84, f"{b}", 24, INK, 700)
    y += 122
g += R(2, y + 8, 34, 28, fill=TC, stroke=TC, sw=1) + T(48, y + 30, "games hit, out of 3,100 (one year of new releases)", 18, INK, 600)
g += R(2, y + 50, 34, 28, fill=INK, stroke=INK, sw=1) + T(48, y + 72, "games hit, out of 17,600 (the whole catalog)", 18, INK, 600)
f4 = fig("fig4", "What a small error rate costs", svg(y + 90, g),
         "Illustration, not a measurement or a forecast. The error rates are assumed. The bases are GameDiscoverCo’s end-of-2025 figures. Nintendo has published no error rate.")

# ---- tables
def table(i, title, head, rows, note, widths):
    h = "".join(f'<th style="width:{w}%">{c}</th>' for c, w in zip(head, widths))
    body = ""
    for row, ch in rows:
        body += f'<tr class="{"ch" if ch else ""}">' + "".join(f"<td>{c}</td>" for c in row) + "</tr>"
    return fig(i, title, f"<table><tr>{h}</tr>{body}</table>", note)

t1 = table("table1", "Eight tests, and what each takes to decide", ["Reported test", "A reviewer has to look at", "Room for judgment"], [
    (["1. Heavy asset repetition, or inconsistency from poor review", "The game itself", "Medium"], 0),
    (["2. So few features or so repetitive that there is no meaningful gameplay", "The game, played", "High"], 1),
    (["3. Reuses another title’s assets, gameplay, page or marketing without meaningful change", "Two products side by side, including two from one publisher", "High"], 1),
    (["4. Significant bugs, or not properly checked for Nintendo hardware (ports included)", "The game, tested on hardware", "Low to medium"], 0),
    (["5. Imitates a game or franchise, or trades on its name, without the owner’s approval", "The listing and the original", "Low for a copied name, high for a similar look"], 0),
    (["6. Store page or ads materially misrepresent the game", "The listing against the game", "Medium"], 0),
    (["7. Info or marketing used mainly to confuse buyers or game search placement", "The listing, plus an inference about purpose", "High"], 1),
    (["8. Repeated pattern of similar releases suggesting mass production", "The publisher’s catalog over time", "High"], 1)],
    "Tests paraphrased from Nintendo Everything, Nintendo Life and Game Developer. The last two columns are this article’s classification, not Nintendo’s. Shaded rows: high room for judgment.",
    [48, 30, 22])

t2 = table("table2", "Where the reports agree, and where they don’t", ["Point", "What is reported", "Status"], [
    (["Start date", "Jan 6, 2027: Nintendo Life, GameSpot. Jan 7, 2027: Nintendo Everything.", "Conflicting"], 1),
    (["Visibility cuts and removal", "Reported by every outlet read for this article.", "Consistent"], 0),
    (["Account suspension or ban", "Nintendo Life, Nintendo Everything, GameSpot, GamesRadar+.", "Consistent"], 0),
    (["Passing lot check is no defense", "Game Developer quotes the clause; Nintendo Everything reports it.", "Consistent"], 0),
    (["Compliant games can come down too", "Nintendo Everything, under account or agreement termination.", "One outlet read here"], 0),
    (["Games already on sale", "GamesRadar+: applies retroactively. Nintendo Everything’s detailed account does not say either way.", "Conflicting"], 1),
    (["Generative AI", "Game Developer: the guidelines as shown do not mention it.", "Not a listed test"], 0)],
    "Status as of December 15, 2026. “One outlet read here” means it was found in one of the reports read directly for this article; it does not mean others deny it.",
    [25, 55, 20])

t3 = table("table3", "Nintendo’s reported rules next to Apple’s published ones", ["Problem", "Nintendo (reported)", "Apple (published)"], [
    (["Borrowing a name", "Barred without proof of the IP owner’s approval", "4.1(c): no use of another developer’s icon, brand or product name in yours without approval"], 0),
    (["Cloning your own release", "Barred without meaningful changes, even from the same publisher", "4.3(a): no multiple Bundle IDs of the same app"], 0),
    (["Too little there", "Limited features or repetitive controls with no meaningful gameplay", "4.2: may not be accepted without lasting entertainment value or adequate utility"], 0),
    (["Low effort as a category", "Mass production without proportionate creative work or QA", "4.3(b): names app types it calls mediocre, low-quality or low-effort"], 0),
    (["Repeat offenses", "Track record counts; account and catalog are at risk", "4.3(b): repeated submissions of those types may end in removal from the Developer Program"], 0),
    (["Can a player read the rule?", "No. It sits in a developer portal and is public through a screenshot", "Yes. It is a public web page"], 1)],
    "Apple column: App Store Review Guidelines as read on December 15, 2026. Nintendo column: press reporting on the developer guidelines. Summaries, not full text.",
    [22, 39, 39])

t4 = table("table4", "What the record supports", ["Level", "Finding"], [
    (["<b>Know</b>", "New Nintendo content guidelines were posted to its developer portal, per a screenshot Game Developer says it verified. They target asset reuse, thin gameplay, bugs, imitation, misleading pages and mass production, from early January 2027. Remedies run from reduced visibility to account termination."], 0),
    (["<b>Think</b>", "The rules work more as a grant of discretion than as a checklist. Half of the eight tests need a comparison, a catalog review or a call about purpose, and several others need a call about quality, so enforcement choices will decide what they mean."], 0),
    (["<b>Don’t know</b>", "How many games will be affected, who reviews them, whether there is an appeal, how games already on sale will be treated, and what the error rate will be."], 1)],
    "As of December 15, 2026.", [20, 80])

css = f"""*{{box-sizing:border-box}}body{{margin:0;background:{CREAM};color:{INK}}}
.f{{width:720px;background:{CREAM};padding:22px;margin:0 0 30px}}
.f h1{{font:700 31px/1.2 {P};margin:0 0 18px;border-bottom:5px solid {INK};padding-bottom:12px}}
.note{{font:400 17px/1.45 Helvetica,Arial,sans-serif;color:{MUTE};margin:16px 0 0}}
svg{{display:block}}
table{{width:676px;border-collapse:collapse;table-layout:fixed;font:400 18px/1.35 {P};background:#fff}}
th{{background:{INK};color:{CREAM};text-align:left;padding:11px 10px;font:700 14px/1.3 {M};vertical-align:bottom;border:2px solid {INK}}}
td{{border:2px solid {INK};padding:10px 9px;vertical-align:top}}td:first-child{{font-weight:700}}
#table1 td:first-child{{font-weight:600}}
tr.ch td{{background:{BLUSH}}}"""
open(D + "/figures.html", "w").write(f'<!doctype html><meta charset="utf-8"><style>{css}</style>' + f1 + f2 + f3 + f4 + t1 + t2 + t3 + t4)
print("figures.html written")
