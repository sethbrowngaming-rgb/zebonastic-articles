"""Draws every chart and table of the article into figures.html, then saves each as ../images/<id>.png (2x)."""
import os
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,"..","images"); os.makedirs(OUT,exist_ok=True)
INK="#3d3929"; CREAM="#faf9f5"; TC="#d97757"; MUTE="#6b6652"; PALE="#e9e6da"; BLUSH="#f6d9ce"
P="Poppins,Arial,Helvetica,sans-serif"; M="Consolas,'DejaVu Sans Mono',monospace"
def fig(i,title,body,note): return f'<section class="f" id="{i}"><h1>{title}</h1>{body}<p class="note">{note}</p></section>'
def T(x,y,s,size=17,fill=INK,weight=600,anchor="start",font=P): return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'
def R(x,y,w,h,fill="none",stroke=INK,sw=3): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def L(x1,y1,x2,y2,stroke=INK,sw=3,dash=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'
def svg(h,inner): return f'<svg viewBox="0 0 676 {h}" width="676" height="{h}">{inner}</svg>'
def table(i,title,head,rows,widths,note):
    h="".join(f'<div class="c h">{x}</div>' for x in head)
    b="".join(f'<div class="c{" k" if j==0 else ""}">{c}</div>' for r in rows for j,c in enumerate(r))
    return fig(i,title,f'<div class="t" style="grid-template-columns:{widths}">{h}{b}</div>',note)
out=[]

# Speed Way medians read December 30, 2026 (3dmark.com/search); teraflops = cores x 2 x boost clock (NVIDIA)
G=[("RTX 5090",14640,21760*2*2.41/1000),("RTX 5080",9379,10752*2*2.62/1000),("RTX 5070 Ti",7903,8960*2*2.45/1000),("RTX 5070",5963,6144*2*2.51/1000),
("RTX 5060 Ti",4170,4608*2*2.57/1000),("RTX 5060",3570,3840*2*2.50/1000),("RTX 3070",3482,5888*2*1.73/1000),("MTT S180",3461,57.6),
("RTX 4060 Ti 8 GB",3226,4352*2*2.54/1000),("RTX 4060",2663,3072*2*2.46/1000)]
def bars(rows,scale,fmt,x0=190):
    g="";y=4
    for n,v in rows:
        me=n=="MTT S180"; w=v*scale
        g+=T(x0-14,y+25,n,18,INK,700 if me else 500,"end")+R(x0,y+3,w,30,TC if me else INK,INK,2 if me else 0)+T(x0+w+10,y+26,fmt(v),19,INK,700,font=M)
        y+=44
    return g+L(x0,0,x0,y-4,INK,3),y
g,y=bars([(n,s) for n,s,t in G],390/14640,lambda v:f"{v:,}")
out.append(fig("fig1","3DMark Speed Way scores",svg(y,g),"Black bars: middle graphics score of public uploads for single cards, read December 30, 2026. Orange bar: one filmed run at the launch event, on a driver not on UL’s approved list. Sources 6, 7, 8 and 12. Chart by this article."))
rows=sorted([(n,s/t) for n,s,t in G],key=lambda r:-r[1])
g,y=bars(rows,400/rows[0][1],lambda v:f"{v:.0f}")
out.append(fig("fig2","Speed Way points per teraflop",svg(y,g),"Score divided by peak computing power. NVIDIA teraflops worked out from its published cores and clock speeds. The S180 figure is the company’s own. Method follows PC Games Hardware. Sources 2, 5, 12 and 13. Chart by this article."))
def pair(x,title,unit,vals,mx):
    g=T(x,20,title,19,INK,700)+T(x,43,unit,15,MUTE,400); y=60
    for n,v,s,me in vals:
        w=v/mx*230; g+=T(x,y+18,n,16,INK,600)+R(x+1,y+27,w,38,TC if me else INK,INK,2)+T(x+w+12,y+54,s,22,INK,700,font=M); y+=86
    return g
g=pair(0,"On paper","Teraflops",[("MTT S80",14.4,"14.4",1),("GTX 1650",2.98,"3.0",0)],14.4)+L(338,0,338,226,INK,2,"6 6")+pair(362,"In four games","Average frames per second, 1080p",[("MTT S80",42,"42",1),("GTX 1650",117,"117",0)],117)
out.append(fig("fig3","The MTT S80 in 2024: power and frames",svg(230,g),"The two cards ran with different processors: a Ryzen 7 5800X for the S80, a Core i5-12500 for the GTX 1650. Sources 5 and 16. Chart by this article."))

NP='<span style="color:#9a4a2f;font-weight:700">Not published</span>'
out.append(table("table1","Three cards on paper",["","MTT S180","RTX 5080","RTX 5060"],
[["Computing power","57.6 teraflops","56.3 teraflops","19.2 teraflops"],["Memory","96 GB","16 GB","8 GB"],["Memory speed","920 GB per second","960 GB per second","448 GB per second"],
["Ray tracing figure",NP,"171 teraflops","58 teraflops"],["Power draw",NP,"360 watts","145 watts"],["Price and release date",NP,"On sale","On sale"],["Frame rates in games",NP,"Widely tested","Widely tested"]],"1.1fr 1fr 1fr 1fr","As of December 30, 2026. Sources 2, 3 and 5. Table by this article."))
out.append(table("table2","Five claims, and what they leave out",["The claim","What I found","What is missing"],
[["15 times the performance in big games","A Chinese report says this is against the MTT S80","The games, the settings and the frame rates"],
["50 times the ray tracing performance","Also against the S80, which has no ray tracing hardware","The test behind the figure"],
["7 times the AI speed","That is reading a prompt. Writing the answer was 2.2 to 2.9 times as fast","The rival’s name. It is given only as “5X80”"],
["Sharper upscaling than DLSS 4.5","One scene, chosen by the company. PC Games Hardware says the rival model dates from DLSS 4.0","Other scenes, and an outside test"],
["No game it cannot play","Three games shown in a video","Frame rate, resolution and settings"]],"1fr 1.35fr 1.1fr","Sources 3, 4, 17 and 19 to 21. Table by this article."))
out.append(table("table3","Why the score trails the specifications",["Explanation","What fits","What is missing"],
[["The driver is early","Drivers raised one S80 benchmark 2.4 times. An uploader says the S180 was described as not optimized","The driver version, and a later run"],
["Its ray tracing hardware is slower","Speed Way leans on ray tracing","A ray tracing figure from the company, and a test without ray tracing"],
["Its two chips do not share the work well","The board shown at launch appears to carry two chips in one package","Any statement on how they split a frame"],
["Other parts of the chip hold it back","A small cache was one suspect on the S80","The cache size of the S180"]],"1fr 1.35fr 1.1fr","More than one can be true. Sources 2, 6, 9, 16 and 17. Table by this article."))
html=f"""<!doctype html><meta charset="utf-8"><style>body{{margin:0;background:{CREAM}}}
.f{{width:720px;box-sizing:border-box;padding:22px;background:{CREAM};color:{INK}}}
.f h1{{font:700 26px/1.25 {P};margin:0 0 20px;border-left:10px solid {TC};padding-left:14px}}
.note{{font:14px/1.45 Arial,Helvetica,sans-serif;color:{MUTE};margin:16px 0 0;border-top:2px solid {INK};padding-top:10px}}
.t{{display:grid;border-top:3px solid {INK};border-left:3px solid {INK}}}
.c{{border-right:3px solid {INK};border-bottom:3px solid {INK};padding:12px 11px;font:16.5px/1.42 Arial,Helvetica,sans-serif;background:#fff}}
.c.h{{background:{INK};color:{CREAM};font:700 15px/1.3 {P}}}.c.k{{background:{BLUSH};font:700 16px/1.35 {P};overflow-wrap:anywhere}}</style>"""+"".join(out)
open(os.path.join(D,"figures.html"),"w",encoding="utf-8").write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":720,"height":1000},device_scale_factor=2)
    pg.goto("file:///"+D.replace("\\","/")+"/figures.html"); pg.wait_for_timeout(400)
    for i in ["fig1","fig2","fig3","table1","table2","table3"]:
        pg.locator("#"+i).screenshot(path=os.path.join(OUT,i+".png")); print("rendered",i)
    b.close()
