import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
import glob
for f in glob.glob("/usr/share/fonts/truetype/google-fonts/ofl/dmsans/*.ttf"): fm.fontManager.addfont(f)
plt.rcParams["font.family"]="DM Sans"
SURF="#fcfcfb"; INK="#0b0b0b"; SEC="#52514e"; BLUE="#2a78d6"; ORG="#eb6834"; GREY="#b9b8b2"; BLK="#0b0b0b"
OUT="/home/claude/zebonastic-articles/arkane-lyon-sale-2026/images/"

# Fig 1: timeline in days since the July 6 memo, colored by evidence class
ev=[
 (0,"Jul 6","Xbox memo:\nArkane enters\nconsultation",BLUE,2.2),
 (10,"Jul 16","Staff told Xbox\nintends to close\n(Le Monde)",ORG,-2.2),
 (35,"Aug 10","Closure-plan\ndocuments posted\n(Le Monde)",ORG,2.2),
 (78,"Sep 22","Booty: talks\nto year-end\n(relayed)",GREY,-2.2),
 (109,"Oct 23","Nov 13 deadline\nreported\n(Le Monde)",ORG,2.2,-9),
 (112,"Oct 26","Microsoft confirms\none-month\nextension",BLUE,-2.2,-12),
 (120,"Nov 3","Bloomberg: several\nbidders, no deal\nclose",ORG,3.9,0),
 (121,"Nov 4","Union letter:\nhiring freeze\nclaim",BLK,-3.9,6),
 (148,"Dec 1","Verge: deal\nnear, buyer\nunnamed",ORG,2.2),
 (160,"Dec 13","Extended\ndeadline\n(reported date)",GREY,-2.2),
]
fig,ax=plt.subplots(figsize=(10.4,5.4),dpi=200,facecolor=SURF); ax.set_facecolor(SURF)
ax.axhline(0,color="#8d8c86",lw=2,zorder=1)
ev=[e if len(e)==6 else e+(0,) for e in ev]
for d,lab,txt,c,h,dx in ev:
    ax.plot([d,d],[0,h*0.62],color="#cfcfca",lw=1,zorder=1)
    ax.scatter([d],[0],s=120,color=c,edgecolor=INK,linewidth=1.2,zorder=3)
    va="bottom" if h>0 else "top"
    ax.text(d+dx,h*0.64,f"{lab} (day {d})\n{txt}",ha="center",va=va,fontsize=7.4,color=INK,linespacing=1.15)
ax.set_xlim(-14,178); ax.set_ylim(-7.2,7.2)
ax.set_yticks([]); ax.set_xlabel("Days since the July 6, 2026 Xbox memo",fontsize=9,color=SEC)
for s in ("top","right","left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#cfcfca"); ax.tick_params(axis="x",colors=SEC,labelsize=8)
fig.legend(handles=[Line2D([],[],marker="o",ls="",markersize=9,markerfacecolor=BLUE,markeredgecolor=INK,label="Xbox or Microsoft, on the record"),
 Line2D([],[],marker="o",ls="",markersize=9,markerfacecolor=ORG,markeredgecolor=INK,label="Press report, named outlet, sources not public"),
 Line2D([],[],marker="o",ls="",markersize=9,markerfacecolor=BLK,markeredgecolor=INK,label="Union statement (interested party)"),
 Line2D([],[],marker="o",ls="",markersize=9,markerfacecolor=GREY,markeredgecolor=INK,label="Relayed by a secondary outlet")],
 loc="lower center",ncol=4,fontsize=7.4,frameon=False,bbox_to_anchor=(0.5,0.0))
fig.suptitle("Arkane Lyon: 160 days from the memo to the reported extended deadline",x=0.02,ha="left",fontsize=12.5,fontweight="bold",color=INK)
fig.text(0.02,0.905,"Dates from the sources in the Sources section. Colors show who is on the record, not how likely the item is to be true.",fontsize=8,color=SEC)
fig.subplots_adjust(left=0.03,right=0.985,top=0.86,bottom=0.17)
fig.savefig(OUT+"fig1-arkane-timeline.png",facecolor=SURF); plt.close(fig)

