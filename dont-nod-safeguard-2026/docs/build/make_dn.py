import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import textwrap
from matplotlib.patches import Patch
OUT="/home/claude/dontnod/images/"
plt.rcParams["font.family"]="DejaVu Sans Mono"
BLACK,WHITE,RED,GREY="#0a0a0a","#ffffff","#e10600","#8a8a8a"
def frame(fig): fig.patch.set_facecolor(WHITE)
def table_image(path, title, header, rows, widths, footer, colors=None, fs=10.5, row_h=0.085):
    fig_h = 1.5 + row_h * 0 + len(rows) * 0.92
    fig, ax = plt.subplots(figsize=(11, fig_h), dpi=160)
    frame(fig); ax.axis("off"); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    n = len(rows) + 1
    rh = 0.86 / n
    y = 0.90
    xs = [0.0]
    for wd in widths: xs.append(xs[-1] + wd)
    # header
    ax.add_patch(plt.Rectangle((0, y - rh), 1, rh, facecolor=BLACK, edgecolor=BLACK))
    for j, h in enumerate(header):
        ax.text(xs[j] + 0.01, y - rh/2, h, color=WHITE, fontsize=fs, fontweight="bold", va="center")
    y -= rh
    for r_i, row in enumerate(rows):
        ax.add_patch(plt.Rectangle((0, y - rh), 1, rh, facecolor=WHITE, edgecolor=BLACK, linewidth=2))
        for j, cell in enumerate(row):
            wrapw = int(widths[j] * 118)
            txt = "\n".join(textwrap.wrap(cell, wrapw))
            col = BLACK
            fw = "normal"
            if colors and j == colors[0]:
                col = RED if cell.startswith(("Unverified", "Not ", "Vendor", "Inference", "Unclear")) else BLACK
                fw = "bold"
            ax.text(xs[j] + 0.01, y - rh/2, txt, fontsize=fs - 0.6, va="center", color=col, fontweight=fw, linespacing=1.25)
        y -= rh
    fig.suptitle(title, x=0.03, ha="left", fontsize=13.5, fontweight="bold")
    fig.text(0.03, 0.015, footer, fontsize=8.3, color="#333")
    fig.subplots_adjust(left=0.02, right=0.98, top=0.93, bottom=0.07)
    fig.savefig(path); plt.close(fig)


# Chart 1: cash
labels=["Dec 31\n2024","Dec 31\n2025","Apr 13\n2026","Jun 30\n2026","End Jul\n2026"]
vals=[32.9,15.4,8.8,9.8,8.0]
prim=[True,True,False,False,False]
fig,ax=plt.subplots(figsize=(10,6.2),dpi=160); frame(fig)
for i,(v,p) in enumerate(zip(vals,prim)):
    ax.bar(i,v,0.6,color=BLACK if p else WHITE,edgecolor=BLACK,linewidth=2.5,hatch=None if p else "///")
    ax.text(i,v+0.8,f"{v:g}",ha="center",fontsize=14,fontweight="bold")
ax.set_xticks(range(5)); ax.set_xticklabels(labels,fontsize=11)
ax.set_ylabel("Cash, EUR millions",fontsize=12); ax.set_ylim(0,40)
for s in ("top","right"): ax.spines[s].set_visible(False)
for s in ("left","bottom"): ax.spines[s].set_linewidth(2.5)
ax.legend(handles=[Patch(facecolor=BLACK,edgecolor=BLACK,label="Company filing (AMF, FY2025)"),Patch(facecolor=WHITE,edgecolor=BLACK,hatch="///",label="Reported by outlets, primary not retrieved")],frameon=True,edgecolor=BLACK,fontsize=10,loc="upper right")
fig.suptitle("DON'T NOD CASH: FILED YEAR-END FIGURES vs REPORTED 2026 FIGURES",x=0.06,ha="left",fontsize=13.5,fontweight="bold")
fig.text(0.06,0.02,"Sources: AMF filing Apr 23 2026 (2024, 2025); GamesIndustry.biz via GameDev.net (Apr 13); Wccftech, Game World Observer (Jun, Jul).\nThe Apr 13 figure may use a different definition than the June figure; the sources do not say.",fontsize=8.5,color="#333")
fig.tight_layout(rect=(0,0.08,1,0.94)); fig.savefig(OUT+"chart-cash.png"); plt.close(fig)

