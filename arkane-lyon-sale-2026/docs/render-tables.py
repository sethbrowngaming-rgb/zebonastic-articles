from playwright.sync_api import sync_playwright
D="/home/claude/zebonastic-articles/arkane-lyon-sale-2026/"
names={"table1":"table1-dec1-report.png","table2":"table2-blade-accounts.png","table3":"table3-other-studios.png","table4":"table4-explanations.png","table5":"table5-know-think-dont-know.png"}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1300,"height":900},device_scale_factor=2)
    pg.goto("file://"+D+"docs/tables.html")
    for k,v in names.items():
        pg.locator("#"+k).screenshot(path=D+"images/"+v)
    b.close()
print("tables ok")
