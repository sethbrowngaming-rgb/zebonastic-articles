"""Draws every chart and table of the article into figures.html, then saves each as ../images/<id>.png (2x)."""
import os
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,"..","images"); os.makedirs(OUT,exist_ok=True)
INK="#3d3929"; CREAM="#faf9f5"; TC="#d97757"; MUTE="#6b6652"; PALE="#e9e6da"; BLUSH="#f6d9ce"
P="Poppins,Arial,Helvetica,sans-serif"; M="Consolas,'DejaVu Sans Mono',monospace"
def fig(i,title,body,note): return f'<section class="f" id="{i}"><h1>{title}</h1>{body}<p class="note">{note}</p></section>'
def T(x,y,s,size=17,fill=INK,weight=600,anchor="start",font=P): return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'
def R(x,y,w,h,fill="none",stroke=INK,sw=3): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def L(x1,y1,x2,y2,stroke=INK,sw=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"/>'
def svg(h,inner): return f'<svg viewBox="0 0 676 {h}" width="676" height="{h}">{inner}</svg>'
def table(i,title,head,rows,widths,note):
    h="".join(f'<div class="c h">{x}</div>' for x in head)
    b="".join(f'<div class="c{" k" if j==0 else ""}">{c}</div>' for r in rows for j,c in enumerate(r))
    return fig(i,title,f'<div class="t" style="grid-template-columns:{widths}">{h}{b}</div>',note)
out=[]

# fig1 timeline
ev=[("NOV 2021","Voice chat opens to users 13 and up","ID check required. The FTC says parents were not told","#fff"),
("NOV 2024","Direct messages limited for under-13s","Parent tools are redesigned at the same time","#fff"),
("JAN 2026","Age check needed to use chat","Under-9s also need a parent’s consent","#fff"),
("JUN 2026","Some parent controls reach ages 13 to 15","Before this they covered under-13s only","#fff"),
("AUG 2026","A “Delete Account” button appears","“Approximately August,” says the complaint","#fff"),
("DEC 21, 2026","FTC, Utah and Pennsylvania sue","Announced the next day. Nothing is decided",TC),
("DEC 23, 2026","Texas announces a $75M settlement","No admission. A judge must still sign it","#fff")]
g="";y=4
for k,(d,h,s,f) in enumerate(ev):
    g+=R(2,y,672,72,fill=f)+T(16,y+42,d,15,INK,700,font=M)+T(150,y+31,h,18,INK,700)+T(150,y+55,s,14.5,INK,400); y+=72
    if k<len(ev)-1: g+=L(75,y,75,y+12,INK,4); y+=12
out.append(fig("fig1","The design kept changing before the lawsuit",svg(y+4,g),"Sources 1, 2, 5, 12 and 13 in the article. Chart by this article."))

# fig2 redactions by section
S=[("Safety enforcement",33,39),("Chat features",39,60),("Text filters",11,20),("Parental controls",12,27),("Children’s data",4,11),
("Injury",2,13),("What happened despite claims",1,8),("Directed to children",1,9),("Background",1,18),("Safety claims in marketing",0,33),("Case summary, law, parties",0,26),("Account deletion",0,17)]
assert sum(a for _,a,_ in S)==104 and sum(b for *_,b in S)==281
g="";y=6;x0=252;w=330
for n,a,b in S:
    g+=T(242,y+19,n,15.5,INK,600,"end")+f'<rect x="{x0}" y="{y}" width="{w}" height="26" fill="{PALE}"/>'
    if a: g+=f'<rect x="{x0}" y="{y}" width="{w*a/b:.1f}" height="26" fill="{INK}"/>'
    g+=T(x0+w+12,y+19,f"{a} of {b}",16,INK,700,font=M); y+=36
g+=L(x0,0,x0,y-6,INK,3)
g+=f'<rect x="{x0}" y="{y+8}" width="18" height="18" fill="{INK}"/>'+T(x0+26,y+22,"Fully blacked out",14.5,INK,400)+f'<rect x="{x0+168}" y="{y+8}" width="18" height="18" fill="{PALE}"/>'+T(x0+194,y+22,"Some words readable",14.5,INK,400)
out.append(fig("fig2","The safety enforcement section is mostly black",svg(y+34,g),"Share of numbered paragraphs with no readable words, by section of the public complaint: 104 of 281 in all. Section names shortened. Counted by this article from source 2."))

# fig3 counts
def box(x,y,w,h,num,lab,items,fill,ink):
    s=R(x,y,w,h,fill=fill)+T(x+16,y+62,num,60,ink,700)+T(x+16,y+92,lab,17,ink,700)
    for k,t in enumerate(items): s+=T(x+16,y+122+k*23,t,14.5,ink,400)
    return s
g=box(2,4,216,330,"4","How it was built",["Chat on by default (FTC)","Weak parent safeguards","(FTC)","Unconscionable acts","(Utah)","Unfair practices","(Pennsylvania)"],TC,INK)
g+=box(230,4,216,330,"9","What was said",["Safety claims","Chat limits","Parental controls","Filters","Enforcement","Privacy-rule claim","Privacy seal","Utah deception","Pennsylvania deception"],"#fff",INK)
g+=box(458,4,216,330,"1","What was collected",["Children’s Online","Privacy Protection Rule"],"#fff",INK)
out.append(fig("fig3","Fourteen counts, three kinds of claim",svg(340,g),"Sorted by this article from the titles of the counts in source 2. All are allegations."))

# fig4 in and out
IN=["Birth date","Username","Password"]
EX=["Log in to the child’s account","Open a setting that only deactivates","Find the help page","Open the “Contact Us” form","Enter the matching recovery email","Type in a six-digit email code","Pick menu option 18 or 19","Describe the issue","Pass a human check","Reply to an email with details","Show a government ID and a selfie"]
g=T(2,22,"TO JOIN",17,INK,700,font=M)+T(290,22,"FOR A PARENT TO DELETE, BEFORE AUG 2026",15.5,INK,700,font=M)
for k,s in enumerate(IN): g+=R(2,36+k*42,250,36,fill="#fff")+T(14,60+k*42,s,16.5,INK,600)
for k,s in enumerate(EX): g+=R(290,36+k*42,384,36,fill=BLUSH if k<len(EX)-1 else TC)+T(302,60+k*42,str(k+1),16,INK,700,font=M)+T(334,60+k*42,s,16.5,INK,600)
out.append(fig("fig4","Three fields to get in, a long path to get out",svg(36+len(EX)*42+2,g),"The process as the FTC alleges it for an under-13 account; split into steps by this article. Roblox added a delete button in about August 2026. Source 2, paragraphs 29 and 213 to 229."))

out.append(table("table1","What an Iowa judge kept, beside the FTC’s case",["Design or conduct","Iowa ruling, May 2026","Where it sits in the FTC case"],
[["Adult-child chat on by default","Goes forward","FTC Count I, unfair design"],
["Parental controls","Goes forward","FTC Count II, unfair design"],
["Age verification","Goes forward","No count of its own"],
["Specific safety promises","Goes forward","FTC Counts IV to VII, deception"],
["General claims of being safe","Not enough on their own","FTC Count III, deception"],
["Filters being bypassed in chat","Dismissed","FTC Count VI, as deception. Utah and Pennsylvania also list filters as conduct"],
["Too little moderation","Dismissed","FTC Count VII, as deception about enforcement"]],"1.05fr .8fr 1.25fr","Sources 2 and 7. A state trial court’s early ruling does not bind the federal court in Utah. Table by this article."))
out.append(table("table2","What the Texas deal covers, and what it leaves open",["Issue","The FTC alleges","The Texas settlement"],
[["Age checks","Some games’ own chat worked without one as recently as mid-2026","Required for every user before chat"],
["Adults and children","Open by default until November 2024","No adult chat with under-16s unless they are Trusted Friends; linked parents excepted"],
["Filters","Not applied everywhere","Filter chat by default and test how well it works"],
["Controls for ages 13 to 15","None until June 2026, limited now","All parental controls available by April 1, 2027"],
["Parent consent to join","Not asked for","No such term found"],
["Deleting a child’s account","Hard until about August 2026","No such term found"]],"1fr 1.15fr 1.3fr","Sources 2 and 5. The settlement’s chat definition does not say whether it covers chat that developers build themselves. Table by this article."))
out.append(table("table3","Where the record stands",["Level","Statement"],
[["We know","Roblox changed its chat defaults in 2024 and required age checks in 2026"],
["We know","The FTC pleads defaults and parent tools as unfair design, and filters as deception"],
["We think","Readers can judge how the product worked far better than what Roblox knew, because of where the black bars fall (interpretation)"],
["We don’t know","What the 104 blacked-out paragraphs say, or why each was sealed"],
["We don’t know","Whether a contested court will call a default setting unfair"]],".8fr 2.6fr","Table by this article."))
html=f"""<!doctype html><meta charset="utf-8"><style>body{{margin:0;background:{CREAM}}}
.f{{width:720px;box-sizing:border-box;padding:22px;background:{CREAM};color:{INK}}}
.f h1{{font:700 26px/1.25 {P};margin:0 0 20px;border-left:10px solid {TC};padding-left:14px}}
.note{{font:14px/1.45 Arial,Helvetica,sans-serif;color:{MUTE};margin:16px 0 0;border-top:2px solid {INK};padding-top:10px}}
.t{{display:grid;border-top:3px solid {INK};border-left:3px solid {INK}}}
.c{{border-right:3px solid {INK};border-bottom:3px solid {INK};padding:12px 11px;font:16.5px/1.42 Arial,Helvetica,sans-serif;background:#fff}}
.c.h{{background:{INK};color:{CREAM};font:700 15px/1.3 {P}}}.c.k{{background:{BLUSH};font:700 16px/1.35 {P}}}</style>"""+"".join(out)
open(os.path.join(D,"figures.html"),"w",encoding="utf-8").write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":720,"height":1000},device_scale_factor=2)
    pg.goto("file:///"+D.replace("\\","/")+"/figures.html"); pg.wait_for_timeout(400)
    for i in ["fig1","fig2","fig3","fig4","table1","table2","table3"]:
        pg.locator("#"+i).screenshot(path=os.path.join(OUT,i+".png")); print("rendered",i)
    b.close()
