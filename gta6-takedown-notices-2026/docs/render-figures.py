"""Screenshots each #id element of figures.html to ../images/<id>.png (Playwright + system Chrome, 2x)."""
import os, sys
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, "..", "images"); os.makedirs(OUT, exist_ok=True)
IDS = ["fig1","fig2","fig3","fig4","table1","table2","table3","table4"]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 720, "height": 1000}, device_scale_factor=2)
    pg.goto("file://" + D + "/figures.html"); pg.wait_for_timeout(600)
    for i in IDS:
        pg.locator("#" + i).screenshot(path=os.path.join(OUT, i + ".png"))
        print("rendered", i)
    b.close()
