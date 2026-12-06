import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import numpy as np, glob, math
for f in glob.glob("/usr/share/fonts/truetype/google-fonts/ofl/dmsans/*.ttf"): fm.fontManager.addfont(f)
plt.rcParams["font.family"]="DM Sans"
SURF="#fcfcfb"; INK="#0b0b0b"; SEC="#52514e"; BLUE="#2a78d6"; ORG="#eb6834"; GREY="#8d8c86"; LG="#cfcfca"
OUT="/home/claude/zebonastic-articles/steam-survey-two-numbers-2026/images/"

# ---------- Fig 1: five months on Valve's "All Video Cards" table, and the Simplified Chinese share
mon=["Jul","Aug","Sep","Oct","Nov"]; x=np.arange(5)
g5070=[3.62,3.77,6.15,3.78,3.91]; g3060=[3.88,3.92,3.66,3.78,3.74]
sc=[None,23.97,31.39,21.98,21.90]; sc_derived=[False,True,False,False,False]
fig,(a1,a2)=plt.subplots(2,1,figsize=(10.4,7.0),dpi=200,facecolor=SURF,gridspec_kw={"height_ratios":[1.35,1]},sharex=True)
for a in (a1,a2):
    a.set_facecolor(SURF)
    for s in ("top","right"): a.spines[s].set_visible(False)
    for s in ("left","bottom"): a.spines[s].set_color(INK); a.spines[s].set_linewidth(1.5)
    a.grid(axis="y",color=LG,lw=.8); a.set_axisbelow(True); a.tick_params(colors=INK,labelsize=9)
a1.plot(x,g3060,color=GREY,lw=2.6,marker="s",ms=7,mec=INK,mfc=GREY,label="RTX 3060",zorder=3)
a1.plot(x,g5070,color=BLUE,lw=2.8,marker="o",ms=8,mec=INK,mfc=BLUE,label="RTX 5070",zorder=4)
for xi,v in zip(x,g5070): a1.annotate(f"{v:.2f}%",(xi,v),xytext=(0,-17 if xi in (0,1) else 9),textcoords="offset points",ha="center",fontsize=9.2,fontweight="bold",color=BLUE)
for xi,v in zip(x,g3060):
    if xi in (0,1): a1.annotate(f"{v:.2f}%",(xi,v),xytext=(0,9),textcoords="offset points",ha="center",fontsize=9,color=SEC)
    elif xi in (2,): a1.annotate(f"{v:.2f}%",(xi,v),xytext=(0,-16),textcoords="offset points",ha="center",fontsize=9,color=SEC)
    elif xi==3: a1.annotate("tie at 3.78%",(xi,v),xytext=(0,-18),textcoords="offset points",ha="center",fontsize=9,color=SEC)
    else: a1.annotate(f"{v:.2f}%",(xi,v),xytext=(0,-16),textcoords="offset points",ha="center",fontsize=9,color=SEC)
a1.set_ylim(3.0,6.7); a1.set_ylabel("Share, %",fontsize=9,color=INK)
a1.legend(loc="upper left",frameon=False,fontsize=9.5)
a1.set_title("Share of surveyed GPUs, Valve's \"All Video Cards\" table",loc="left",fontsize=10.5,fontweight="bold",color=INK)
a2.plot(x[1:],sc[1:],color=ORG,lw=2.8,zorder=2)
for xi,v,d in zip(x,sc,sc_derived):
    if v is None: continue
    a2.scatter([xi],[v],s=75,facecolor=SURF if d else ORG,edgecolor=INK,linewidth=1.5,zorder=3)
    a2.annotate(f"{v:.2f}%"+("*" if d else ""),(xi,v),xytext=(0,9),textcoords="offset points",ha="center",fontsize=9.2,fontweight="bold",color=INK)
a2.set_ylim(18,36); a2.set_ylabel("Share, %",fontsize=9,color=INK)
a2.set_title("Steam client language set to Simplified Chinese, share of respondents",loc="left",fontsize=10.5,fontweight="bold",color=INK)
a2.set_xticks(x); a2.set_xticklabels([m+" 2026" for m in mon],fontsize=9.5)
a2.text(0,27,"not retrieved",ha="center",fontsize=8.5,color=SEC,style="italic")
fig.text(0.02,0.965,"Four of five months look alike. September does not.",fontsize=13.5,fontweight="bold",color=INK,va="center")
fig.text(0.02,0.935,"RTX 5070 and RTX 3060 on Valve's video-card page, with the Simplified Chinese share of respondents below.",fontsize=8.8,color=SEC,va="center")
fig.text(0.02,0.012,"Sources: Valve video-card page, stored copy read Dec 5, 2026 [2]; Valve survey page, Nov language share [1]; Sep [15][16]; Oct [13].\n* Hollow point is derived by subtraction from the reported September change (31.39 - 7.42), not read from a table.",fontsize=7.6,color=SEC,va="bottom",linespacing=1.35)
fig.subplots_adjust(left=0.07,right=0.985,top=0.895,bottom=0.115,hspace=0.28)
fig.savefig(OUT+"fig1-five-months.png",facecolor=SURF); plt.close(fig)

