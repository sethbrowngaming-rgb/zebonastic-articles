import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch, Patch
from matplotlib.lines import Line2D
import glob, datetime as dt
for f in glob.glob("/usr/share/fonts/truetype/google-fonts/ofl/dmsans/*.ttf"): fm.fontManager.addfont(f)
plt.rcParams["font.family"]="DM Sans"
SURF="#fcfcfb"; INK="#0b0b0b"; SEC="#52514e"; BLUE="#2a78d6"; ORG="#eb6834"; GREY="#b9b8b2"; BLK="#0b0b0b"
OUT="/home/claude/zebonastic-articles/xbox-dev-overhaul-2026/images/"
print("Oct 7 -> Dec 2:",(dt.date(2026,12,2)-dt.date(2026,10,7)).days,"days; Oct 7 -> Dec 4:",(dt.date(2026,12,4)-dt.date(2026,10,7)).days)

# Fig 1: before/after path
cols=["Registration","Concept review","Agreements","Devkit hardware","Checks before release"]
before=["Register for a\nprogram such as\nID@Xbox","Concept submitted\nand approved before\nconsole publishing","Publishing agreement,\nif required","Request dedicated\ndevkits through\nID@Xbox (reported)","Certification"]
after=["Join ID@Xbox","REMOVED","Not stated\nin the post","Activate a retail\nconsole as a devkit\n(ID@Xbox members)","Identity, legal, safety\nand release certification\nchecks remain"]
fills_b=["#ffffff"]*5
fills_a=["#ffffff",ORG,GREY,BLUE,"#ffffff"]
txt_a=[INK,INK,INK,"#ffffff",INK]
fig,ax=plt.subplots(figsize=(10.4,5.6),dpi=200,facecolor=SURF); ax.set_facecolor(SURF); ax.set_xlim(0,10.4); ax.set_ylim(0,5.6); ax.axis("off")
w=1.68; gap=0.1; x0=0.95
ax.text(0.02,5.42,"Getting a game onto Xbox: before and after December 2, 2026",fontsize=12.5,fontweight="bold",color=INK,va="center")
ax.text(0.02,5.14,"Colors show how each step changed according to the post. Grey means the post does not say.",fontsize=8,color=SEC,va="center")
for i,c in enumerate(cols):
    x=x0+i*(w+gap)
    ax.text(x+w/2,4.7,c.upper(),ha="center",va="center",fontsize=7.6,color=SEC,fontweight="bold")
for row,(lab,vals,fills,tcs,y) in enumerate([("BEFORE\n(Xbox docs,\npress)",before,fills_b,[INK]*5,2.95),("AFTER\n(Dec 2\npost)",after,fills_a,txt_a,1.05)]):
    ax.text(0.45,y+0.65,lab,ha="center",va="center",fontsize=8.6,fontweight="bold",color=INK)
    for i,v in enumerate(vals):
        x=x0+i*(w+gap)
        ax.add_patch(FancyBboxPatch((x,y),w,1.3,boxstyle="square,pad=0",facecolor=fills[i],edgecolor=INK,linewidth=1.8))
        ax.text(x+w/2,y+0.65,v,ha="center",va="center",fontsize=8.2,color=tcs[i],fontweight="bold" if v=="REMOVED" else "normal",linespacing=1.2)
for i in range(4):
    for y in (2.95,1.05):
        x=x0+(i+1)*(w+gap)-gap
        ax.annotate("",xy=(x+gap-0.01,y+0.65),xytext=(x-0.0,y+0.65),arrowprops=dict(arrowstyle="->",color=SEC,lw=1))
ax.legend(handles=[Patch(facecolor=ORG,edgecolor=INK,label="Removed"),Patch(facecolor=BLUE,edgecolor=INK,label="New option"),Patch(facecolor=GREY,edgecolor=INK,label="Not stated in the post"),Patch(facecolor="#fff",edgecolor=INK,label="Remains or equivalent")],loc="lower center",ncol=4,fontsize=7.8,frameon=False,bbox_to_anchor=(0.52,-0.01))
fig.subplots_adjust(left=0.01,right=0.99,top=0.99,bottom=0.01)
fig.savefig(OUT+"fig1-before-after-path.png",facecolor=SURF); plt.close(fig)

# Fig 2: timeline, not to scale
ev=[("Jul 2013","Microsoft says approved\ndevs will convert retail\nXbox Ones (relayed)",ORG,2.3),
    ("Jul 9, 2014","Reports say plan dropped;\nMicrosoft calls them\ninaccurate (relayed)",ORG,-2.3),
    ("Dec 31, 2025","CubeGame: joined\nID@Xbox, still no\ndev kits (relayed)",BLK,2.3),
    ("Oct 7, 2026","Van Vliet on X: easier\nto bring a game to Xbox\n(relayed)",ORG,-2.3),
    ("Dec 2, 2026","Xbox Wire post:\nconcept approval removed,\nretail-console devkits",BLUE,2.3),
    ("Dec 4, 2026","Single-use Playtest\nreview codes\n(scheduled)",BLUE,-2.3)]
