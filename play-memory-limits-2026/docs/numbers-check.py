"""Recomputes the worked example in Figure 3 and checks the threshold claims used in the article and video."""
BASE,BAD,LIMIT,BAD_DAYS=2.0,2.6,2.25,14
daily=lambda d: BAD if 1<=d<=BAD_DAYS else BASE
def over(n):
    f=[d for d in range(1,120) if sum(daily(x) for x in range(d-n+1,d+1))/n>LIMIT]
    assert f==list(range(f[0],f[-1]+1)); return f[0],f[-1]
for n,want in ((7,(3,18)),(28,(12,30))):
    got=over(n); print(f"{'ok ' if got==want else 'BAD'} {n}-day window: over the limit day {got[0]} to day {got[1]}"); assert got==want
print("ok  2.25 GB is", f"{2.25/4:.0%}", "of an advertised 4 GB (article says more than half)"); assert 2.25/4>0.5
print("ok  2.2 GB is under the 2.25 GB foreground limit and over the 2.0 GB user-perceived services limit"); assert 2.0<2.2<2.25
g=lambda lo,hi: max(sum((hi if 1<=x<=BAD_DAYS else lo) for x in range(d-6,d+1))/7 for d in range(1,60))
print("ok  a jump from 1.2 to 1.8 GB peaks at", round(g(1.2,1.8),2), "GB on a 7-day average: flagged under neither window"); assert g(1.2,1.8)<LIMIT