# ---------- Fig 2: association scatter, five months
pts=[("Feb",54.60,9.42,False),("Aug",23.97,3.77,True),("Sep",31.39,6.15,False),("Oct",21.98,3.78,False),("Nov",21.90,3.91,False)]
fig,ax=plt.subplots(figsize=(10.4,5.6),dpi=200,facecolor=SURF); ax.set_facecolor(SURF)
for s in ("top","right"): ax.spines[s].set_visible(False)
for s in ("left","bottom"): ax.spines[s].set_color(INK); ax.spines[s].set_linewidth(1.5)
ax.grid(color=LG,lw=.8); ax.set_axisbelow(True); ax.tick_params(colors=INK,labelsize=9)
for m,xv,yv,d in pts:
    ax.scatter([xv],[yv],s=190,facecolor=SURF if d else (ORG if m in ("Feb","Sep") else BLUE),edgecolor=INK,linewidth=1.8,zorder=3)
    dx,dy=(12,-4)
    if m=="Oct": dx,dy=(-16,-24)
    if m=="Nov": dx,dy=(-16,14)
    if m=="Aug": dx,dy=(8,10)
    ax.annotate(f"{m}  ({xv:.2f}%, {yv:.2f}%)",(xv,yv),xytext=(dx,dy),textcoords="offset points",fontsize=9.4,fontweight="bold",color=INK,ha="right" if m in ("Oct","Nov") else "left")
ax.set_xlim(8,62); ax.set_ylim(2,11)
ax.set_xlabel("Simplified Chinese share of respondents, %",fontsize=9.5,color=INK); ax.set_ylabel("RTX 5070 share, %",fontsize=9.5,color=INK)
fig.text(0.02,0.955,"When the language mix jumped, the RTX 5070's share jumped too",fontsize=13.5,fontweight="bold",color=INK,va="center")
fig.text(0.02,0.915,"Five months only. This shows an association in two months, not a cause. Orange: months the 5070 topped the list alongside a language spike [7][15][18].",fontsize=8.6,color=SEC,va="center")
fig.text(0.02,0.012,"Sources: Feb from PC Gamer [18] (GPU table not stated); Sep [15]; Oct [13]; Nov [1][2]. Hollow point (Aug) is derived by subtraction (see Figure 1).",fontsize=7.6,color=SEC,va="bottom")
fig.subplots_adjust(left=0.07,right=0.985,top=0.87,bottom=0.15)
fig.savefig(OUT+"fig2-language-association.png",facecolor=SURF); plt.close(fig)

# ---------- Fig 3: sampling illustration
n=np.logspace(4,6.3,300)
def two_se(p1,p2): return 2*np.sqrt((p1+p2-(p1-p2)**2)/n)*100
cA=two_se(.0391,.0374); cB=two_se(.0368,.0357)
fig,ax=plt.subplots(figsize=(10.4,5.4),dpi=200,facecolor=SURF); ax.set_facecolor(SURF)
for s in ("top","right"): ax.spines[s].set_visible(False)
for s in ("left","bottom"): ax.spines[s].set_color(INK); ax.spines[s].set_linewidth(1.5)
ax.grid(color=LG,lw=.8,which="both"); ax.set_axisbelow(True); ax.tick_params(colors=INK,labelsize=9)
ax.plot(n,cA,color=BLUE,lw=2.8,label="Two standard errors, 3.91% vs 3.74% (Valve table)")
ax.plot(n,cB,color=ORG,lw=2.8,ls="--",label="Two standard errors, 3.68% vs 3.57% (rescaled)")
ax.axhline(0.17,color=BLUE,lw=1.4); ax.axhline(0.11,color=ORG,lw=1.4,ls="--")
nA=(.0391+.0374-(.0391-.0374)**2)/((.0017/2)**2); nB=(.0368+.0357-(.0368-.0357)**2)/((.0011/2)**2)
ax.scatter([nA,nB],[0.17,0.11],s=120,color=[BLUE,ORG],edgecolor=INK,linewidth=1.6,zorder=4)
ax.annotate(f"gap 0.17 points clears 2 SE\nonly above about {round(nA,-3):,.0f} respondents",(nA,0.17),xytext=(14,34),textcoords="offset points",fontsize=9.2,fontweight="bold",color=INK,arrowprops=dict(arrowstyle="-",color=SEC,lw=1))
ax.annotate(f"gap 0.11 points: about {round(nB,-3):,.0f}",(nB,0.11),xytext=(10,-34),textcoords="offset points",fontsize=9.2,fontweight="bold",color=INK,arrowprops=dict(arrowstyle="-",color=SEC,lw=1))
ax.set_xscale("log"); ax.set_xlim(1e4,2e6); ax.set_ylim(0,0.62)
ax.set_xticks([1e4,3e4,1e5,3e5,1e6]); ax.set_xticklabels(["10,000","30,000","100,000","300,000","1,000,000"])
ax.set_xlabel("Assumed number of respondents (Valve does not publish this)",fontsize=9.5,color=INK); ax.set_ylabel("Percentage points",fontsize=9.5,color=INK)
ax.legend(loc="upper right",frameon=False,fontsize=9)
fig.text(0.02,0.955,"How large a sample would the November top-two gap need?",fontsize=13.5,fontweight="bold",color=INK,va="center")
fig.text(0.02,0.915,"An illustration, not a finding: it assumes a simple random sample, which this opt-in survey is not. Real uncertainty is larger.",fontsize=8.6,color=SEC,va="center")
fig.text(0.02,0.012,"Calculation: standard error of the gap between two shares from one sample = sqrt((p1 + p2 - (p1 - p2)^2) / n). Shares from Valve's page [2] and outlet reports [6][7][8].",fontsize=7.6,color=SEC,va="bottom")
fig.subplots_adjust(left=0.07,right=0.985,top=0.87,bottom=0.15)
fig.savefig(OUT+"fig3-sample-size-illustration.png",facecolor=SURF); plt.close(fig)
print("charts ok", round(nA), round(nB))
