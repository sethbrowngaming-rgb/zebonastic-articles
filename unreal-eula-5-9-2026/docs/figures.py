"""Builds figures.html: every chart and table in the article is drawn here, then captured as PNG."""
import os
D=os.path.dirname(os.path.abspath(__file__))
INK="#3d3929"; CREAM="#faf9f5"; TC="#d97757"; MUTE="#6b6652"; PALE="#e9e6da"
P="Poppins,Helvetica,sans-serif"; M="'DejaVu Sans Mono',monospace"; L="Lora,Georgia,serif"

def fig(i,title,body,note):
    return f'<section class="f" id="{i}"><h1>{title}</h1>{body}<p class="note">{note}</p></section>'

def T(x,y,s,size=21,fill=INK,weight=600,anchor="start",font=P):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'
def R(x,y,w,h,fill="none",stroke=INK,sw=3,dash=""):
    d=f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'
def svg(h,inner): return f'<svg viewBox="0 0 676 {h}" width="676" height="{h}">{inner}</svg>'

# ---- figure 1: the two thresholds
def lane(y,name,who,counts,was,now,tag,changed):
    c=TC if changed else PALE
    s=R(1.5,y,673,262,fill="#fff")
    s+=R(1.5,y,673,52,fill=INK)+T(20,y+35,name,24,CREAM,700)
    s+=R(530,y+10,130,32,fill=c,stroke=c)+T(595,y+33,tag,18,INK,700,"middle",M)
    s+=T(20,y+88,who,20,INK,600)+T(20,y+118,counts,19,MUTE,400)
    s+=T(20,y+202,"BEFORE",15,MUTE,700,font=M)+T(20,y+240,was,40,INK,700)
    s+=T(262,y+236,"→",40,MUTE,700)
    s+=R(340,y+150,320,102,fill=c,stroke=c)+T(358,y+180,"NOW",15,INK,700,font=M)+T(358,y+232,now,44,INK,700)
    return s
f1=fig("fig1","Two thresholds. One moved.",svg(560,
    lane(2,"SEAT LICENSE","Per user, for work that owes no royalty","Counts: company gross revenue, last 12 months","$1 million","$10 million","CHANGED",True)
   +lane(292,"ROYALTY","5% above the line, on products that earn money","Counts: lifetime gross revenue of each product","$1 million","$1 million","SAME",False)),
   "Seats list at $1,850 per user per year (licensing page). Thresholds from both license versions.")

# ---- figure 2: royalty owed against lifetime revenue
X=lambda v:110+v/3e6*540
Y=lambda r:380-r/100000*320
g=""
for r in (0,25000,50000,75000,100000):
    g+=f'<line x1="110" x2="650" y1="{Y(r)}" y2="{Y(r)}" stroke="{PALE}" stroke-width="2"/>'+T(100,Y(r)+6,f"${r//1000}K" if r else "$0",17,MUTE,400,"end",M)
for v,l in ((0,"$0"),(1e6,"$1M"),(2e6,"$2M"),(3e6,"$3M")):
    g+=T(X(v),412,l,17,MUTE,400,"middle",M)
g+=f'<line x1="{X(1e6)}" x2="{X(1e6)}" y1="60" y2="380" stroke="{INK}" stroke-width="2" stroke-dasharray="6 6"/>'
g+=f'<polyline points="{X(0)},{Y(0)} {X(1e6)},{Y(0)} {X(3e6)},{Y(100000)}" fill="none" stroke="{INK}" stroke-width="7"/>'
for v,r,lab,dx,dy,a in ((1.5e6,25000,"$1.5M earned: $25,000",16,26,"start"),(3e6,100000,"$3M: $100,000",-16,-8,"end")):
    g+=f'<circle cx="{X(v)}" cy="{Y(r)}" r="9" fill="{TC}" stroke="{INK}" stroke-width="3"/>'+T(X(v)+dx,Y(r)+dy,lab,20,INK,700,a)
g+=T(X(.5e6),Y(0)-16,"nothing owed",20,MUTE,600,"middle")
g+=T(380,445,"Lifetime gross revenue of one product",19,INK,600,"middle")
g+=T(16,30,"Royalty owed, total",19,INK,600)
f2=fig("fig2","The royalty line did not move",svg(455,g),
   "Standard 5% rate, identical before and after. Assumes every quarter after the first $1M earns at least $10,000 and no Epic Games Store or Fab sales.")