# Fig 2: the clock, three reported spans
rows=[("Jul 6 to Nov 13: memo to original deadline",130,GREY,"130 days. When the legal clock started is not stated."),
      ("Nov 13 to Dec 13: one-month extension",30,BLUE,"30 days. Microsoft confirmed one month; the Dec 13 date comes from other outlets."),
      ("Dec 13 to Dec 31: reported consultation end",18,ORG,"18 days. Two reported end dates, not reconciled in any source.")]
fig,ax=plt.subplots(figsize=(10.4,4.6),dpi=200,facecolor=SURF); ax.set_facecolor(SURF)
left=0
for i,(lab,d,c,note) in enumerate(rows):
    ax.barh(0,d,left=left,height=0.5,color=c,edgecolor=INK,linewidth=1.2)
    ax.text(left+d/2,0,f"{d}",ha="center",va="center",fontsize=11,color=INK if c!=BLUE else "#fff")
    left+=d
for i,(lab,d,c,note) in enumerate(rows):
    y=-0.75-i*0.62
    ax.scatter([2],[y],s=90,marker="s",color=c,edgecolor=INK,linewidth=1)
    ax.text(7,y,lab+". "+note,va="center",fontsize=8,color=INK)
ax.set_xlim(-4,184); ax.set_ylim(-2.8,0.7); ax.set_yticks([])
ax.set_xlabel("Days since July 6, 2026",fontsize=9,color=SEC)
for s_ in ("top","right","left"): ax.spines[s_].set_visible(False)
ax.spines["bottom"].set_color("#cfcfca"); ax.tick_params(axis="x",colors=SEC,labelsize=8)
fig.suptitle("The clock has three different end dates in the record",x=0.02,ha="left",fontsize=12.5,color=INK)
fig.text(0.02,0.895,"Spans computed by the author from the reported dates. Kotaku describes a three-month period ending Nov 13; Jul 6 to Nov 13 is 130 days.",fontsize=8,color=SEC)
fig.subplots_adjust(left=0.03,right=0.985,top=0.82,bottom=0.14)
fig.savefig(OUT+"fig2-the-clock.png",facecolor=SURF); plt.close(fig)

# Fig 3: the memo's studio-portfolio return
fig,ax=plt.subplots(figsize=(8.4,4.4),dpi=200,facecolor=SURF); ax.set_facecolor(SURF)
vals=[100,36]; labs=["Invested in\nthe studios","Recouped in a\ntypical year"]
ax.bar([0,1],vals,width=0.5,color=[GREY,ORG],edgecolor=INK,linewidth=1.2)
ax.text(0,103,"$1.00",ha="center",fontsize=11,fontweight="bold",color=INK)
ax.text(1,39,"about $0.36",ha="center",fontsize=11,fontweight="bold",color=INK)
ax.set_xticks([0,1]); ax.set_xticklabels(labs,fontsize=9.5,color=INK); ax.set_ylim(0,118)
ax.set_ylabel("Cents per dollar",fontsize=9,color=SEC)
for s in ("top","right"): ax.spines[s].set_visible(False)
ax.spines["left"].set_color("#cfcfca"); ax.spines["bottom"].set_color("#cfcfca"); ax.tick_params(colors=SEC,labelsize=8)
ax.yaxis.grid(True,color="#e6e6e2",lw=0.8); ax.set_axisbelow(True)
fig.suptitle("Xbox's own stated return on its studio spending",x=0.02,ha="left",fontsize=12.5,fontweight="bold",color=INK)
fig.text(0.02,0.895,"From the July 6 memo as relayed by GeekWire and Business Today. A company statement, not an audited figure; its scope is described differently by the two outlets.",fontsize=7.6,color=SEC)
fig.subplots_adjust(left=0.10,right=0.97,top=0.82,bottom=0.16)
fig.savefig(OUT+"fig3-studio-return.png",facecolor=SURF); plt.close(fig)
print("charts ok")
