"""Builds figures.html: every chart and table in the article is drawn here, then captured as PNG by render-figures.py.
Facts come from the Unity pages listed in the article's source list (read Dec 18, 2026)."""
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

# ---- fig1: dated timeline
ev = [("Mar 2026", "Staff update lays out the path", "Plan then: 6.7 is the last Mono release; CoreCLR Editor in a 6.8 alpha", "#fff", INK, MUTE),
      ("Jun 2026", "Staff update: 6.7 LTS is the final Mono build", "CoreCLR players in 6.7 are experimental and not supported", "#fff", INK, MUTE),
      ("Jul 21", "Unity 7 announced at Unite Seoul", "Press release: the upgrade needs no rebuilding and breaks nothing", BLUSH, INK, MUTE),
      ("Early Oct", "Public alpha opens", "Alpha 7 notes later list Mono player removal; CoreCLR in the Editor", "#fff", INK, MUTE),
      ("Dec 9", "Unity 6.7 LTS ships", "Project Auditor flags Mono-specific behavior to resolve first", PALE, INK, MUTE),
      ("Dec 14", "Unity 7 public beta opens", "7000.0.0b1; b2 is also out by Dec 18", TC, INK, INK),
      ("Q1 2027", "Full release planned", "Press release says Q1 2027; the landing page says early 2027", INK, CREAM, PALE)]
g = ""; y = 4
for k, (date, head, sub, fill, tc, sc) in enumerate(ev):
    h = 88
    g += R(2, y, 672, h, fill=fill)
    g += T(20, y + 36, date.upper(), 16.5, tc, 700, font=M)
    g += T(148, y + 37, head, 18.5, tc, 700) + T(148, y + 66, sub, 14, sc, 400)
    y += h
    if k < len(ev) - 1:
        g += L(70, y, 70, y + 18, INK, 4); y += 18
out.append(fig("fig1", "From promise to beta", svg(y + 2, g),
    "Sources: Unity staff updates (March and June 2026), press release (July 21), alpha thread (October), Unity 6.7 LTS announcement (December 9), 80.lv (December 14 beta), release notes."))

# ---- fig2: notice ladder (versions, not dates)
cols = [("6.0*", 150), ("6.5", 268), ("6.6", 386), ("6.7", 504), ("7", 622)]
colx = dict(cols)
items = [("Intel Mac Editor and Player", "6.6"), ("Entities Journaling window and API", "6.5"),
         ("Mono desktop players", "6.7"), ("Progressive CPU Lightmapper", "6.7"), ("Managed Stripping level “Low”", "6.0*")]
g = f'<circle cx="16" cy="18" r="9" fill="{CREAM}" stroke="{INK}" stroke-width="3.5"/>' + T(34, 24, "earlier notice from Unity", 16, INK, 500)
g += R(300, 9, 18, 18, fill=INK) + T(328, 24, "removal listed in Unity 7 notes", 16, INK, 500)
top = 62
for (v, x) in cols:
    g += T(x, top, v, 20, INK, 700, "middle", M)
    g += L(x, top + 12, x, top + 12 + 90 * len(items), GRID, 1.5)
for k, (name, notice) in enumerate(items):
    y = top + 24 + k * 90
    g += T(2, y + 18, name, 17.5, INK, 700)
    ly = y + 48
    g += L(colx[notice], ly, colx["7"], ly, TC, 5)
    g += f'<circle cx="{colx[notice]}" cy="{ly}" r="11" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>'
    g += R(colx["7"] - 11, ly - 11, 22, 22, fill=INK)
h = top + 24 + 90 * len(items) + 10
g += T(2, h + 18, "*The 6.0 manual carries the note as read on Dec 18; when it was first added was not checked.", 13.5, MUTE, 400)
g += T(2, h + 38, "Columns are versions, not dates. The Mono notice is the June 2026 statement", 13.5, MUTE, 400)
g += T(2, h + 58, "that 6.7 LTS is the last release built on Mono.", 13.5, MUTE, 400)
out.append(fig("fig2", "Notice before removal, by Unity version", svg(h + 66, g),
    "Sources: Unity staff posts on Intel Macs and on Mono, 6.0 and 6.7 manual pages, release notes 7000.0.0a7 and b1/b2. Chart by this article."))

# ---- fig3: how much change each statement admits (numbered markers on an axis, legend below)
pts = [(0.07, "Manual, CoreCLR page", "points to a summary of breaking changes"),
       (0.21, "6.6 announcement", "advises small code changes first"),
       (0.36, "6.7 LTS blog", "Project Auditor flags what to resolve"),
       (0.56, "Landing page text", "upgrade feels like earlier 6.x ones"),
       (0.72, "Landing page heading", "adds the word major to the promise"),
       (0.93, "July press release", "no rebuilding, nothing broken")]
X0, X1 = 30, 646
ay = 70
g = T(X0, 24, "ADMITS CHANGES TO YOUR CODE", 14.5, INK, 700, font=M) + T(X1, 24, "ADMITS NONE", 14.5, INK, 700, "end", M)
g += f'<rect x="{X0}" y="{ay}" width="{X1-X0}" height="16" fill="{PALE}" stroke="{INK}" stroke-width="3"/>'
for k, (p, a_, b_) in enumerate(pts):
    x = X0 + p * (X1 - X0)
    g += L(x, ay - 10, x, ay, INK, 3)
    g += f'<circle cx="{x}" cy="{ay-26}" r="17" fill="{TC if k==len(pts)-1 else INK}"/>'
    g += T(x, ay - 20, str(k + 1), 18, CREAM if k < len(pts) - 1 else INK, 700, "middle", M)
