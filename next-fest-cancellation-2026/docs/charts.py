import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Patch
import glob
for f in glob.glob("/usr/share/fonts/truetype/google-fonts/ofl/dmsans/*.ttf"): fm.fontManager.addfont(f)
plt.rcParams["font.family"]="DM Sans"
SURF="#fcfcfb"; INK="#0b0b0b"; SEC="#52514e"; BLUE="#2a78d6"; ORG="#eb6834"; GREY="#b9b8b2"
OUT="/home/claude/zebonastic-articles/next-fest-cancellation-2026/images/"

def clean(ax):
    for s in ("top","right"): ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#cfcfca"); ax.spines["bottom"].set_color("#cfcfca")
    ax.tick_params(colors=SEC,labelsize=8)
    ax.yaxis.grid(True,color="#e6e6e2",lw=0.8); ax.set_axisbelow(True)

# Fig 1: Next Fest demo counts, colored by what kind of count it is
labels=["Jun 2022","Jun 2025","Feb 2026","Jun 2026","Jun 2026","Oct 2026"]
vals=[1000,2645,3536,4390,8764,8011]
cols=[BLUE,BLUE,BLUE,BLUE,ORG,GREY]
notes=["just over\n1,000","2,645","3,536","4,390\npublished","8,764\nsubmissions","8,011\non press page\n(basis unclear)"]
fig,ax=plt.subplots(figsize=(8.4,5),dpi=200,facecolor=SURF); ax.set_facecolor(SURF)
x=list(range(len(vals)))
ax.bar(x,vals,width=0.62,color=cols)
for xi,v,n in zip(x,vals,notes):
    ax.text(xi,v+180,n,ha="center",va="bottom",fontsize=8.6,fontweight="bold",color=INK)
ax.set_xticks(x); ax.set_xticklabels(labels,fontsize=9,color=INK)
ax.set_ylim(0,10800); ax.set_ylabel("Demos",fontsize=9,color=SEC)
clean(ax)
fig.legend(handles=[Patch(color=BLUE,label="Published or available demos"),Patch(color=ORG,label="Submissions tracked by SteamDB (same June event)"),Patch(color=GREY,label="Oct count: basis not stated by sources")],loc="lower center",ncol=3,fontsize=7.8,frameon=False,bbox_to_anchor=(0.5,0.0))
fig.suptitle("Next Fest demo counts: not every figure is the same kind of count",x=0.02,ha="left",fontsize=12,fontweight="bold",color=INK)
fig.text(0.02,0.905,"June 2026 has two counts for one event: 4,390 published and 8,764 submitted. Whether Oct 2026 is comparable to either is not documented.",fontsize=8,color=SEC)
fig.subplots_adjust(left=0.09,right=0.98,top=0.84,bottom=0.17)
fig.savefig(OUT+"fig1-next-fest-demo-counts.png",facecolor=SURF); plt.close(fig)

# Fig 2: June 2026 funnel, submissions vs published, AI-flagged vs not flagged
cats=[("AI-flagged\n(SteamDB tag)",1704,550),("Not flagged",8764-1704,4390-550)]
fig,ax=plt.subplots(figsize=(8.4,4.4),dpi=200,facecolor=SURF); ax.set_facecolor(SURF)
ypos={0:3.2,1:1.0}
for i,(lab,sub,pub) in enumerate(cats):
    y=ypos[i]
    ax.barh(y+0.34,sub,height=0.6,color=GREY)
    ax.barh(y-0.34,pub,height=0.6,color=ORG if i==0 else BLUE)
    ax.text(sub+80,y+0.34,f"{sub:,} submitted",va="center",fontsize=9,color=INK)
    ax.text(pub+80,y-0.34,f"{pub:,} published  ({pub/sub*100:.0f}%)",va="center",fontsize=9.5,fontweight="bold",color=INK)
ax.set_yticks([ypos[0],ypos[1]]); ax.set_yticklabels([c[0] for c in cats],fontsize=9.5,color=INK)
ax.set_xlim(0,10500); ax.set_xlabel("Next Fest June 2026 entries",fontsize=9,color=SEC)
for s in ("top","right","left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#cfcfca"); ax.tick_params(axis="y",length=0); ax.tick_params(axis="x",colors=SEC,labelsize=8)
ax.xaxis.grid(True,color="#e6e6e2",lw=0.8); ax.set_axisbelow(True)
fig.suptitle("June 2026: half of submissions were published, and flagged ones less often",x=0.02,ha="left",fontsize=12,fontweight="bold",color=INK)
fig.text(0.02,0.895,"Counts from next.ink using SteamDB; percentages computed by the author. The reason flagged entries were published less often is not established.",fontsize=8,color=SEC)
fig.subplots_adjust(left=0.19,right=0.97,top=0.82,bottom=0.15)
fig.savefig(OUT+"fig2-june-2026-funnel.png",facecolor=SURF); plt.close(fig)

