"""Draws every chart and table of the article into figures.html, then saves each as ../images/<id>.png (2x).
Release counts come from steam_counts.json (made by count_releases.py). Playtime shares were read from Valve's public Steam Replay pages."""
import json,os
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,"..","images"); os.makedirs(OUT,exist_ok=True)
INK="#3d3929"; CREAM="#faf9f5"; TC="#d97757"; MUTE="#6b6652"; PALE="#e9e6da"; BLUSH="#f6d9ce"; GRID="#dedacb"
AGE=["#e0a185","#b5512f","#4f2010"]  # one hue, light to dark = new to old (ordinal check passed)
P="Poppins,Arial,Helvetica,sans-serif"; M="Consolas,'DejaVu Sans Mono',monospace"
def fig(i,title,body,note): return f'<section class="f" id="{i}"><h1>{title}</h1>{body}<p class="note">{note}</p></section>'
def T(x,y,s,size=17,fill=INK,weight=600,anchor="start",font=P): return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'
def R(x,y,w,h,fill="none",stroke="none",sw=0,extra=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'
def L(x1,y1,x2,y2,stroke=INK,sw=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"/>'
def svg(h,inner): return f'<svg viewBox="0 0 676 {h}" width="676" height="{h}">{inner}</svg>'
def table(i,title,head,rows,widths,note):
    h="".join(f'<div class="c h">{x}</div>' for x in head)
    b="".join(f'<div class="c{" k" if j==0 else ""}">{c}</div>' for r in rows for j,c in enumerate(r))
    return fig(i,title,f'<div class="t" style="grid-template-columns:{widths}">{h}{b}</div>',note)
C=json.load(open(os.path.join(D,"steam_counts.json")))["on_or_after"]
n=lambda a,b:C[a]-C[b]
Y=[2022,2023,2024,2025,2026]
REL={y:n(f"{y}-01-01",f"{y+1}-01-01") for y in Y}
NEW={2022:17,2023:9,2024:15,2025:14,2026:10}
MID={2023:52,2024:47,2025:44,2026:42}; OLD={2023:38,2024:37,2025:40,2026:46}
TOP={2022:12,2023:12,2024:16,2025:18,2026:11}   # first sold on Steam that year, among Valve's 100 most-played games
print(REL)
out=[]
cols=[20+i*131+56 for i in range(5)]
def panel(y0,h,title,vals,mx,fmt,ticks):
    g=T(0,y0-18,title,18,INK,700); base=y0+h
    for t in ticks: g+=L(0,base-h*t/mx,676,base-h*t/mx,GRID,1)
    for x,y in zip(cols,Y):
        v=vals[y]; bh=h*v/mx; g+=R(x-40,base-bh,80,bh,TC if y in(2023,2024) else INK)+T(x,base-bh-9,fmt(v),20,INK,700,"middle",M)
    return g+L(0,base,676,base,INK,3)
g=panel(44,170,"Games released on Steam",REL,36000,lambda v:f"{v:,}",[10000,20000,30000])
g+=panel(296,170,"Share of playtime spent on that year’s new games",NEW,19,lambda v:f"{v}%",[5,10,15])
for x,y in zip(cols,Y): g+=T(x,494,y,19,INK,700,"middle")
out.append(fig("fig1","Releases only went up. The share went down, up, and down.",svg(504,g),"Orange: 2023 and 2024, when releases rose both times and the share moved in opposite directions. Releases are my count of games listed in Steam’s store on January 1, 2027. Shares are Valve’s. Sources 1 and 9. Chart by this article."))

yy=[2023,2024,2025,2026]; g=""
names=["Released that year","1 to 7 years old","8 or more years old"]; x=0
for nme,c,w in zip(names,AGE,(215,200,0)): g+=R(x,2,20,20,c)+T(x+28,18,nme,16,INK,600); x+=w+15
for i,y in enumerate(yy):
    t=48+i*66; g+=T(0,t+31,y,20,INK,700); x=66; sc=(676-66)/100
    for v,c,tx in zip((NEW[y],MID[y],OLD[y]),AGE,(INK,"#ffffff","#ffffff")):
        w=v*sc; g+=R(x,t,w-3,46,c)+T(x+(w-3)/2,t+31,f"{v}%",20,tx,700,"middle",M); x+=w
out.append(fig("fig3","Share of Steam playtime by age of game",svg(308,g),"Valve’s figures for all Steam users, January 1 to December 14 of each year. They add up to 98% or 99%, and Valve doesn’t say why. 2022 is left out because its two older groups don’t match the later years. Source 1. Chart by this article."))

g="";base=232
for t in (5,10,15): g+=L(0,base-t*11,676,base-t*11,GRID,1)
for x,y in zip(cols,Y):
    h=TOP[y]*11
    if y==2026: g+=R(x-39,base-h-22,78,22,"none",INK,2,'stroke-dasharray="6 5"')+T(x,base-h-32,"11 to 13",20,INK,700,"middle",M)
    else: g+=T(x,base-h-10,TOP[y],20,INK,700,"middle",M)
    g+=R(x-40,base-h,80,h,TC if y==2026 else INK)+T(x,base+28,y,19,INK,700,"middle")
g+=L(0,base,676,base,INK,3)
out.append(fig("fig2","New games among Steam’s 100 most played",svg(268,g),"Games first sold on Steam that year, in Valve’s list of the 100 games with the most players. Dashed: two 2026 entries I couldn’t identify. The lists for 2022, 2023 and 2024 each have one entry with no date. Sources 10 and 16. Chart by this article."))

out.append(table("table1","What each number counts",["","Release count","Playtime share"],
[["The figure","36,144 games in 2026, up 71%","10% in 2026, down from 14%"],["Who counts","SteamDB, an independent tracker","Valve, in Steam Replay"],["Period","January 1 to December 31","January 1 to December 14"],
["What one unit is","One game, however many people play it","One hour, whichever game it is spent on"],["What it leaves out","Whether anyone played","Offline play, private games, and the total number of hours"]],"0.85fr 1.1fr 1.1fr","Sources 1 and 2. Table by this article."))
f=lambda v:f"{v:,}"
SDB={2022:"Not in the report",2023:"13,989",2024:"18,392",2025:"21,132",2026:"36,144"}
out.append(table("table2","The five years in numbers",["Year","Releases, SteamDB","Releases, my count","New games’ playtime share","New in the top 100"],
[[y,SDB[y],f(REL[y]),f"{NEW[y]}%",str(TOP[y]) if y<2026 else "11 to 13"] for y in Y],"0.6fr 1.15fr 1fr 1.15fr 1fr","My count is probably lower because Steam’s store no longer lists games that were removed, and may hide some adult games from visitors who aren’t signed in. Sources 1, 2, 9 and 10. Table by this article."))
out.append(table("table3","Five possible reasons for the fall",["Explanation","What fits","What is missing"],
[["Too many games, so good ones get buried","Releases rose and the share fell in both 2025 and 2026","Any measure of good games that were missed"],
["Fewer new games held a crowd","11 to 13 new games in the top 100, down from 18","Hours per game. The list counts people"],
["Older games keep their players","The oldest group rose from 40% to 46%","How much of that is games crossing the eight-year line"],
["GTA VI pulled people to consoles","It came out on November 19, and not on PC","Any count of Steam hours lost to it"],
["The counting rules","43% of 2026’s games came out after September, close to the cutoff","Valve’s rule for games that leave early access"]],"1fr 1.25fr 1.15fr","More than one can be true. Sources 1, 6, 9, 10 and 18. Table by this article."))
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
    pg.screenshot(path=os.environ.get("SHEET",os.path.join(OUT,"..","docs","sheet.png")),full_page=True); b.close()
