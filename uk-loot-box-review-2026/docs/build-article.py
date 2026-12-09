import base64,os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"
def uri(n): return "data:image/png;base64,"+base64.b64encode(open(D+"images/"+n,"rb").read()).decode()
body=open(D+"docs/article-body.html").read()
m={"@@fig1@@":"fig1-timeline.png","@@fig2@@":"fig2-two-surveys.png","@@fig3@@":"fig3-thirteen-games.png",
   "@@fig4@@":"fig4-parents.png","@@table1@@":"table1-four-point-plan.png","@@table2@@":"table2-three-studies.png",
   "@@table3@@":"table3-explanations.png","@@table4@@":"table4-know-think-dont-know.png"}
for k,n in m.items():
    assert k in body,k
    body=body.replace(k,uri(n))
assert "@@" not in body
css="""
*{box-sizing:border-box}body{margin:0;background:#faf9f5;color:#2b281d;font:18px/1.62 Lora,Georgia,"Times New Roman",serif}
main{max-width:860px;margin:0 auto;padding:32px 20px 80px}
.kicker{font:700 13px/1 "Courier New",monospace;letter-spacing:.12em;color:#6b6652;margin:0 0 14px}
h1{font:700 clamp(29px,5vw,44px)/1.12 Poppins,Helvetica,Arial,sans-serif;margin:0 0 18px;border-bottom:6px solid #3d3929;padding-bottom:18px}
.dek{font:19px/1.5 Poppins,Helvetica,Arial,sans-serif;border-left:8px solid #d97757;padding-left:16px;margin:0 0 34px}
h2{font:700 23px/1.25 Poppins,Helvetica,Arial,sans-serif;margin:46px 0 14px;padding:9px 13px;background:#3d3929;color:#faf9f5}
h3{font:700 19px/1.35 Poppins,Helvetica,Arial,sans-serif;margin:28px 0 8px}
.tag{font:700 11px "Courier New",monospace;letter-spacing:.06em;border:2px solid #3d3929;padding:1px 6px;margin-right:7px;background:#fff;white-space:nowrap}
figure{margin:26px 0;border:3px solid #3d3929;padding:8px;background:#faf9f5}figure img{display:block;width:100%;height:auto}
figcaption{font:14px/1.45 Helvetica,Arial,sans-serif;color:#6b6652;margin-top:8px}
a{color:#2b281d;text-decoration-color:#d97757;text-decoration-thickness:2px}a[href^="#s"]{font:12px Helvetica,Arial,sans-serif;vertical-align:super;line-height:0;margin-left:1px}
.sources{font:15px/1.5 Helvetica,Arial,sans-serif;padding-left:26px}.sources li{margin-bottom:8px;overflow-wrap:anywhere}
.srcnote{font:14px/1.45 Helvetica,Arial,sans-serif;color:#6b6652}
li{margin-bottom:8px}
"""
title="Not Fully Effective: What the UK&#x27;s Loot Box Study Found, and What Its 45% Can&#x27;t Tell You | Zebonastic"
desc="The UK government&#x27;s December 2026 loot box research found self-declared age checks, incomplete odds and controls that depend on parents. What it shows, and why its 45% headline is not a national rate."
html=f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><style>{css}</style></head><body><main>{body}</main></body></html>'
open(D+"uk-loot-box-review.html","w").write(html); print(len(html)//1024,"KB")
