from playwright.sync_api import sync_playwright
D="/home/claude/zebonastic-articles/xbox-dev-overhaul-2026/"
names={"table1":"table1-announcements.png","table2":"table2-secondary-vs-primary.png","table3":"table3-interpretations.png","table4":"table4-know-think-dont-know.png"}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1300,"height":900},device_scale_factor=2)
    pg.goto("file://"+D+"docs/tables.html")
    for k,v in names.items():
        pg.locator("#"+k).screenshot(path=D+"images/"+v)
    b.close()
print("tables ok")
