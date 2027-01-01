"""Opens the built article with the web blocked; checks every image, alt text, citation and layout. Saves screenshots to argv[1]."""
import os,sys
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace("\\","/"); S=sys.argv[1]; F=sys.argv[2] if len(sys.argv)>2 else "more-games-less-playtime.html"; PRE="data:image/png" if "paste" in F else "images/"
with sync_playwright() as p:
    b=p.chromium.launch()
    for w in (1000,390):
        pg=b.new_page(viewport={"width":w,"height":1200}); ext=[]
        pg.route(lambda u:u.startswith("http"),lambda r:(ext.append(r.request.url),r.abort()))
        pg.goto("file:///"+D+"/"+F); pg.wait_for_load_state("load")
        im=pg.evaluate("()=>[...document.images].map(i=>({src:i.getAttribute('src').slice(0,40),ok:i.complete&&i.naturalWidth>0,w:i.naturalWidth,alt:(i.alt||'').length}))")
        bad=[i for i in im if not i["ok"] or i["alt"]<20 or not i["src"].startswith(PRE)]
        print(f"[{w}px] images {len(im)} loaded {sum(i['ok'] for i in im)} problems {bad}; web requests {ext}; overflow",pg.evaluate("document.documentElement.scrollWidth>window.innerWidth"))
        if w==1000:
            print("cites with no source",pg.evaluate("()=>[...document.querySelectorAll('a.cite')].filter(a=>!document.querySelector(a.getAttribute('href'))).length"),
                  "| sources never cited",pg.evaluate("()=>[...document.querySelectorAll('.sources li')].map(l=>l.id).filter(i=>!document.querySelector('a.cite[href=\"#'+i+'\"]'))"),
                  "| html tables",pg.evaluate("document.querySelectorAll('table').length"),"| words",pg.evaluate("document.querySelector('main').innerText.split(/\\s+/).length"))
        pg.screenshot(path=f"{S}/{F[:-5]}-{w}.png",full_page=True); pg.close()
    b.close()
