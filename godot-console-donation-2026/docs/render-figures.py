import os
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES={"fig1":"fig1-what-changes","fig2":"fig2-w4-prices","fig3":"fig3-routes-today","fig4":"fig4-timeline",
       "table1":"table1-three-pages","table2":"table2-barriers","table3":"table3-engines","table4":"table4-why-donate"}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1000,"height":1400},device_scale_factor=2)
    pg.goto("file://"+D+"/docs/figures.html"); pg.evaluate("document.fonts.ready")
    for i,n in NAMES.items():
        el=pg.query_selector("#"+i)
        el.screenshot(path=f"{D}/images/{n}.png")
        over=el.evaluate("e=>[...e.querySelectorAll('td,th,.t,.d,.tx,.st,.k,.gap>div')].filter(c=>c.scrollWidth>c.clientWidth+1).length")
        print(n,el.bounding_box()["height"],"overflowing cells:",over)
    b.close()
