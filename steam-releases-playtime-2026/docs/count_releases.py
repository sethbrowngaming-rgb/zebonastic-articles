"""Count games listed on the Steam store by release date, using the public store search.
Search is sorted newest first; for each date we find the position where the date is crossed."""
import json,re,time,urllib.request,datetime as dt,sys
URL="https://store.steampowered.com/search/results/?query&start={}&count=50&sort_by=Released_DESC&category1=998&infinite=1&cc=us&l=english"
cache={}; total=None; nreq=0
def pdate(s):
    for f in("%b %d, %Y","%d %b, %Y","%b %Y"):
        try: return dt.datetime.strptime(s,f).date()
        except ValueError: pass
    return None
def page(start):
    global total,nreq
    start=start//50*50
    if start in cache: return cache[start]
    for a in range(5):
        try:
            r=urllib.request.Request(URL.format(start),headers={"User-Agent":"Mozilla/5.0"})
            d=json.load(urllib.request.urlopen(r,timeout=40)); nreq+=1; break
        except Exception as e:
            print("retry",start,e,flush=True); time.sleep(20*(a+1))
    if total is None: total=d["total_count"]
    rows=[pdate(x.strip()) for x in re.findall(r'search_released[^>]*>([^<]*)<',d["results_html"])]
    cache[start]=rows; time.sleep(1.5); return rows
def newer_than_or_on(day):
    """number of listed games with release date >= day"""
    lo,hi=0,total//50
    while lo<hi:
        mid=(lo+hi)//2
        rows=[x for x in page(mid*50) if x]
        if not rows: lo=mid+1; continue
        if rows[-1]<day: hi=mid
        else: lo=mid+1
    rows=page(lo*50); n=sum(1 for x in rows if x and x>=day)
    return lo*50+n
page(0); print("total",total,flush=True)
days=[dt.date(y,1,1) for y in range(2018,2025)]
days+=[dt.date(y,m,1) for y in(2025,2026) for m in range(1,13)]+[dt.date(2027,1,1)]
days+=[dt.date(y,12,15) for y in(2022,2023,2024,2025,2026)]
out={}
for d in sorted(days,reverse=True):
    out[d.isoformat()]=newer_than_or_on(d); print(d,out[d.isoformat()],"req",nreq,flush=True)
json.dump({"run":dt.datetime.now().isoformat(),"total":total,"on_or_after":out},open("steam_counts.json","w"),indent=1)
ks=sorted(out)
for y in range(2018,2027): print(y,out[f"{y}-01-01"]-out[f"{y+1}-01-01"])
for y in(2025,2026):
    b=[out[f"{y}-{m:02d}-01"] for m in range(1,13)]+[out[f"{y+1}-01-01"]]
    print(y,[b[i]-b[i+1] for i in range(12)])