y = ay + 54
for k, (p, a_, b_) in enumerate(pts):
    g += R(2, y, 672, 60, fill="#fff" if k % 2 == 0 else CREAM)
    g += f'<circle cx="34" cy="{y+30}" r="16" fill="{TC if k==len(pts)-1 else INK}"/>'
    g += T(34, y + 36, str(k + 1), 17, CREAM if k < len(pts) - 1 else INK, 700, "middle", M)
    g += T(64, y + 26, a_, 17.5, INK, 700) + T(64, y + 48, b_, 14.5, MUTE, 400)
    y += 60
out.append(fig("fig3", "How much change each Unity statement admits", svg(y + 4, g),
    "The placement on the bar is this article’s reading of the wording (an interpretation), not a measurement. Sources 1, 2, 5, 6 and 15 in the source list."))

# ---- tables
def table(i, title, head, rows, widths, note):
    cols_ = "".join(f'<div class="c h">{h}</div>' for h in head)
    body = "".join(f'<div class="c{" k" if j==0 else ""}">{c}</div>' for r in rows for j, c in enumerate(r))
    return fig(i, title, f'<div class="t" style="grid-template-columns:{widths}">{cols_}{body}</div>', note)

out.append(table("table1", "Unity’s own wording, side by side",
    ["Where", "What it says"],
    [["Press release, July 21", "A pillar of no breaking changes. The upgrade path needs no rebuilding and no new language."],
     ["Landing page, read Dec 18", "Heading says no major breaking changes. The FAQ asks what that means, but no answer text could be retrieved. The upgrade is designed to feel like earlier 6.x ones."],
     ["6.6 announcement", "To prepare, make small code changes now so scripts work without domain reloads."],
     ["6.7 LTS blog, Dec 9", "Project Auditor flags code that relies on Mono-specific behavior, to resolve before moving to CoreCLR."],
     ["6.7 manual, CoreCLR page", "Points to the upgrade guide for a summary of breaking changes that might affect code under CoreCLR."]],
    "0.8fr 2.2fr", "Paraphrased by this article. Sources 1, 2, 5, 6 and 15. Table by this article."))

out.append(table("table2", "What the Unity 7 notes list as removed or changed",
    ["Change", "What the notes say", "Earlier notice"],
    [["Mono desktop players", "Support removed (alpha 7, carried into the beta)", "June 2026: 6.7 LTS named the final Mono release"],
     ["Mono-based Editor", "Support removed (b2)", "Same post. March 2026 plan: CoreCLR Editor in a 6.8 alpha"],
     ["macOS Intel Editor and Player", "Support removed (b2)", "Deprecated from 6.6. 6.7 LTS is the last release with it"],
     ["Managed Stripping “Low”", "Removed from Player settings. Projects using it open on Minimal, which might increase build size (b1)", "6.0 manual marks it for future deprecation"],
     ["Progressive CPU Lightmapper", "Removed. The baker follows the Default Light Baker setting. LightingSettings.lightmapper deprecated", "6.7 beta manual: deprecated, will be removed"],
     ["Entities Journaling window and API", "Removed (alpha 7)", "Notes say deprecated in 6.5"],
     ["IL2CPP Math.Pow, MathF.Pow", "Updated to match .NET behavior (alpha 7)", "None found in the sources read"]],
    "0.95fr 1.5fr 1.25fr", "Lines read as excerpts of the release-notes pages 7000.0.0a7, b1 and b2, not the pages in full. Table by this article."))

out.append(table("table3", "Removals and default changes inside Unity 6 itself",
    ["Release notes", "Change"],
    [["6.3 beta", "PVRTC compressor removed from the Editor. Projects that used it now use ETC2"],
     ["6.6 alpha", "A number of obsolete audio APIs removed"],
     ["6.7 beta", "UnityWebRequest.enableProfilerBodyCapture removed"],
     ["6.7 alpha", "uGUI canvas scaler default resolution changed from 800x600 to 1920x1080. PhysicsDistanceDefinitionJoint.autoDistance turned on by default"]],
    "0.6fr 2.4fr", "Excerpts from release notes 6000.3.0b5, 6000.6.0a7, 6000.7.0b4 and 6000.7.0a5. Examples, not a count. Table by this article."))

out.append(table("table4", "Where the evidence stops",
    ["Status", "Statement"],
    [["We know", "Unity said in July that the upgrade needs no rebuilding and breaks nothing. The first beta’s notes list removed Mono desktop players, a removed Mono Editor, dropped Intel Mac support, a removed lightmapper and a removed stripping level. Most had earlier notice."],
     ["We think", "The promise is consistent with a narrow reading: projects carry forward and C# stays the language. It is not consistent with a broad reading, because behavior and platform support change and Unity itself tells developers to prepare. Whether a project opens cleanly in the beta was not tested."],
     ["We don’t know", "What Unity counts as a breaking change. How many real projects need edits. Whether the notes change before release. Why the 6.8 plan became Unity 7."]],
    "0.55fr 2.45fr", "Summary of this article’s conclusions."))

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
