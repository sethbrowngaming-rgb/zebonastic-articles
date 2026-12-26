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

# fig1: lanes by target, UTC
X0,X1=12,664; t0,t1=DT(2026,12,20,18),DT(2026,12,22,12)
def X(d,h,m): return X0+(X1-X0)*((DT(2026,12,d,h,m)-t0)/(t1-t0))
def enter(x,y): return f'<circle cx="{x:.1f}" cy="{y}" r="9" fill="{INK}"/>'
def swap(x,y): return f'<rect x="{x-9:.1f}" y="{y-9}" width="18" height="18" fill="{TC}" stroke="{INK}" stroke-width="2"/>'
def taken(x,y): return f'<circle cx="{x:.1f}" cy="{y}" r="8" fill="#fff" stroke="{INK}" stroke-width="4"/>'
lanes=[("SoftDeluxe staff app",[(taken,20,20,38,"20:38")]),("MemuPlay",[(taken,20,21,55,"21:55")]),
("MyRealGames",[(enter,20,23,46,"23:46"),(swap,21,13,56,"13:56"),(swap,21,21,37,"21:37")]),
("Windows10Download",[(swap,21,13,56,"13:56")]),
("Vimm’s Lair",[(enter,21,19,19,"19:19"),(swap,21,20,15,"20:15"),(swap,22,1,50,"01:50")]),
("Ziperto",[(enter,21,19,56,"19:56"),(swap,21,20,12,"20:12")]),
("ETS2World",[(swap,22,0,35,"00:35")])]
LH=62; top=44; H=top+LH*len(lanes)
g=""
for d,h,lab in [(20,18,"Dec 20"),(21,0,"Dec 21"),(21,12,"noon"),(22,0,"Dec 22"),(22,12,"noon")]:
    x=X(d,h,0); g+=L(x,28,x,H,PALE,3)+T(x,18,lab,14,MUTE,700,"start" if h==18 else "end" if (d,h)==(22,12) else "middle",M)
for k,(n,ev) in enumerate(lanes):
    y=top+LH*k; cy=y+38
    g+=L(X0,y+LH-3,X1,y+LH-3,INK,1.5)
    first=X(*ev[0][1:4]); left=first>330
    g+=T(X0+2 if left else X1-2,y+17,n,16.5,INK,700,"start" if left else "end")
    xs=[X(*e[1:4]) for e in ev]
    if len(ev)>1: g+=L(xs[0],cy,xs[-1],cy,INK,4)
    for j,(f,*w,lab) in enumerate(ev): g+=f(xs[j],cy)
    if len(ev)>1 and xs[1]-xs[0]<40:
        g+=T(xs[0]-15,cy+6,lab0:=ev[0][4],15,INK,700,"end",M)+T(xs[1]+15,cy+6 if len(ev)==2 else cy-14,ev[1][4],15,INK,700,"start",M)
        for j in range(2,len(ev)): g+=T(xs[j]+15,cy+6,ev[j][4],15,INK,700,"start",M)
    else:
        for j,e in enumerate(ev): g+=T(xs[j]+15,cy+6 if j==len(ev)-1 else cy-13,e[4],15,INK,700,"start",M)
y=H+24
g+=enter(20,y)+T(36,y+5,"Control gained",14.5,INK,400)+swap(180,y)+T(196,y+5,"Downloads or pages changed",14.5,INK,400)+taken(430,y)+T(446,y+5,"Account data copied",14.5,INK,400)
out.append(fig("fig1","Seven targets in the log, about 38 hours",svg(y+16,g),"Times in UTC, from Censys’s timeline (source 1). The Dec 21 and Dec 22 lines mark midnight. Main entries only. A site with no black marker has no entry time in the published timeline. Chart by this article."))

# fig2: Vimm's Lair in Central time
ev=[("DEC 21, 1:19 PM","Attacker gains database control","Through a flaw in the site’s admin code",BLUSH),
("DEC 21, 2:15 PM","59 game archives replaced","The first malware on the site",BLUSH),
("DEC 21, 4:41 PM","Site removes the upload feature","Download servers cut off. Database still open","#fff"),
("DEC 21, 7:50 PM","Script added to all 129,444 game pages","The attacker is back, through the database",BLUSH),
("DEC 21, 9:07 PM","Malware carries the game’s title","With a .zip name instead of .exe",BLUSH),
("DEC 22, 2:51 AM","Attacker’s repair program is failing","It had been undoing the site’s fixes","#fff")]
g="";y=4
for k,(d,h,s,f) in enumerate(ev):
    g+=R(2,y,672,72,fill=f)+T(16,y+42,d,15,INK,700,font=M)+T(170,y+31,h,18,INK,700)+T(170,y+55,s,14.5,INK,400); y+=72
    if k<len(ev)-1: g+=L(75,y,75,y+12,INK,4); y+=12
