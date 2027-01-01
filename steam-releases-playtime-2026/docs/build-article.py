"""Builds the article page from article-body.html, plus a one-file copy with the images inside it."""
import base64,os,re
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"
body=open(D+"docs/article-body.html",encoding="utf-8").read()
body=re.sub(r'<a href="#s(\d+)">(\d+)</a>',r'<a class="cite" href="#s\1">[\2]</a>',body)
for n in re.findall(r'src="([^"]+)"',body): assert n.startswith("images/") and os.path.exists(D+n),n
css='''*{box-sizing:border-box}body{margin:0;background:#faf9f5;color:#2b281d;font:18px/1.62 Lora,Georgia,"Times New Roman",serif}
main{max-width:860px;margin:0 auto;padding:32px 20px 80px}
.kicker{font:700 13px/1 "Courier New",monospace;letter-spacing:.12em;color:#6b6652;margin:0 0 14px}
h1{font:700 clamp(29px,5vw,44px)/1.12 Poppins,Helvetica,Arial,sans-serif;margin:0 0 18px;border-bottom:6px solid #3d3929;padding-bottom:18px}
.dek{font:19px/1.5 Poppins,Helvetica,Arial,sans-serif;border-left:8px solid #d97757;padding-left:16px;margin:0 0 34px}
h2{font:700 23px/1.25 Poppins,Helvetica,Arial,sans-serif;margin:46px 0 14px;padding:9px 13px;background:#3d3929;color:#faf9f5}
h3{font:700 19px/1.35 Poppins,Helvetica,Arial,sans-serif;margin:28px 0 8px}
.tag{font:700 11px "Courier New",monospace;letter-spacing:.06em;border:2px solid #3d3929;padding:1px 6px;margin-right:7px;background:#fff;white-space:nowrap}
figure{margin:26px 0;border:3px solid #3d3929;padding:8px;background:#faf9f5}figure img{display:block;width:100%;height:auto}
figcaption{font:14px/1.45 Helvetica,Arial,sans-serif;color:#6b6652;margin-top:8px}
a{color:#2b281d;text-decoration-color:#d97757;text-decoration-thickness:2px}a.cite{font:12px Helvetica,Arial,sans-serif;vertical-align:super;line-height:0;margin-left:1px;text-decoration:none;color:#9a4a2f}
.sources{font:15px/1.5 Helvetica,Arial,sans-serif;padding-left:26px}.sources li{margin-bottom:8px;overflow-wrap:anywhere}
li{margin-bottom:8px}'''
title="More Games, Less Playtime: Do Steam’s Two 2026 Numbers Belong Together? | Zebonastic"
desc="Steam releases rose 71% in 2026 and new games’ share of playtime fell from 14% to 10%. I checked five years of Valve’s figures. Both numbers hold up. The link between them is not shown."
html=f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><style>{css}</style></head><body><main>{body}</main></body></html>'
# Two copies: the repo page points at images/, and the paste copy carries the images inside its code for use on other sites.
open(D+"more-games-less-playtime.html","w",encoding="utf-8").write(html)
paste=re.sub(r'src="(images/[^"]+)"',lambda m:'src="data:image/png;base64,'+base64.b64encode(open(D+m[1],"rb").read()).decode()+'"',html)
assert 'src="images/' not in paste
open(D+"more-games-less-playtime-paste.html","w",encoding="utf-8").write(paste); print("page",len(html)//1024,"KB, paste copy",len(paste)//1024,"KB")