xs=[0,1.7,3.4,5.2,7.0,8.5]
fig,ax=plt.subplots(figsize=(10.4,4.8),dpi=200,facecolor=SURF); ax.set_facecolor(SURF)
ax.axhline(0,color="#8d8c86",lw=2,zorder=1)
for x,(d,t,c,h) in zip(xs,ev):
    ax.plot([x,x],[0,h*0.55],color="#cfcfca",lw=1,zorder=1)
    ax.scatter([x],[0],s=130,color=c,edgecolor=INK,linewidth=1.2,zorder=3)
    ax.text(x,h*0.6,f"{d}\n{t}",ha="center",va="bottom" if h>0 else "top",fontsize=7.6,color=INK,linespacing=1.18)
ax.text(0.85,-0.32,"//",ha="center",fontsize=12,color=SEC); ax.text(4.3,-0.32,"//",ha="center",fontsize=12,color=SEC)
ax.set_xlim(-1.1,9.6); ax.set_ylim(-4.6,4.6); ax.set_yticks([]); ax.set_xticks([])
for s in ("top","right","left","bottom"): ax.spines[s].set_visible(False)
fig.legend(handles=[Line2D([],[],marker="o",ls="",markersize=9,markerfacecolor=BLUE,markeredgecolor=INK,label="Xbox post read directly, or its schedule"),
 Line2D([],[],marker="o",ls="",markersize=9,markerfacecolor=ORG,markeredgecolor=INK,label="Microsoft statement, relayed by press"),
 Line2D([],[],marker="o",ls="",markersize=9,markerfacecolor=BLK,markeredgecolor=INK,label="Studio statement, relayed by press")],loc="lower center",ncol=3,fontsize=7.6,frameon=False,bbox_to_anchor=(0.5,0.0))
fig.suptitle("Retail-console devkits and developer friction: 2013 to December 2026",x=0.02,ha="left",fontsize=12.5,fontweight="bold",color=INK)
fig.text(0.02,0.895,"Not to scale. The last three events fall within 58 days. Colors show who is on the record, not how likely an item is to be true.",fontsize=8,color=SEC)
fig.subplots_adjust(left=0.02,right=0.985,top=0.85,bottom=0.12)
fig.savefig(OUT+"fig2-timeline.png",facecolor=SURF); plt.close(fig)

# Fig 3: kinds of number
rows=[("10,000 players per Playtest build",0),("Review codes start Dec 4",0),
      ("Up to 14 business days saved",1),("Remote setup: 10 to 20 min to about 1",1),
      ("Shader compile 4 to 5 times faster (experimental)",1),("Up to 16% runtime gain (experimental)",1)]
fig,ax=plt.subplots(figsize=(10.4,4.8),dpi=200,facecolor=SURF); ax.set_facecolor(SURF)
ax.set_xlim(0,10.4); ax.set_ylim(0,6.6); ax.axis("off")
ax.text(0.1,6.3,"What kind of number is each figure in the post?",fontsize=12.5,fontweight="bold",color=INK)
ax.text(0.1,5.95,"Sorted by whether a developer could check it, not by whether it is accurate.",fontsize=8,color=SEC)
ax.text(6.0,5.45,"CHECKABLE BY\nDEVELOPERS",ha="center",fontsize=8,color=SEC,fontweight="bold",va="center")
ax.text(8.7,5.45,"XBOX'S OWN CLAIM,\nNO METHOD STATED",ha="center",fontsize=8,color=SEC,fontweight="bold",va="center")
for i,(lab,k) in enumerate(rows):
    y=4.65-i*0.72
    ax.add_patch(FancyBboxPatch((0.1,y-0.28),10.1,0.56,boxstyle="square,pad=0",facecolor="#ffffff",edgecolor="#cfcfca",linewidth=1))
    ax.text(0.25,y,lab,fontsize=9.2,color=INK,va="center")
    ax.scatter([6.0 if k==0 else 8.7],[y],s=230,color=BLUE if k==0 else ORG,edgecolor=INK,linewidth=1.3,zorder=3)
ax.text(0.1,0.12,"Source: Xbox Wire post, Dec 2, 2026. Dec 4 is a scheduled date, not yet a delivered feature as of Dec 3.",fontsize=7.8,color=SEC)
fig.subplots_adjust(left=0.01,right=0.99,top=0.99,bottom=0.01)
fig.savefig(OUT+"fig3-number-kinds.png",facecolor=SURF); plt.close(fig)
print("charts ok")