# ---- figure 3: seat cost for ten users
X=lambda v:110+v/12e6*540
Y=lambda c:360-c/20000*260
g=R(X(1e6),Y(18500),X(10e6)-X(1e6),360-Y(18500),fill="#f6d9ce",stroke="#f6d9ce",sw=0)
for c,l in ((0,"$0"),(18500,"$18,500")):
    g+=f'<line x1="110" x2="650" y1="{Y(c)}" y2="{Y(c)}" stroke="{PALE}" stroke-width="2"/>'+T(100,Y(c)+6,l,17,MUTE,400,"end",M)
for v,l in ((0,"$0"),(1e6,"$1M"),(10e6,"$10M"),(12e6,"$12M")):
    g+=T(X(v),392,l,17,MUTE,400,"middle",M)
g+=f'<polyline points="{X(0)},{Y(0)} {X(1e6)},{Y(0)} {X(1e6)},{Y(18500)} {X(12e6)},{Y(18500)}" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="12 7"/>'
g+=f'<polyline points="{X(0)},{Y(0)+5} {X(10e6)},{Y(0)+5} {X(10e6)},{Y(18500)+5} {X(12e6)},{Y(18500)+5}" fill="none" stroke="{TC}" stroke-width="7"/>'
g+=T(X(5.5e6),215,"No longer owed:",24,INK,700,"middle")+T(X(5.5e6),250,"$18,500 a year",30,INK,700,"middle")
g+=f'<line x1="120" x2="168" y1="42" y2="42" stroke="{INK}" stroke-width="5" stroke-dasharray="12 7"/>'+T(178,49,"Before",19)
g+=f'<line x1="300" x2="348" y1="42" y2="42" stroke="{TC}" stroke-width="7"/>'+T(358,49,"From December 10",19)
g+=T(380,426,"Company gross revenue, last 12 months",19,INK,600,"middle")
f3=fig("fig3","Seat fees for a ten-person team",svg(435,g),
   "Ten users on royalty-free work that is not linear (for example, a private tool for one client). List price $1,850 per user per year. Games sold to the public never needed these seats.")

# ---- figure 4: the Port test
def box(x,y,w,h,lines,fill="#fff"):
    s=R(x,y,w,h,fill=fill)
    n=len(lines)
    for i,t in enumerate(lines): s+=T(x+w/2,y+h/2+7+(i-(n-1)/2)*26,t,20,INK,600,"middle")
    return s
g=T(2,24,"BEFORE: either of two tests",19,MUTE,700,font=M)
g+=box(2,42,250,130,["Same game","released on","another platform"])
g+=T(283,115,"OR",24,INK,700,"middle")
g+=R(316,42,358,130,dash="9 6")
g+=box(328,54,138,106,["Crossplay","or shared","multiplayer"])+T(495,115,"AND",22,TC,700,"middle")+box(524,54,138,106,["Similar","gameplay"])
g+=T(2,224,"NOW: any one of four",19,INK,700,font=M)
items=[(["Same game on","another platform"],"#fff"),(["Crossplay or","shared multiplayer"],"#fff"),(["Carries over","gameplay progress"],TC),(["Substantially","similar gameplay"],TC)]
pos=[(2,242),(364,242),(2,388),(364,388)]
for (ls,fl),(x,y) in zip(items,pos): g+=box(x,y,310,100,ls,fl)
g+=T(338,300,"OR",22,INK,700,"middle")+T(338,375,"OR",22,INK,700,"middle")+T(338,446,"OR",22,INK,700,"middle")
f4=fig("fig4","When is a second game a Port?",svg(492,g),
   "A Port counts as part of the first product, so it shares that product's one $1M royalty-free allowance. Wording shortened from the previous license and section 18 of the new one.")

def table(i,title,head,rows,note,widths):
    h="".join(f'<th style="width:{w}%">{c}</th>' for c,w in zip(head,widths))
    body=""
    for r,ch in rows:
        body+=f'<tr class="{"ch" if ch else ""}">'+"".join(f"<td>{c}</td>" for c in r)+"</tr>"
    return fig(i,title,f"<table><tr>{h}</tr>{body}</table>",note)