# Fig 3: gaps between Next Fest start dates, in days
rows=[("Feb 23 to Jun 15, 2026",112,BLUE,None),
      ("Jun 15 to Oct 19, 2026",126,BLUE,None),
      ("Oct 19, 2026 to Feb 22, 2027\n(as scheduled; cancelled)",126,"#e3e2dd","//"),
      ("Oct 19, 2026 to Jun 14, 2027\n(now planned)",238,ORG,None)]
fig,ax=plt.subplots(figsize=(8.4,4.4),dpi=200,facecolor=SURF); ax.set_facecolor(SURF)
y=list(range(len(rows)))[::-1]
for yi,(lab,d,c,h) in zip(y,rows):
    ax.barh(yi,d,height=0.58,color=c,hatch=h,edgecolor="#8d8c86" if h else c,linewidth=0.8)
    ax.text(d+4,yi,f"{d} days  (about {d/30.44:.1f} months)",va="center",fontsize=9.5,fontweight="bold",color=INK)
ax.set_yticks(y); ax.set_yticklabels([r[0] for r in rows],fontsize=9,color=INK)
ax.set_xlim(0,360); ax.set_xlabel("Days between Next Fest start dates",fontsize=9,color=SEC)
for s in ("top","right","left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#cfcfca"); ax.tick_params(axis="y",length=0); ax.tick_params(axis="x",colors=SEC,labelsize=8)
ax.xaxis.grid(True,color="#e6e6e2",lw=0.8); ax.set_axisbelow(True)
fig.suptitle("The gap before the next Next Fest nearly doubles",x=0.02,ha="left",fontsize=12,fontweight="bold",color=INK)
fig.text(0.02,0.895,"Start dates from Valve's Steamworks pages and calendar reports; June 2027 is Valve's stated target, not a confirmed schedule.",fontsize=8,color=SEC)
fig.subplots_adjust(left=0.30,right=0.97,top=0.82,bottom=0.15)
fig.savefig(OUT+"fig3-gap-between-fests.png",facecolor=SURF); plt.close(fig)

# Fig 4: Steam releases, SteamDB figures as cited by GamingOnLinux
yrs=["2025\n(full year)","2026\n(to Nov 18)"]
tot=[21185,27286]; fl=[4682,13445]; non=[t-f for t,f in zip(tot,fl)]
fig,ax=plt.subplots(figsize=(8.4,4.8),dpi=200,facecolor=SURF); ax.set_facecolor(SURF)
x=[0,1]
ax.bar(x,non,width=0.5,color=GREY)
ax.bar(x,fl,width=0.5,bottom=non,color=ORG)
for i in x:
    ax.text(i,non[i]/2,f"{non[i]:,}\nnot flagged\n(derived)",ha="center",va="center",fontsize=9,color=INK)
    ax.text(i,non[i]+fl[i]/2,f"{fl[i]:,}\nAI-flagged",ha="center",va="center",fontsize=9.5,fontweight="bold",color=INK)
    ax.text(i,tot[i]+450,f"total {tot[i]:,}",ha="center",fontsize=9,color=SEC)
ax.set_xticks(x); ax.set_xticklabels(yrs,fontsize=10,color=INK)
ax.set_ylim(0,31500); ax.set_ylabel("New Steam releases",fontsize=9,color=SEC)
clean(ax)
fig.suptitle("Steam releases: totals and AI-flagged counts, 2025 versus 2026 so far",x=0.02,ha="left",fontsize=12,fontweight="bold",color=INK)
fig.text(0.02,0.905,"SteamDB figures as cited by GamingOnLinux on Nov 18, 2026. 'Not flagged' is total minus flagged, calculated by the author. 2026 is a partial year.",fontsize=8,color=SEC)
fig.subplots_adjust(left=0.10,right=0.97,top=0.84,bottom=0.12)
fig.savefig(OUT+"fig4-steam-releases-2025-2026.png",facecolor=SURF); plt.close(fig)
print("charts ok")