g+=R(3,y+14,18,18,fill=BLUSH,sw=2)+T(30,y+28,"Attacker gains ground",14.5,INK,400)+R(203,y+14,18,18,fill="#fff",sw=2)+T(230,y+28,"Attacker loses ground",14.5,INK,400)
out.append(fig("fig3","Vimm’s Lair: one door closed, one still open",svg(y+38,g),"US Central time, converted from the UTC times in source 1. Chart by this article."))

# fig3: age of the two catalogued flaws
rows=[("Plugin flaw used on MemuPlay","Published March 7, 2022. Used December 20, 2026",1749),("WP Rocket flaw used on Ziperto","Fixed November 19, 2026. Used December 21, 2026",32)]
g="";y=4;w=520
for n,s,v in rows:
    bw=max(w*v/1749,2)
    g+=T(2,y+16,n,17.5,INK,700)+T(2,y+38,s,14.5,MUTE,400)+f'<rect x="2" y="{y+50}" width="{bw:.1f}" height="40" fill="{TC if v>1000 else INK}"/>'+T(2+bw+12,y+77,f"{v:,} days",19,INK,700,font=M); y+=116
g+="".join(L(2,4+116*k+46,2,4+116*k+94,INK,3) for k in range(len(rows)))
out.append(fig("fig2","Both catalogued flaws were already public",svg(y-14,g),"Days from publication (MemuPlay) or from the fix (Ziperto) to the first use in Censys’s log. Sources 1, 8 and 10. Day counts by this article."))

out.append(table("table1","What the attacker’s files record",["Target","Way in","What was changed or taken"],
[["Vimm’s Lair","Database flaw in admin code","Script on all 129,444 game pages; 59 game archives replaced"],
["MyRealGames","A way around the permission check in the admin area","508 game programs replaced"],
["Ziperto","Known flaw in the WP Rocket plugin","Links in 18,792 posts changed"],
["Windows10Download","Listing form open without sign-in","13,442 listings changed"],
["ETS2World","Content injected through the WP Rocket cache","Injection run across 89,651 posts"],
["MemuPlay","Plugin flaw published in 2022","6,933-user table copied"],
["SoftDeluxe staff app","Database flaw, weak admin password","275 accounts copied"]],"1.02fr 1.2fr 1.3fr","Source 1. Pages, posts and files are different units, so the rows should not be added up or ranked. None of them counts victims. Table by this article."))
out.append(table("table2","Who gets the credit in Censys’s wording",["Credited to","What for"],
[["The operator","Setting the goal: make download links serve the operator’s installer"],
["The operator","Adding game-archive sites, including Vimm’s Lair and Ziperto"],
["The operator","Short instructions in Russian, five of them published"],
["The agent","Finding a way into each site"],
["The agent","Placing control scripts and changing records, pages or files"],
["The agent","Scanning other targets and signing up for ordinary accounts"],
["Unclear","Hidden access on Vimm’s Lair: credited to the operator, but the report also uses that word for work done through the agent"],
["Unclear","Attack scripts for each target: no author named"],
["Not stated","Which AI model ran the agent, and how often the person stepped in"]],".7fr 2.4fr","Source 1. Sorted by this article."))
out.append(table("table3","How much each record says about the split",["Case","People","AI","Limits of the record"],
[["Vimm’s Lair and others, 2026","Set the goal, gave short orders","Found ways in, changed downloads","No share of work published. One company’s report"],
["Spying campaign, 2025","About 4 to 6 decision points per campaign","80 to 90% of the work","Reported by the AI’s own maker. AI sometimes overstated results"],
["University network study, 2025","Researchers ran an authorized test","One agent beat 9 of 10 professionals","Not a crime. More false alarms from AI"],
["Fractureiser, 2023","Uploaded infected Minecraft mods","None mentioned","The person or people behind it are not named"]],"1.05fr 1.05fr 1.05fr 1.2fr","Sources 1, 11, 12, 13 and 14. Table by this article."))
out.append(table("table4","Where the record stands",["Level","Statement"],
[["We know","Downloads on five sites were swapped for malware (Censys; confirmed by the owner for Vimm’s Lair)"],
["We know","A person set the goal, and an AI agent carried out attacks (Censys)"],
["We know","Both catalogued flaws were public before they were used"],
["We think","The agent added range and pace, not a new kind of attack (interpretation)"],
["We don’t know","Which AI model it was, how much it did, or what it got wrong"],
["We don’t know","How many people ran the malware"]],".8fr 2.6fr","Table by this article."))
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
    for i in ["fig1","fig2","fig3","table1","table2","table3","table4"]:
        pg.locator("#"+i).screenshot(path=os.path.join(OUT,i+".png")); print("rendered",i)
    b.close()
