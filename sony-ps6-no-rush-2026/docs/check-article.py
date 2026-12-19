"""Opens the built article in Chrome with all network blocked and checks that every image still displays."""
import os
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S=os.environ.get("SHOTS","/tmp"); os.makedirs(S,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    for w in (1000,390):
        ctx=b.new_context(viewport={"width":w,"height":1200}); pg=ctx.new_page()
        ext=[]
        def block(route):
            ext.append(route.request.url); route.abort()
        pg.route(lambda u: u.startswith("http"), block)
        pg.goto("file://"+D+"/sony-ceo-ps6-interview-vs-headlines.html"); pg.wait_for_load_state("load")
        r=pg.evaluate("()=>[...document.images].map(i=>[i.complete,i.naturalWidth,(i.alt||'').length,i.src.startsWith('data:')])")
        print(f"[{w}px] {len(r)} images; broken or non-embedded:",[x for x in r if not x[0] or x[1]==0 or x[2]<20 or not x[3]])
        print("  external requests on load:",ext)
        print("  horizontal overflow:",pg.evaluate("document.documentElement.scrollWidth>window.innerWidth"))
        pg.screenshot(path=f"{S}/article-{w}.png",full_page=True)
        if w==1000:
            print("  anchors without target:",pg.evaluate("()=>[...document.querySelectorAll('a[href^=\"#s\"]')].filter(a=>!document.querySelector(a.getAttribute('href'))).map(a=>a.getAttribute('href'))"))
            print("  sources never cited:",pg.evaluate("()=>[...document.querySelectorAll('.sources li')].map(l=>l.id).filter(id=>!document.querySelector('main a[href=\"#'+id+'\"]'))"))
            print("  html tables:",pg.evaluate("document.querySelectorAll('table').length"))
            print("  words:",pg.evaluate("document.body.innerText.split(/\\s+/).length"))
        ctx.close()
    b.close()