# Chart 2: H1 changes
fig,ax=plt.subplots(figsize=(10,4.8),dpi=160); frame(fig)
names=["Revenue\n(about EUR 7.0M to 6.1M)","Reported \"economic operating\nincome\" (EUR 6.1M)"]
chg=[-14,-56]
for i,c in enumerate(chg):
    ax.barh(i,c,0.5,color=WHITE if i==0 else RED,edgecolor=BLACK,linewidth=2.5)
    ax.text(c-1.5,i,f"{c}%",ha="right",va="center",fontsize=15,fontweight="bold")
ax.set_yticks([0,1]); ax.set_yticklabels(names,fontsize=11); ax.invert_yaxis()
ax.set_xlim(-72,0); ax.set_xlabel("Change vs H1 2025, %",fontsize=11)
for s in ("top","right"): ax.spines[s].set_visible(False)
for s in ("left","bottom"): ax.spines[s].set_linewidth(2.5)
fig.suptitle("H1 2026: TWO DIFFERENT METRICS, TWO DIFFERENT DECLINES",x=0.04,ha="left",fontsize=13.5,fontweight="bold")
fig.text(0.04,0.02,"Sources: GameCluster; Game Developer (attaches -56% to revenue, which conflicts with -14%).\nThe primary release PDF could not be retrieved, so the metric definition is unverified.",fontsize=8.3,color="#333")
fig.tight_layout(rect=(0,0.1,1,0.92)); fig.savefig(OUT+"chart-h1-metrics.png"); plt.close(fig)

table_image(OUT+"table-timeline.png","DON'T NOD 2026: WHAT IS DATED, AND BY WHOM",["Date","Event","Source type"],[
 ["Apr 13","Auditors flag EUR 8.8M cash and a possible cash-out by November","Secondary (via GamesIndustry.biz)"],
 ["Apr 23","FY2025 filing: cash EUR 15.4M; going-concern paragraph in audit","Company filing"],
 ["Apr 28","Aphelion releases","Press"],
 ["Sep 1","Company announces a 'transformation project'","Company release (title)"],
 ["Sep 4","Report: material uncertainty beyond Jan 31 2027; up to 90 jobs in France","Company report via outlets"],
 ["Oct 20","H1 results released; Paris court opens safeguard; up to 85 jobs reported","Company release + press"],
 ["Nov 4","Last release on investor site is a routine share-count notice","Company site"],
],[0.10,0.62,0.28],"Dates from the company's investor page and outlets named in the claim ledger. Nothing after Nov 4 was found.",colors=(2,))

table_image(OUT+"table-conflicts.png","WHERE THE SOURCES DISAGREE",["Item","Version A","Version B","How this article treats it"],[
 ["H1 decline","Revenue -56% (Game Developer)","Revenue -14%; -56% on another metric (GameCluster)","Use -14% for revenue; flag -56% metric"],
 ["Jobs at risk","Up to 90 (Sep reports)","Up to 85 in France (Gameblog, Oct)","Report both; do not pick one"],
 ["Cash, Jun 30","EUR 9.8M (Wccftech)","EUR 9.9M (other summaries)","Say about EUR 9.8M-9.9M"],
 ["Cash, April","EUR 8.8M (auditors, Apr 13)","EUR 9.8M (Jun 30)","Flag; cause not documented"],
 ["Union counts","49 staff left of about 140 (STJV)","Company figures do not match","Excluded as unverified"],
],[0.13,0.27,0.30,0.30],"Differences are shown, not resolved. Primary release PDF could not be retrieved in this session.",fs=9.6)

table_image(OUT+"table-evidence-status.png","EVIDENCE STATUS: WHAT THE SOURCES DO AND DO NOT SHOW",["Question","Status","Basis"],[
 ["Did the company warn it may not operate past Jan 31 2027?","Confirmed","Quoted consistently by many outlets"],
 ["Did a French court open safeguard proceedings?","Confirmed","Reported Oct 20 with law-firm explanation"],
 ["Did Aphelion cause the cash crisis?","Not supported","Auditor warnings predate the Apr 28 release"],
 ["Why did Aphelion underperform?","Unclear","Company says only 'below expectations'"],
 ["Aphelion unit sales","Not verified","Only an unnamed-source claim; excluded"],
 ["Outcome after Nov 4 (jobs, funding, plan)","Not found","No report located"],
],[0.46,0.16,0.38],"Status labels follow the claim ledger. 'Not supported' means the sources contradict or fail to show the claim.",colors=(1,))
