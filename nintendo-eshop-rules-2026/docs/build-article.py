import base64,os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"
def uri(n): return "data:image/png;base64,"+base64.b64encode(open(D+"images/"+n,"rb").read()).decode()
body=open(D+"docs/article-body.html").read()
for k in ("fig1","fig2","fig3","fig4","table1","table2","table3","table4"):
    tok="@@"+k+"@@"
    assert tok in body,tok
    body=body.replace(tok,uri(k+".png"))
assert "@@" not in body
css=open(D+"../gta6-takedown-notices-2026/docs/build-article.py").read().split('css="""')[1].split('"""')[0]
title="Eight Tests, One Judge: What Nintendo’s New eShop Rules Can and Can’t Measure | Zebonastic"
desc="Nintendo’s reported eShop guidelines target low-effort, misleading and copycat games from January 2027. What the eight tests say, how far the penalties reach, and how much is left to a reviewer’s judgment."
html=f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><style>{css}</style></head><body><main>{body}</main></body></html>'
open(D+"nintendo-eshop-rules.html","w").write(html); print(len(html)//1024,"KB")
