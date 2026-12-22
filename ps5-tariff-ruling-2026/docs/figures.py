"""Draws every chart and table of the article into figures.html; render-figures.py captures them as PNG."""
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

ev=[("Aug 21 2025","PS5 prices up $50 in the US","Sony cites a challenging economic environment","#fff"),
("Feb 20 2026","Supreme Court rejects the IEEPA tariffs","Learning Resources v. Trump","#fff"),
("Apr 2 2026","A second, larger US price rise","$100 on some models, $150 on others; announced Mar 27","#fff"),
("Apr 20 2026","Customs opens its refund website","Refunds go to importers","#fff"),
("Jul 31 2026","Sony expects about ¥80bn back","The figure is for all of Sony Group","#fff"),
("Dec 19 2026","Court dismisses the PS5 buyers’ complaint","Buyers get 45 days to file a new version",TC),
("About Feb 2","Deadline to amend, 2027","45 days counted from Dec 19 by this article",BLUSH)]
g="";y=4
for k,(date,h,sub,fill) in enumerate(ev):
    g+=R(2,y,672,86,fill=fill)+T(16,y+38,date.upper(),15,INK,700,font=M)+T(172,y+36,h,18,INK,700)+T(172,y+64,sub,14,INK,400)
    y+=86
    if k<len(ev)-1: g+=L(80,y,80,y+16,INK,4); y+=16
out.append(fig("fig1","From price rise to dismissal",svg(y+4,g),"Sources 1 to 5 in the article. Chart by this article."))

models=[("PS5",[499.99,549.99,649.99]),("PS5 Digital",[449.99,499.99,599.99]),("PS5 Pro",[699.99,749.99,899.99])]
cols=[PALE,INK,TC]; names=["Before Aug 2025","Aug 2025","Apr 2026"]
g=""
for i,n in enumerate(names): g+=R(20+i*220,6,18,18,fill=cols[i])+T(48+i*220,21,n,15,INK,700,font=M)
base=390; k=0.36
g+=L(10,base,666,base)
for mi,(m,v) in enumerate(models):
    gx=30+mi*218
    for i,x in enumerate(v):
        bx=gx+i*62; h=x*k
        g+=R(bx,base-h,56,h,fill=cols[i])+T(bx+28,base-h-9,f"${x:.0f}" if False else f"${int(x)+1}",15,INK,700,"middle",M)
    g+=T(gx+90,base+28,m,18,INK,700,"middle")
out.append(fig("fig2","US list prices across the two rises",svg(base+40,g),"Recommended retail prices, rounded up one cent (for example $649.99 shown as $650). Bars start at zero. Aug 2025 and Apr 2026 prices: PlayStation Blog. Earlier prices: the new price less the stated rise. Sources 1, 2, 3."))

def table(i,title,head_,rows,widths,note):
    cols_="".join(f'<div class="c h">{h}</div>' for h in head_)
    b="".join(f'<div class="c{" k" if j==0 else ""}">{c}</div>' for r in rows for j,c in enumerate(r))
    return fig(i,title,f'<div class="t" style="grid-template-columns:{widths}">{cols_}{b}</div>',note)
out.append(table("table1","What the court decided, claim by claim",["Issue","Outcome","Reason given"],
[["Standing to sue","Not shown","No misrepresentation or defect alleged. Buyers also did not answer Sony’s causation argument"],
["Damages claims and voluntary payment","Barred","Buyers knew the price and the product when they paid"],
["Declaratory or injunctive relief and voluntary payment","Not barred by this doctrine","It limits damages only"],
["Unjust enrichment","Dismissed","A sales contract sets the price, and it says nothing about refunds"],
["Money had and received","Dismissed","Refunds go to importers; no basis to say Sony holds them for buyers"],
["Declaratory judgment","Dismissed","It depended on the two claims above"],
["Another try","Allowed","Amended complaint due within 45 days"]],"1.15fr 0.8fr 1.9fr","Paraphrased from the order (source 1). Table by this article."))
out.append(table("table2","The 80 billion yen: what Sony’s July remarks do and do not say",["Question","Answer"],
[["Who paid the tariffs being refunded?","The Sony Group as a whole"],
["How much is expected?","About 80 billion yen in the fiscal year"],
["Which segments cite refunds?","Game and Network Services, and Entertainment, Technology and Services"],
["How much of it is PlayStation’s?","No split is given in the July speech"],
["How much came from PS5 buyers?","Not stated"]],"1.2fr 1.8fr","Source 4. Table by this article."))
out.append(table("table3","Related cases, as of December 22, 2026",["Case","Where it stood","Note"],
[["Sony (N.D. Cal.)","Dismissed with leave to amend","Ruling of Dec 19"],
["Microsoft (Xbox)","Plaintiff dropped his claims Dec 18","The court had earlier ordered individual arbitration"],
["Nintendo","Motion to dismiss pending","No ruling found"],
["On (shoes, Oregon)","Magistrate recommended dismissal","Not yet adopted by a district judge in the account relied on"]],"1fr 1.35fr 1.35fr","Sources 6, 7, 8. Table by this article."))
out.append(table("table4","Where the record stands",["Level","Statement"],
[["We know","The complaint was dismissed on Dec 19 and may be refiled"],
["We know","Sony expected about 80 billion yen in refunds group-wide"],
["We think","The hardest obstacle to refiling is the sales contract and the missing misrepresentation (interpretation)"],
["We don’t know","Whether buyers will amend or appeal"],
["We don’t know","How much tariff cost, if any, reached the PS5 price"]],"0.8fr 2.6fr","Table by this article."))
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
