import os, subprocess, sys
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
subprocess.run([sys.executable,D+"/docs/figures.py"],check=True)
NAMES={"fig1":"fig1-two-thresholds","fig2":"fig3-royalty-line","fig3":"fig2-seat-fees","fig4":"fig4-port-test",
       "table1":"table2-before-after","table2":"table1-revenue-wording","table3":"table3-four-cases","table4":"table4-know-think-dont-know"}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":720,"height":1400},device_scale_factor=2)
    pg.goto("file://"+D+"/docs/figures.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
    for i,n in NAMES.items():
        el=pg.query_selector("#"+i); el.screenshot(path=f"{D}/images/{n}.png")
        over=el.evaluate("""e=>{const R=e.getBoundingClientRect();return [...e.querySelectorAll('text,td,th,h1,p')]
          .filter(c=>{const r=c.getBoundingClientRect();return r.right>R.right-8||r.left<R.left+8||(c.scrollWidth>c.clientWidth+1&&c.clientWidth>0)})
          .map(c=>c.textContent.slice(0,40))}""")
        print(n,int(el.bounding_box()["height"]),"out of bounds:",over)
    b.close()
