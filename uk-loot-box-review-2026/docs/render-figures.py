import os
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES={"fig1":"fig1-timeline","fig2":"fig2-two-surveys","fig3":"fig3-thirteen-games","fig4":"fig4-parents",
       "table1":"table1-four-point-plan","table2":"table2-three-studies","table3":"table3-explanations","table4":"table4-know-think-dont-know"}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
    pg=b.new_page(viewport={"width":860,"height":1400},device_scale_factor=2)
    pg.goto("file://"+D+"/docs/figures.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
    print("fonts loaded:",pg.evaluate("[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+' '+f.weight)"))
    for i,n in NAMES.items():
        el=pg.query_selector("#"+i)
        el.screenshot(path=f"{D}/images/{n}.png")
        over=el.evaluate("e=>[...e.querySelectorAll('*')].filter(c=>c.children.length===0&&c.scrollWidth>c.clientWidth+1).map(c=>c.textContent.slice(0,30))")
        # overlap check for timeline labels
        print(n,int(el.bounding_box()["height"]),"overflow:",over)
    ov=pg.evaluate("""()=>{const r=[...document.querySelectorAll('#tl .ev')].map(e=>e.getBoundingClientRect());let o=[];
      for(let i=0;i<r.length;i++)for(let j=i+1;j<r.length;j++){const a=r[i],b=r[j];if(a.left<b.right&&b.left<a.right&&a.top<b.bottom&&b.top<a.bottom)o.push([i,j])}return o}""")
    print("timeline label overlaps:",ov)
    b.close()
