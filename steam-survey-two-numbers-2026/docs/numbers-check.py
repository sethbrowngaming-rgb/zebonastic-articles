# Arithmetic behind the article. Inputs are figures read from Valve's pages or reported by named outlets.
import math
r=lambda x,n=2: round(x+1e-12,n)
# Valve video card page, Nov 2026 (stored copy retrieved Dec 5, 2026)
allv={"5070":(3.91,0.13),"3060":(3.74,-0.04)}           # All Video Cards table: Nov share, MoM
dx12={"5070":(4.06,0.13),"3060":(3.94,-0.05)}           # DirectX 12 GPUs table
dx12_all=(90.53,-0.10)                                  # Overall distribution: DX12 GPUs share of all, MoM
print("== Oct values implied by Valve's change columns")
for k in allv: print(k,"All Video Cards Oct =",r(allv[k][0]-allv[k][1]),"| DX12 table Oct =",r(dx12[k][0]-dx12[k][1]))
print("DX12 share Oct =",r(dx12_all[0]-dx12_all[1]))
print("== Rescaling the DX12-table share by the DX12 share of all systems")
nov_f=dx12_all[0]/100; oct_f=(dx12_all[0]-dx12_all[1])/100
res={}
for k in dx12:
    n=dx12[k][0]*nov_f; o=(dx12[k][0]-dx12[k][1])*oct_f
    res[k]=(n,o); print(k,"Nov =",r(n,4),"->",r(n),"| Oct =",r(o,4),"->",r(o),"| change =",r(n-o,3))
print("published second set: 5070 3.68 (+0.12), 3060 3.57 (-0.05), Oct 3060 3.62, Oct 5070 3.56 (Guru3D Oct)")
assert r(res["5070"][1])==3.56
assert r(res["5070"][0])==3.68 and r(res["3060"][0])==3.57 and r(res["3060"][1])==3.62
print("== Margins between the top two cards")
print("All Video Cards Nov:",r(3.91-3.74),"| Oct:",r(3.78-3.78))
print("DX12 table Nov:",r(4.06-3.94),"| Oct (implied):",r((4.06-.13)-(3.94+.05)))
print("rescaled Nov:",r(res['5070'][0]-res['3060'][0],3),"| Oct (implied):",r(res['5070'][1]-res['3060'][1],3))
print("== Ratio of second set to All Video Cards values")
print("5070",r(3.68/3.91,3),"3060",r(3.57/3.74,3))
print("== Windows-only hypothesis (all owners on Windows): Windows share 93.57%")
print("5070",r(3.91*.9357,3),"3060",r(3.74*.9357,3),"(published 3.68 / 3.57)")
print("== Other checks")
print("Sept->Oct 5070 (All Video Cards):",r(6.15-3.78),"points;",r((6.15-3.78)/6.15*100,1),"%")
print("Simplified Chinese: Aug",r(31.39-7.42),"Sep 31.39 Oct",r(21.90+0.08),"Nov 21.90; Sep->Oct fall",r(31.39-(21.90+0.08)))
print("Sept 6.15 vs all-OS 5.86; ratio",r(5.86/6.15,3),"; 6.15*0.9505 =",r(6.15*.9505,3))
print("RAM: Sep 16GB 37.82, 32GB 42.22; Oct 16GB",r(37.82+3.60),"(reported 41.42); Oct 32GB",r(42.22-5.16),"; Nov 32GB",r(42.22-5.16+0.32),"(Valve 37.38); Nov 16GB",r(41.42-0.03),"(Valve 41.39)")
print("VRAM Oct 8GB:",r(35.01-8.09),"(wccftech 26.92); OS sum:",r(93.57+4.18+2.25))
print("Overall distribution sum:",r(8.90+90.53+0.37+0.19+0.01+0.00))
print("5070 Windows-table series May-Nov: 3.09 3.29 3.62 3.77 6.15 3.78 3.91; Jun->Jul",r(3.62-3.29),"Jul->Aug",r(3.77-3.62),"Aug->Oct",r(3.78-3.77),"Oct->Nov",r(3.91-3.78))
print("Top-two gap by month (5070 minus 3060, All Video Cards): Jul",r(3.62-3.88),"Aug",r(3.77-3.92),"Sep",r(6.15-3.66),"Oct",r(3.78-3.78),"Nov",r(3.91-3.74))
print("Date math: Oct 7 not used here.")
print("== Sampling illustration, simple random sampling, multinomial: Var(p1-p2)=(p1+p2-(p1-p2)^2)/n")
def se(p1,p2,n): return math.sqrt((p1+p2-(p1-p2)**2)/n)*100
def n_for(p1,p2,k=2): d=p1-p2; return (p1+p2-d*d)/((d/k)**2)
for lab,p1,p2 in (("All Video Cards 3.91 v 3.74",.0391,.0374),("rescaled 3.68 v 3.57",.0368,.0357)):
    print(lab,"gap",r((p1-p2)*100,2),"| n for 2 SE:",round(n_for(p1,p2)),"| SE(points) at n=10k,50k,100k,1M:",[r(se(p1,p2,n),3) for n in (1e4,5e4,1e5,1e6)])
print("Single-share SE at p=3.77%, n=10,000:",r(math.sqrt(.0377*(1-.0377)/1e4)*100,3),"points; Sept jump 2.38 =",r(2.38/(math.sqrt(.0377*(1-.0377)/1e4)*100),1),"SE")
