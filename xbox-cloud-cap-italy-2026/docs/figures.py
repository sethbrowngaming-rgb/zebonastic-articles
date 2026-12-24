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

ev=[("Sep 3 2026","Microsoft announces monthly caps","Effective “in November”; no day given","#fff"),
("Early Sep","Some members get an exemption email","Reported from a handful of countries; no official list","#fff"),
("Oct 21","Extra-hour packs priced","Xbox Insider preview, US dollars","#fff"),
("November","Caps take effect","15, 10 or 5 hours a month by plan","#fff"),
("Dec 21","Italy opens an investigation","Case PS13238. No finding has been made",TC)]
g="";y=4
for k,(date,h,sub,fill) in enumerate(ev):
    g+=R(2,y,672,86,fill=fill)+T(16,y+38,date.upper(),15,INK,700,font=M)+T(172,y+36,h,18,INK,700)+T(172,y+64,sub,14,INK,400)
    y+=86
    if k<len(ev)-1: g+=L(80,y,80,y+16,INK,4); y+=16
out.append(fig("fig1","From announcement to investigation",svg(y+4,g),"Sources 1, 2, 4 and 7 in the article. Chart by this article."))

g=""; base=330
g+=L(10,base,666,base)
for i,(n,v) in enumerate([("Ultimate",15),("Premium",10),("Essential",5)]):
    x=60+i*210; h=v*18
    g+=R(x,base-h,140,h,fill=[TC,INK,PALE][i])+T(x+70,base-h-12,f"{v} h",26,INK,700,"middle",M)+T(x+70,base+30,n,19,INK,700,"middle")
out.append(fig("fig2","Included cloud hours per month",svg(base+44,g),"Before November 2026, eligible members had no monthly hour limit. Unused included hours do not roll over. Sources 2 and 3."))

g=""; base=330
g+=L(10,base,666,base)
for i,(n,p,h) in enumerate([("10 hours",3.99,10),("25 hours",7.99,25),("50 hours",11.99,50)]):
    x=60+i*210; c=p/h*100; ht=c*6.5
    g+=R(x,base-ht,140,ht,fill=TC)+T(x+70,base-ht-12,f"{c:.0f}¢ / h",24,INK,700,"middle",M)+T(x+70,base+30,n,19,INK,700,"middle")+T(x+70,base+56,f"${p}",17,MUTE,600,"middle",M)
out.append(fig("fig3","What an extra hour costs, by pack",svg(base+68,g),"US introductory prices in dollars. Cents per hour computed by this article. Sources 3 and 4."))

def table(i,title,head_,rows,widths,note):
    cols_="".join(f'<div class="c h">{h}</div>' for h in head_)
    b="".join(f'<div class="c{" k" if j==0 else ""}">{c}</div>' for r in rows for j,c in enumerate(r))
    return fig(i,title,f'<div class="t" style="grid-template-columns:{widths}">{cols_}{b}</div>',note)
out.append(table("table1","Italy’s conditions beside the public record",["What the rule asks","What is public","Still missing"],
[["Contract allows the change and gives a valid reason","Microsoft states a reason: rising cloud costs","The contract clause was not reviewed here"],
["No extra cost to the consumer","The cap adds no fee. Hours beyond it are sold","Whether paid replacement hours matter to this test"],
["Consumer is clearly informed","Public blog post on Sep 3; emails reported in some countries","What Italian members were sent"],
["Advance notice on a durable medium, if the change hurts","Caps began about two months after the blog post","Whether each affected Italian got such notice"],
["Free exit within 30 days, unless the harm is minor","No Italy-specific offer found","The start date of anyone’s 30 days"],
["Exception: keep the old service at no extra cost","Offered to some members elsewhere, by reports","Whether Italy is included"]],"1.25fr 1.2fr 1.05fr","Rule paraphrased from sources 5 and 6. Table by this article."))
out.append(table("table2","One month on Ultimate, extra hours at US prices",["Hours streamed","Beyond the 15 included","Cheapest pack that covers it","Cost that month"],
[["15","0","None","$0"],["25","10","10 hours","$3.99"],["40","25","25 hours","$7.99"],["65","50","50 hours","$11.99"]],"1fr 1fr 1.2fr 1fr","Calculated by this article from sources 3 and 4. Excludes the subscription itself. Unused bought hours carry forward."))
out.append(table("table3","The exemption, as far as it is documented",["Question","Answer"],
[["Who is exempt?","Some members on auto-renewing plans, per an email that names no country list"],
["Which countries?","Reports name Australia, Brazil, Germany, then Poland or France"],
["What ends it?","Cancelling and buying again"],
["Later changes?","The email promises at least 60 days’ notice"],
["Italy?","Not established either way"]],"0.9fr 2.2fr","Sources 7 to 9. Table by this article."))
out.append(table("table4","Where the record stands",["Level","Statement"],
[["We know","Game Pass cloud gaming now has monthly caps, and Italy is investigating"],
["We know","The regulator has made no finding"],
["We think","The exemption and notice questions will matter more than the 4% figure (interpretation)"],
["We don’t know","What Italian members were told or offered"],
["We don’t know","Why only some markets were reportedly exempted"]],"0.8fr 2.6fr","Table by this article."))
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
