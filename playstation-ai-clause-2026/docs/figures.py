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

# fig1: timeline
ev=[("MAR","The old policy is dated","It does not mention AI or machine learning","#fff"),
("AUG","The new policy is labeled Version 10","The label gives a month, not a start date","#fff"),
("SEP 29","Version 10 takes effect","The date is in Sony’s email and its Japanese notice",BLUSH),
("DEC 24","The first report I found of Sony’s email","86 days later. It mentions AI tools, not training",BLUSH),
("DEC 28","Kotaku and Gizmodo cover the AI wording","Gizmodo asks Sony for clarification. No answer in its report","#fff")]
g="";y=4
for k,(d,h,s,f) in enumerate(ev):
    g+=R(2,y,672,66,fill=f)+T(16,y+40,d,17,INK,700,font=M)+T(130,y+28,h,18,INK,700)+T(130,y+51,s,14.5,INK,400); y+=66
    if k<len(ev)-1: g+=L(60,y,60,y+11,INK,4); y+=11
out.append(fig("fig1","The clause in September, the email in December",svg(y+4,g),"All dates 2026. Sources 1, 2, 5 to 7, 18 and 19. Chart by this article."))

# fig2: the clause before and after
def chip(x,y,w,s,f,c=INK): return R(x,y,w,44,f,INK,3)+T(x+w/2,y+29,s,16,c,700,"middle")
g=T(2,20,"MARCH 2026",16,MUTE,700,font=M)+T(2,48,"Information may be used to improve services and develop new ones.",16,INK,400)+T(2,72,"The examples given:",16,INK,400)
g+=chip(2,86,180,"user interfaces","#fff")+chip(194,86,190,"game performance","#fff")
g+=L(0,152,676,152,INK,3)
g+=T(2,184,"VERSION 10",16,MUTE,700,font=M)+T(2,212,"Developing technologies is now a purpose too. The examples given:",16,INK,400)
g+=chip(2,226,180,"user interfaces","#fff")+chip(194,226,190,"game performance","#fff")+chip(396,226,190,"new technologies",BLUSH)
W10="including developing and training artificial intelligence and machine learning models".split(); assert len(W10)==10
for i,w in enumerate(W10):
    x=2+(i%5)*135; yy=292+(i//5)*82
    g+=R(x,yy,129,74,TC,INK,3)+T(x+9,yy+21,str(i+1),14,"#26231a",700,font=M)+T(x+64.5,yy+51,w,17,"#26231a",700,"middle")
out.append(fig("fig2","The ten words that name AI",svg(456,g),"The numbered words are quoted from the policy. The rest is paraphrased. Sources 1 and 2. Chart by this article."))

# fig3: unit chart of 12 policies
G=[("No mention of AI or","machine learning",["Activision","Nintendo","Take-Two","Valve (Steam)"],"#fff",INK),
("Mentioned, tied to a","purpose or type of data",["Discord","Epic Games","Riot Games","Roblox","Ubisoft"],INK,CREAM),
("Mentioned, with","neither beside it",["EA","Microsoft (Xbox)","PlayStation"],TC,"#26231a")]
g="";base=330;bw=208;bh=46
for k,(a,b2,names,f,tc) in enumerate(G):
    x=4+k*230
    for j,n in enumerate(names): g+=R(x,base-(j+1)*(bh+4),bw,bh,f,INK,3)+T(x+bw/2,base-(j+1)*(bh+4)+30,n,17,tc,700,"middle")
    g+=T(x+bw/2,base-len(names)*(bh+4)-14,str(len(names)),34,INK,700,"middle",M)
    g+=T(x+bw/2,base+28,a,16,INK,600,"middle")+T(x+bw/2,base+49,b2,16,INK,600,"middle")
g+=L(0,base+2,676,base+2,INK,4)
out.append(fig("fig3","Eight of 12 policies name AI or machine learning",svg(base+58,g),"One block per company. What each privacy policy says about developing or training AI or machine learning with user data, read December 28, 2026. Grouping is my reading; the reason for each is in the claim ledger. Sources 1 and 20 to 31. Chart by this article."))

out.append(table("table1","Other lines that got wider",["Subject","March 2026","Version 10"],
[["Gameplay video","Only video captured before a crash is listed","Recordings of on-screen gameplay are listed"],
["Actions in games","In games and apps published by Sony","In games, apps or websites"],
["Messages","What players enter into voice or text messaging","Messages sent and received, with their content"],
["Moderation","Data may be used to detect rule-breaking","It may also be used to improve the monitoring tools"]],"1fr 1.35fr 1.45fr","US policy, paraphrased. A longer list does not prove that Sony collects more than before. Sources 1 and 2. Table by this article."))
out.append(table("table2","The seven choices, and what Sony says about AI",["Choice in the policy","What it controls","AI training?"],
[["Purchase recommendations","Personalized store suggestions","Not mentioned"],
["Personalized ads","Ads on and off PlayStation","Not mentioned"],
["Device data","Limited or full data from the console","Not mentioned"],
["Communication","Marketing emails and notifications","Not mentioned"],
["Social information","Name, friends and activity shown to others","Not mentioned"],
["Shared content","Gameplay videos and similar posts","Not mentioned"],
["Voice data","Text transcripts used to improve Chat Transcription","Not mentioned"]],"1.1fr 1.6fr .8fr","Source 1. Names shortened. Table by this article."))
out.append(table("table3","How eight policies word it",["Company","What it is for","Which data","A setting for it"],
[["PlayStation","Not stated","Not stated","None listed"],
["EA","Not stated","Not stated","None listed"],
["Microsoft (Xbox)","Not stated beyond developing products","On a linked page","For Copilot chats, on a linked page"],
["Epic Games","Moderation, fraud, recommendations","Not stated","None beside it"],
["Riot Games","Checking voice and text chat","Voice and text chat","None beside it"],
["Ubisoft","Finding abuse and cheating","Chat, usernames, player creations","None beside it"],
["Roblox","Chat filters, product improvement","Chat, voice recordings, camera uploads","Consent for voice recordings in some regions"],
["Discord","Making Discord safer and better","How people use the service","Yes"]],"1fr 1.25fr 1.2fr 1.15fr","Wording about AI or machine learning only. Other privacy settings are not shown. Sources 1 and 20 to 27, read December 28, 2026. Table by this article."))
out.append(table("table4","Three explanations for the clause",["Explanation","What fits","What does not settle it"],
[["It catches up with tools already in use","Sony described AI in payments, fraud checks and the store before September","The wording is wider than any of those uses"],
["It makes room for something new","It adds new technologies as a purpose","No product or model is named"],
["It is a tidy-up","The US and UK pages now share one main text","The new text also adds a purpose"]],"1fr 1.3fr 1.2fr","More than one can be true. Sources 1, 2, 4, 6 and 10 to 14. Table by this article."))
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
