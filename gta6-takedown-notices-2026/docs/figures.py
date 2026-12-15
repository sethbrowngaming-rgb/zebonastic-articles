"""Builds figures.html: every chart and table in the article is drawn here from notice-data.json, then captured as PNG.
Repository names are never drawn: notices carry anonymous labels."""
import os, json
D = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(D + "/notice-data.json"))
S, N = DATA["summary"], DATA["notices"]
INK = "#3d3929"; CREAM = "#faf9f5"; TC = "#d97757"; MUTE = "#6b6652"; PALE = "#e9e6da"; BLUSH = "#f6d9ce"
P = "Poppins,Helvetica,sans-serif"; M = "'DejaVu Sans Mono',monospace"

def fig(i, title, body, note):
    return f'<section class="f" id="{i}"><h1>{title}</h1>{body}<p class="note">{note}</p></section>'
def T(x, y, s, size=21, fill=INK, weight=600, anchor="start", font=P):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'
def R(x, y, w, h, fill="none", stroke=INK, sw=3, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'
def svg(h, inner): return f'<svg viewBox="0 0 676 {h}" width="676" height="{h}">{inner}</svg>'
def fmt(n): return f"{n:,}"

# ---------------------------------------------------------------- figure 1: filings by date
d1, d3, n24 = S["dec01"], S["dec03"], S["nov24"]
g = T(2, 24, "FILING DATE (as named in GitHub's archive)", 15, MUTE, 700, font=M)
BX, BW = 200, 380
scale = lambda v: v / 8200 * BW
rows = [
    ("Nov 18", "4 notices", "GTA V port projects (not GTA VI)", None, None, None, MUTE),
    ("Nov 24", "1 notice", "GTA VI: one PC recompilation project", n24["net"], n24["low"], n24["high"], INK),
    ("Dec 1", "11 notices", "GTA VI: 10 PC ports and 1 arcade-minigame remake", d1["net"], d1["low"], d1["high"], TC),
    ("Dec 3", "10 notices", "GTA VI: PC ports", d3["net"], d3["low"], d3["high"], INK),
]
y = 44
for date, cnt, what, net, lo, hi, col in rows:
    g += R(1.5, y, 673, 118, fill="#fff")
    g += T(16, y + 50, date, 30, INK, 700) + T(16, y + 84, cnt, 20, MUTE, 600)
    g += T(BX, y + 28, what, 16, MUTE, 600)
    if net is None:
        g += T(BX, y + 74, "GitHub's notes give no repository counts", 17, MUTE, 400, font=M)
    else:
        bw = scale(net)
        g += R(BX, y + 40, bw, 38, fill=col, stroke=col, sw=1)
        approx = "" if lo == hi else "≈"
        inside = bw > 250
        g += T(BX + bw - 10 if inside else BX + bw + 10, y + 69, f"{approx}{fmt(net)}", 24, CREAM if inside else INK, 700, "end" if inside else "start")
        sub = "exact figure in GitHub's note" if lo == hi else f"allowing for rounding: {fmt(lo)} to {fmt(hi)}"
        g += T(BX, y + 102, sub, 14, MUTE, 400, font=M)
    y += 128
tot = S["gta6_net_total"]
g += R(1.5, y + 2, 673, 128, fill=BLUSH, stroke=INK)
g += T(16, y + 34, "GTA VI, all three filings", 20, INK, 700)
g += T(16, y + 72, "22 notices", 26, INK, 700) + T(190, y + 72, f"≈{fmt(round(tot['mid'], -2))} repositories", 26, INK, 700)
g += T(16, y + 100, f"Sum of GitHub's network sizes: {fmt(tot['mid'])}", 14, MUTE, 400, font=M)
g += T(16, y + 118, f"Allowing for rounding: {fmt(tot['low'])} to {fmt(tot['high'])}", 14, MUTE, 400, font=M)
f1 = fig("fig1", "Four filings, one fork-network count", svg(y + 142, g),
         "Repositories are the whole fork networks GitHub reports processing for each notice, not separate projects. Counts above 1,000 appear in GitHub's notes already rounded (for example, 3.4k).")

# ---------------------------------------------------------------- figure 2: per-notice network sizes
rows2 = [r for r in N if r["work"] == "GTA VI"]
LAB = {"2026-11-24": "Nov 24", "2026-12-01": "Dec 1", "2026-12-03": "Dec 3"}
colour = {"2026-11-24": INK, "2026-12-01": TC, "2026-12-03": MUTE}
order = []
for dt in ("2026-11-24", "2026-12-01", "2026-12-03"):
    grp = sorted([r for r in rows2 if r["date"] == dt], key=lambda r: -r["net"])
    order += [(dt, i + 1, r) for i, r in enumerate(grp)]
g = ""
X0, W = 120, 430
sc = lambda v: v / 3400 * W
yy = 40
for k in (0, 1000, 2000, 3000):
    g += f'<line x1="{X0 + sc(k)}" x2="{X0 + sc(k)}" y1="26" y2="{40 + len(order) * 25}" stroke="{PALE}" stroke-width="2"/>' + T(X0 + sc(k), 18, f"{k:,}", 13, MUTE, 400, "middle", M)
for dt, i, r in order:
    lab = f"{LAB[dt]} · #{i}"
    g += T(X0 - 10, yy + 17, lab, 15, INK, 600, "end", M)
    w = max(sc(r["net"]), 3)
    g += R(X0, yy + 2, w, 20, fill=colour[dt], stroke=colour[dt], sw=1)
    txt = ("≈" if r["net_rounded"] else "") + fmt(r["net"])
    g += T(X0 + w + 8, yy + 18, txt, 15, INK, 700, font=M)
    if r["arcade_remake"]:
        g += T(X0 + w + 50, yy + 18, "← fan remake of an arcade minigame, not a port", 14, TC, 700, font=M)
    yy += 25
g += T(X0 + W / 2, yy + 34, "Repositories in the fork network GitHub processed", 17, INK, 600, "middle")
f2 = fig("fig2", "Twenty-two notices, very uneven reach", svg(yy + 50, g),
         "Each bar is one notice. Notices are numbered within each date, largest first. Three notices account for about 9,100 of the roughly 13,900 repositories; six reach fewer than 20.")

# ---------------------------------------------------------------- figure 3: anatomy of the sentence
def box(x, y, w, h, tag, lines, fill="#fff", tagfill=INK):
    s = R(x, y, w, h, fill=fill) + R(x, y, 150, 30, fill=tagfill, stroke=tagfill) + T(x + 12, y + 21, tag, 14, CREAM, 700, font=M)
    for i, t in enumerate(lines): s += T(x + 14, y + 58 + i * 26, t, 20, INK, 600)
    return s
g = T(2, 22, "THE SENTENCE, IN FOUR PARTS (paraphrased, except the highlighted words)", 14, MUTE, 700, font=M)
g += box(2, 38, 672, 88, "WHO", ["Third parties using GitHub"])
g += T(338, 146, "↓", 24, MUTE, 700, "middle")
g += box(2, 156, 672, 88, "DOING WHAT", ["Decompiling and recompiling leaked console code"])
g += T(338, 264, "↓", 24, MUTE, 700, "middle")
g += box(2, 274, 672, 88, "TO MAKE", ["An unauthorized, working PC build of GTA VI"])
g += T(338, 382, "↓", 24, MUTE, 700, "middle")
g += R(2, 392, 672, 100, fill=BLUSH) + R(2, 392, 150, 30, fill=TC, stroke=TC) + T(14, 413, "WHEN (quoted)", 14, INK, 700, font=M)
g += T(338, 468, "“prior to Take-Two’s commercial release”", 27, INK, 700, "middle")
g += R(2, 514, 672, 142, fill="#fff", dash="9 6") + T(16, 544, "NOT STATED IN THE SENTENCE", 15, MUTE, 700, font=M)
for i, t in enumerate(["Which platform the commercial release is for", "A date or window", "A price, edition or storefront", "Any mention of a roadmap or announcement"]):
    g += T(20, 574 + i * 25, "✕  " + t, 19, INK, 600)
g += R(2, 674, 672, 56, fill=INK) + T(338, 709, "Word for word the same in 20 of the 22 GTA VI notices", 19, CREAM, 700, "middle")
f3 = fig("fig3", "Five words carry the whole story", svg(736, g),
         "Present in 10 of 11 notices on Dec 1 and all 10 on Dec 3. Absent from the Nov 24 notice and from the notice about an arcade-minigame remake. Source: GitHub's public DMCA archive.")

# ---------------------------------------------------------------- figure 4: inference ladder
rungs = [
    ("CONFIRMED", INK, CREAM, CREAM, "Twenty notices carry one identical sentence", "Read directly from GitHub's archive."),
    ("STRONG INFERENCE", TC, INK, INK, "The sentence presumes a further release, most plausibly on PC", "Consoles went on sale Nov 19; Take-Two says the builds were taken about Nov 20; “prior to” looks ahead. The builds discussed are PC builds. Other platforms are not excluded."),
    ("WEAK INFERENCE", BLUSH, INK, MUTE, "It reflects an actual Take-Two release plan", "Notices are advocacy documents, and the wording is also a way to argue harm. No announcement or company comment backs it."),
    ("SPECULATION", "#fff", INK, MUTE, "Take-Two has set a PC date and will announce it soon", "Nothing in the notices or in Take-Two's Nov 9 lineup says so."),
    ("SPECULATION", "#fff", INK, MUTE, "That date falls before March 31, 2027", "One outlet's own reasoning from Take-Two's fiscal year. The outlet itself says the wording does not confirm it."),
]
def wrap(t, n):
    out, line = [], ""
    for w in t.split():
        if len((line + " " + w).strip()) > n: out.append(line); line = w
        else: line = (line + " " + w).strip()
    return out + [line]
g = ""
y = 4
for k, (tag, fill, tc, sc, head, sub) in enumerate(reversed(rungs)):
    n = len(rungs) - k
    hl, sl = wrap(head, 40), wrap(sub, 66)
    h = 44 + len(hl) * 27 + len(sl) * 20 + 14
    g += R(2, y, 672, h, fill=fill, stroke=INK)
    g += R(2, y, 52, h, fill=INK, stroke=INK) + T(28, y + h / 2 + 10, str(n), 30, CREAM, 700, "middle")
    g += T(70, y + 28, tag, 14, sc, 700, font=M)
    for j, ln in enumerate(hl): g += T(70, y + 58 + j * 27, ln, 21, tc, 700)
    for j, ln in enumerate(sl): g += T(70, y + 58 + len(hl) * 27 + 4 + j * 20, ln, 15, sc if fill != INK else CREAM, 400)
    y += h + 10
g += T(338, y + 16, "↑ each step relies on the one below it", 15, MUTE, 600, "middle", M)
f4 = fig("fig4", "How far the evidence climbs", svg(y + 30, g),
         "Confidence labels follow the article's claim ledger. Read from the bottom up.")

# ---------------------------------------------------------------- tables
def table(i, title, head, rows, note, widths):
    h = "".join(f'<th style="width:{w}%">{c}</th>' for c, w in zip(head, widths))
    body = ""
    for r, ch in rows:
        body += f'<tr class="{"ch" if ch else ""}">' + "".join(f"<td>{c}</td>" for c in r) + "</tr>"
    return fig(i, title, f"<table><tr>{h}</tr>{body}</table>", note)

t1 = table("table1", "What GitHub's archive holds", ["Filed", "Notices", "Work and targets", "Repos processed", "Has the sentence", "GitHub note on §1201"], [
    (["Nov 18", "4", "GTA V ports and browser versions", "not stated", "n/a (GTA V)", "none shown"], 0),
    (["Nov 24", "1", "GTA VI: one PC recompilation project", "3,007", "No", "No"], 0),
    (["Dec 1", "11", "GTA VI: 10 PC ports, 1 arcade remake", "≈7,857", "10 of 11", "9 of 11"], 1),
    (["Dec 3", "10", "GTA VI: PC ports", "≈3,028", "10 of 10", "10 of 10"], 1),
    (["GTA VI total", "22", "21 PC ports, 1 arcade remake", "≈13,900", "20 of 22", "19 of 22"], 0)],
    "≈ marks sums that include GitHub's rounded counts (3.4k, 2.7k, 1k, 1.2k). The 13,900 total could be 13,640 to 14,140. “§1201” is the anti-circumvention section of US copyright law.",
    [12, 12, 27, 16, 16, 17])

t2 = table("table2", "What was reported, and what the archive shows", ["Reported", "By", "The archive shows"], [
    (["Take-Two “confirmed” a PC release", "PC Gamer, Hypebeast, MP1st (headlines)", "The sentence names no platform and no date. Help Desk Geek and Android Headlines point this out."], 1),
    (["Over 7,000 “projects” taken down", "GamesRadar (headline), PC Gamer", "11 notices that reach fork networks totalling about 7,857 repositories. Forks are not separate projects."], 1),
    (["11 notices on Dec 1, about 7,800 repositories", "Notebookcheck, TweakTown", "Matches: 11 notices, ≈7,857. One of the eleven targets an arcade-minigame remake, not a port."], 0),
    (["About 14,000 repositories in all", "Mixvale (“nearly”), GTABoom (headline)", "About 13,900 (13,640–14,140). “Nearly 14,000” fits; “over 14,000” is not established."], 0),
    (["Ten PC-port notices; whole fork networks of about 7,850; a §1201 note on nine of the ten", "Make Tech Easier", "Matches the archive: ten PC-port notices on Dec 1, about 7,857 repositories, nine with GitHub's §1201 note."], 0)],
    "Outlets named are those whose text was read for this article. Shaded rows mark where a headline or figure goes beyond the archive.",
    [26, 27, 47])

t3 = table("table3", "Three readings of the phrase", ["Reading", "What supports it", "What weakens it"], [
    (["<b>A.</b> A PC release is coming", "The sentence is about unauthorized PC builds. Consoles went on sale Nov 19; Take-Two says the builds were taken about Nov 20; “prior to” looks ahead.", "No platform named. No announcement. Take-Two's Nov 9 lineup lists PS5 and Xbox Series X|S only."], 1),
    (["<b>B.</b> Pleading language, not a plan", "Identical in 20 notices, which suggests template wording. Notices are advocacy documents, and GitHub found the §1201 argument insufficient in 19.", "“Prior to” still presumes something later. The notices do not explain why the sentence appears from Dec 1 on and not on Nov 24."], 0),
    (["<b>C.</b> Some other future release", "The sentence does not name a platform. One outlet allows a next-generation version.", "No source points to one. The sentence's own subject is PC builds."], 0)],
    "Reading A is the most direct reading of the text. The documents alone cannot rule out B or C.", [22, 40, 38])

t4 = table("table4", "What the record supports", ["Level", "Finding"], [
    (["<b>Know</b>", "20 of 22 GTA VI notices carry one identical sentence about a “commercial release”. It names no platform, date or price. GitHub processed about 13,900 repositories across three filings. Take-Two's Nov 9 earnings release and Rockstar's platforms support page list PS5 and Xbox Series X|S only."], 0),
    (["<b>Think</b>", "The sentence presumes a further commercial release, most plausibly a PC version. “Confirmed” goes further than the text does."], 0),
    (["<b>Don’t know</b>", "Whether it reflects a decided plan. When any release might come. Why the sentence appears from Dec 1 and not in the Nov 24 notice. What Take-Two means by the wording; none of the coverage reviewed quotes a company statement on it."], 1)],
    "As of December 14, 2026.", [20, 80])

css = f"""*{{box-sizing:border-box}}body{{margin:0;background:{CREAM};color:{INK}}}
.f{{width:720px;background:{CREAM};padding:22px;margin:0 0 30px}}
.f h1{{font:700 31px/1.2 {P};margin:0 0 18px;border-bottom:5px solid {INK};padding-bottom:12px}}
.note{{font:400 17px/1.45 Helvetica,Arial,sans-serif;color:{MUTE};margin:16px 0 0}}
svg{{display:block}}
table{{width:676px;border-collapse:collapse;table-layout:fixed;font:400 19px/1.35 {P};background:#fff}}
th{{background:{INK};color:{CREAM};text-align:left;padding:11px 10px;font:700 15px/1.3 {M};vertical-align:bottom;border:2px solid {INK}}}
td{{border:2px solid {INK};padding:11px 10px;vertical-align:top}}td:first-child{{font-weight:700}}
tr.ch td{{background:{BLUSH}}}
#table1 table{{font-size:17px}}#table2 table{{font-size:18px}}#table1 td{{padding:10px 8px}}"""
open(D + "/figures.html", "w").write(f'<!doctype html><meta charset="utf-8"><style>{css}</style>' + f1 + f2 + f3 + f4 + t1 + t2 + t3 + t4)
print("figures.html written")
