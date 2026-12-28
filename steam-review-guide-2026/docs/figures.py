"""Draws every chart and table of the article into figures.html, then saves each as ../images/<id>.png (2x)."""
import os
from datetime import datetime as DT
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

# fig1: earliest public Valve text for each of the 15 reported rules
X0,X1=318,655; Y0,Y1=2016,2027
def X(v): return X0+(X1-X0)*(v-Y0)/(Y1-Y0)
G=[("Already in print",INK,[("Starts properly on listed systems",2016.12,"Feb 2016"),("Five screenshots showing gameplay",2020.73,"by Sep 2020"),("Features shown are in the build, or labeled",2020.73,"by Sep 2020"),("No encrypted game files (advice)",2020.73,"by Sep 2020"),("No outside links in descriptions",2020.73,"by Sep 2020"),("No in-app purchases in playtests",2020.84,"Nov 2020"),("Third-party accounts disclosed",2024.83,"Oct 2024")]),
("Older text on a related point",MUTE,[("Nothing outside Steam needed to launch",2020.73,"by Sep 2020"),("No single program file of 2 GB or more",2022.63,"Aug 2022")]),
("Announced by Valve on November 3, 2026",TC,[("Five minutes of play through Steam",2026.84,"Nov 3, 2026"),("Shared components declared (DirectX etc.)",2026.84,"Nov 3, 2026")]),
("No text found before the guide",TC,[("No separate installer in the game’s place",2026.89,"Nov 20, 2026"),("No scores, awards or prices in the text",2026.89,"Nov 20, 2026"),("No in-app purchases in demos",2026.89,"Nov 20, 2026"),("In-game exit, no frequent crashes",2026.89,"Nov 20, 2026")])]
g="";y=30;RH=30;mk=""
for t,c,rows in G:
    mk+=R(0,y,676,28,PALE,"none",0)+T(8,y+20,f"{t} ({len(rows)})",15.5,INK,700); y+=36
    for n,v,lab in rows:
        cy=y+RH/2; x=X(v)
        mk+=T(8,cy+5,n,14.5,INK,400)
        if v<2026: mk+=L(x,cy,X(2026.98),cy,c,5)
        mk+=(R(x-7,cy-7,14,14,c,INK,2) if c!=MUTE else R(x-7,cy-7,14,14,"#fff",MUTE,4))
        if v>=2026: mk+=T(x-14,cy+5,lab,13.5,INK,700,"end",M)
        elif v>2022: mk+=T(x-14,cy+5,lab,13.5,INK,700,"end",M)
        else: mk+=T(X(2026.98)+8,cy+5,"",13,INK)+T(x+12,cy-6,lab,12.5,INK,700,"start",M)
        y+=RH
    y+=10
H=y
for yr in (2016,2018,2020,2022,2024,2026): g+=L(X(yr),24,X(yr),H-8,PALE,2)+T(X(yr),16,str(yr),13.5,MUTE,700,"middle",M)
out.append(fig("fig3","Nine of 15 reported rules have older Valve text",svg(H,g+mk),"Earliest public Valve text I found for each rule. “By Sep 2020” means the text was already there when the public tracker’s record begins. The guide appeared on November 20, 2026. Sources 1 to 4 and 7 to 14; one row per rule in the claim ledger. Chart by this article."))

# fig2: page length
rows=[("Sep 2020",655,MUTE),("Jan 2024",782,MUTE),("Nov 19, 2026",797,MUTE),("Nov 20, 2026",4502,TC),("Dec 4, 2026",4617,TC)]
g="";y=2;w=430
for n,v,c in rows:
    bw=w*v/4617; g+=T(136,y+29,n,16,INK,700,"end")+R(150,y+4,round(bw,1),38,c,"none",0)+T(150+bw+10,y+30,f"{v:,}",18,INK,700,font=M); y+=54
g+=L(150,0,150,y-6,INK,3)
out.append(fig("fig2","In one day, the page grew more than fivefold",svg(y-4,g),"Words on Valve’s Review Process page in the public tracker’s copies (source 3). Bars are single dates, not evenly spaced. Counts and chart by this article."))

# fig3: timeline
ev=[("NOV 3","Valve announces new checklist items","Five minutes of play, shared components. A guide is “coming soon”",BLUSH),
("NOV 20","The long guide replaces the short page","Recorded by the public tracker. I found no announcement","#fff"),
("NOV 30","Valve cancels the February Next Fest","Review delays are among the reasons it gives",BLUSH),
("DEC 4","Three lines are added to the guide","Launch files, one large program file, encryption","#fff"),
("DEC 7–9","News sites report tighter rules","Their headlines say Valve “tightens” review and “bans” installers","#fff"),
("DEC 18","Valve reports progress on review times","One sentence in a post about third-party events",BLUSH)]
g="";y=4
for k,(d,h,s,f) in enumerate(ev):
    g+=R(2,y,672,66,fill=f)+T(16,y+40,d,17,INK,700,font=M)+T(130,y+28,h,18,INK,700)+T(130,y+51,s,14.5,INK,400); y+=66
    if k<len(ev)-1: g+=L(60,y,60,y+11,INK,4); y+=11
g+=R(3,y+14,18,18,fill=BLUSH,sw=2)+T(30,y+28,"Valve posted about it",14.5,INK,400)+R(233,y+14,18,18,fill="#fff",sw=2)+T(260,y+28,"No Valve post found",14.5,INK,400)
out.append(fig("fig1","The checklist got a post. The guide did not",svg(y+38,g),"All dates 2026. Tracker dates are when a change was recorded, not when Valve made it. Sources 3 to 6, 19 and 20. Chart by this article."))

out.append(table("table1","The four rules with no earlier public text",["Rule","What the guide says","What stays unsettled"],
[["No separate installer","A third-party installer should not open in place of the game","It sits in a tips box. Another Valve page still explains install scripts for unusual installers"],
["No scores, awards or prices in the main text","Scores and awards go in their own fields. Prices are handled elsewhere","An awards field existed by August 2024. I found no earlier ban"],
["No in-app purchases in demos","Players expect playtests and demos to be free","The playtest half dates to 2020. Valve already called demos free"],
["In-game exit, no frequent crashes","Players can quit from a menu. The game cannot crash at launch or crash often","“Often” is not defined. Starting properly has been checked since 2016"]],"1fr 1.35fr 1.45fr","Sources 1, 9, 11, 12 and 15. Wording shortened. Table by this article."))
out.append(table("table2","Where Valve’s own pages do not match",["Subject","The review guide","Another live Valve page"],
[["Concept art and cinematic stills","Fine, if tagged as what they are","Screenshots should show only gameplay (Graphical Assets)"],
["All-ages screenshots","At least five","At least four (Graphical Assets)"],
["Gameplay trailer","At least one is required","Leading with gameplay is highly recommended (Trailers)"],
["Review time","No usual time given","3 to 5 business days (Release Process)"]],"1fr 1.2fr 1.5fr","Sources 1, 16, 17 and 18, read December 27, 2026. Table by this article."))
out.append(table("table3","Where the record stands",["Level","Statement"],
[["We know","The page grew from 797 to 4,502 words between November 19 and 20"],
["We know","Valve announced a stricter checklist on November 3"],
["We know","9 of 15 reported rules have a public trace before November 2026"],
["We think","The guide mostly writes down an older bar (interpretation)"],
["We don’t know","Whether reviewers now refuse more games, or for new reasons"],
["We don’t know","Why Valve added the three lines on December 4"]],".8fr 2.6fr","Table by this article."))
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