t1=table("table1","Before and from December 10",["Term","Before","From Dec 10"],[
 (["Seat threshold (company revenue, 12 months)","$1 million","$10 million"],1),
 (["Seats to make a game sold to the public","Not needed","Not needed"],0),
 (["Seats for video and image work only","Needed from $1 million","Not needed at any size"],1),
 (["Royalty rate","5%","5%"],0),
 (["Royalty-free revenue per product","First $1 million","First $1 million"],0),
 (["Slow quarters","Under $10,000 not counted","Under $10,000 not counted"],0),
 (["Sharing engine source","Other licensees; short snippets","Anyone, with the license attached"],1),
 (["What counts as a Port","Two tests","Four ways in"],1),
 (["AI agents","Not mentioned","Allowed; no seat of their own; you are responsible"],1)],
 "Shaded rows changed. Summary only; the license text governs.",[40,30,30])

t2=table("table2","Royalty revenue: what the text names",["Source of money","Before","From Dec 10"],[
 (["Sales, in-game purchases, DLC, subscriptions","Named","Named"],0),
 (["In-game ads and affiliate programs","Named","Named"],0),
 (["Pre-roll, mid-roll and other wrapper ads","Not named","Named"],1),
 (["Sponsorships, brand deals, product placement","Not named","Named"],1),
 (["Selling or licensing player data","Not named","Named"],1),
 (["Hardware made to work with the product","Not named","Named"],1),
 (["Catch-all: anything else attributable to the product","Yes","Yes"],0)],
 "“Not named” does not mean “not counted”: the older catch-all may already have reached these.",[52,24,24])

t3=table("table3","Four hypothetical cases",["Case","Seats","Royalty"],[
 (["<b>A.</b> Solo developer, one game on sale, $1.5M lifetime","None, before and now","$25,000, before and now"],0),
 (["<b>B.</b> Ten users, private work for one client, $4M company","$18,500 a year before; $0 now","None: royalty-free"],1),
 (["<b>C.</b> Trailer team at a $50M company, video only","Needed before; none now","None: royalty-free"],1),
 (["<b>D.</b> Similar sequel earns $800K after a first game passed $1M","None","$0 if separate; $40,000 if a Port (unresolved)"],1)],
 "Invented examples. A and D assume the 5% rate, $10,000 or more in each counted quarter, and no Epic Games Store or Fab sales.",[44,28,28])

t4=table("table4","What the record supports",["","Finding"],[
 (["<b>Know</b>","The seat line moved to $10M. The rate, the $1M allowance and the $10,000 quarter did not. Engine source can be shared. Revenue and Port wording changed."],0),
 (["<b>Think</b>","For someone who only sells games, seats and rate are unchanged in practice. The new wording deserves a closer read than the headline number."],0),
 (["<b>Don’t know</b>","How Epic applies “similar gameplay” to sequels. Why $10M. How many developers the change affects."],1)],
 "As of December 13, 2026.",[24,76])

css=f"""*{{box-sizing:border-box}}body{{margin:0;background:{CREAM};color:{INK}}}
.f{{width:720px;background:{CREAM};padding:22px;margin:0 0 30px}}
.f h1{{font:700 31px/1.2 {P};margin:0 0 18px;border-bottom:5px solid {INK};padding-bottom:12px}}
.note{{font:400 17px/1.45 Helvetica,Arial,sans-serif;color:{MUTE};margin:16px 0 0}}
svg{{display:block}}
table{{width:676px;border-collapse:collapse;table-layout:fixed;font:400 20px/1.35 {P};background:#fff}}
th{{background:{INK};color:{CREAM};text-align:left;padding:11px 10px;font:700 17px/1.3 {M};vertical-align:bottom;border:2px solid {INK}}}
td{{border:2px solid {INK};padding:12px 10px;vertical-align:top}}td:first-child{{font-weight:700}}
tr.ch td{{background:#f6d9ce}}"""
open(D+"/figures.html","w").write(f'<!doctype html><meta charset="utf-8"><style>{css}</style>'+f1+f2+f3+f4+t1+t2+t3+t4)
