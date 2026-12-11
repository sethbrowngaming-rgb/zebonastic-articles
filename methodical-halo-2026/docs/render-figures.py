import os
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES={"fig1":"fig1-timeline","fig2":"fig2-release-gaps","fig3":"fig3-four-studios",
       "table1":"table1-said-reported-missing","table2":"table2-four-readings","table3":"table3-know-think-dont-know"}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
    pg=b.new_page(viewport={"width":860,"height":1400},device_scale_factor=2)
    pg.goto("file://"+D+"/docs/figures.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
    print("fonts loaded:",pg.evaluate("[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+' '+f.weight)"))
    for i,n in NAMES.items():
        el=pg.query_selector("#"+i)
        el.screenshot(path=f"{D}/images/{n}.png")
        over=el.evaluate("e=>[...e.querySelectorAll('*')].filter(c=>c.children.length===0&&c.scrollWidth>c.clientWidth+1).map(c=>c.textContent.slice(0,30))")
        print(n,int(el.bounding_box()["height"]),"overflow:",over)
    # gantt labels must stay inside the chart and not overlap bars' text
    print("gantt text out of bounds:",pg.evaluate("""()=>{const g=document.getElementById('gantt').getBoundingClientRect();
      return [...document.querySelectorAll('#gantt .gt,#gantt .gx')].filter(e=>{const r=e.getBoundingClientRect();return r.left<g.left-1||r.right>g.right+1}).map(e=>e.textContent)}"""))
    print("gap labels out of bounds:",pg.evaluate("""()=>[...document.querySelectorAll('#gaps .bar')].filter(b=>{const v=b.querySelector('.v').getBoundingClientRect();return v.right>b.getBoundingClientRect().right+30}).length"""))
    b.close()
