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

# fig1: five sizes for one game
B=[("Xbox, before the fix","About 100. The studio’s figure",100,"~100",BLUSH,INK),
("Xbox, after the fix","Microsoft’s catalog. The studio says 18",19.2,"19.2",TC,INK),
("PC, Steam, on the drive","Steam’s record of the current build",75.0,"75.0",INK,INK),
("PC, Steam, download","The same build, compressed for delivery",25.3,"25.3","#fff",INK),
("PC, Microsoft Store","Microsoft’s catalog, package to download",24.8,"24.8","#fff",INK)]
g="";y=6
for k,(a,b2,v,s,f,tc) in enumerate(B):
    if k==2: g+=L(0,y+2,676,y+2,INK,2,"6 6"); y+=18
    g+=T(0,y+22,a,18,INK,700)+T(0,y+45,b2,14,MUTE,400)
    w=v*3.05; g+=R(290,y+2,w,46,f,INK,3)+T(290+w+10,y+34,s,22,INK,700,font=M); y+=72
out.append(fig("fig1","One game, five sizes, in gigabytes",svg(y,g),"1 GB = 1 billion bytes. In units of 1,024, the 19.2 is 17.9, which fits the studio’s 18. If its 100 is counted that way too, it is about 107 here. Store records read December 29, 2026. Sources 1, 4 and 5. Chart by this article."))

# fig2: how static batching copies a mesh
def crate(x,y,s,f): return R(x,y,s,s,f,INK,3)+L(x,y,x+s,y+s,INK,2)+L(x+s,y,x,y+s,INK,2)
g=T(0,22,"SHARED",17,MUTE,700,font=M)+T(0,50,"The crate’s shape is stored once.",17,INK,600)+T(0,74,"Six crates in the level point to it.",17,INK,400)
g+=T(370,22,"STATIC BATCHING",17,MUTE,700,font=M)+T(370,50,"The shape is copied for each crate,",17,INK,600)+T(370,74,"and the copies are saved as one mesh.",17,INK,400)
g+=L(338,0,338,350,INK,2,"6 6")
g+=T(0,112,"In the level",14,MUTE,600)+T(370,112,"In the level",14,MUTE,600)
for i in range(6):
    x=2+(i%6)*50; g+=crate(x,124,38,"#fff")+L(x+19,166,150,232,MUTE,2)
    X=370+(i%6)*50; g+=crate(X,124,38,"#fff")+L(X+19,166,X+19,232,MUTE,2)
g+=T(0,222,"In the file",14,MUTE,600)+crate(128,236,46,TC)
g+=R(364,230,304,58,BLUSH,INK,3)
for i in range(6): g+=crate(370+i*50,240,38,TC)
g+=T(151,322,"1 shape stored",20,INK,700,"middle")+T(516,322,"6 shapes stored",20,INK,700,"middle")
out.append(fig("fig2","What static batching does to a file",svg(340,g),"Simplified. Copies are placed in their final positions, so each one holds different numbers. Based on sources 9 and 10. Diagram by this article."))

# fig3: copy test
C=[("Stored once",0.48,0.21,"0.5","0.2"),("100 exact copies",48.0,0.22,"48.0","0.2"),("100 copies, each in its own position",48.0,22.93,"48.0","22.9")]
g=R(0,0,22,22,INK)+T(32,17,"Size as saved",16,INK,600)+R(190,0,22,22,TC)+T(222,17,"After strong compression (LZMA)",16,INK,600); y=44
for a,r,c,rs,cs in C:
    g+=T(0,y+16,a,18,INK,700); y+=28
    for v,s,f in((r,rs,INK),(c,cs,TC)):
        w=max(4,v*11.6); g+=R(2,y,w,32,f,INK,2)+T(w+14,y+24,s+" MB",19,INK,700,font=M); y+=38
    y+=20
out.append(fig("fig3","Compression removes exact copies, not moved ones",svg(y-14,g),"My test on one made-up mesh of 10,000 points, 48 bytes each. Not Warhounds data, and not made with Unity. Source 19. Chart by this article."))

out.append(table("table1","The studio’s statement, checked",["What it says","What I could check","Result"],
[["The new build is 18 GB","Microsoft’s catalog lists 19.2 billion bytes, or 17.9 GB in units of 1,024","Matches"],
["The old build was about 100 GB","The old package is no longer in the catalog","Studio’s word only"],
["A batching setting made the build bigger","Unity’s manual describes copying that would do this","Fits, not proven"],
["It also raised memory use","Unity’s manual warns of the same effect","Fits, not proven"],
["The Xbox build was much bigger than the PC version","True of all three PC figures. The gap is about 30 GB or closer to 80 GB, depending on which one","True, but unclear"],
["No content or graphics were cut","I did not compare the two builds","Not checked"]],"1.1fr 1.5fr .8fr","Sources 1, 4, 5, 9 and 10. Table by this article."))
out.append(table("table2","Three builds that carried copies",["Case","Before and after","What was copied","Who says so"],
[["Warhounds, Xbox","About 100 GB to 18 GB","Level geometry, if “batching” means static batching","The studio. The type of batching is my inference"],
["Helldivers 2, PC","About 154 GB to 23 GB","Game files, on purpose, to help hard drives","The studio, in two technical posts"],
["An unnamed Unity game, Windows","5.78 GB and 3.26 GB, built two ways","Combined meshes: 175 against 2","One developer on Unity’s forum. Not confirmed by Unity"]],"1fr 1.05fr 1.2fr 1.2fr","The third row compares two ways of building the same project, not an old and a new version. Sources 1 and 13 to 15. Table by this article."))
out.append(table("table3","Where the 82 GB could have gone",["Explanation","What fits","What is missing"],
[["Static batching copied the levels’ geometry","The studio blames batching. The mechanism is documented, and the scale is possible","Which kind of batching it was, and a breakdown of the old build"],
["A change in compression did part of it","The new Xbox build is smaller than the compressed PC downloads. The studio also mentions “optimizing the build configuration”","Any statement that compression changed"],
["The build tool misbehaved","A developer reported Unity making far more combined meshes in automated builds","Any sign that this studio builds that way"]],"1fr 1.35fr 1.1fr","More than one can be true. Sources 1, 4, 5, 9, 10 and 13. Table by this article."))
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
