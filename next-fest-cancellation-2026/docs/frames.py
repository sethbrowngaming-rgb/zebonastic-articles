from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
BK=(11,11,11); WH=(252,252,251); OR=(235,104,52); BL=(42,120,214); GR=(82,81,78)
FB="/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FM="/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
O="/home/claude/work/"
def F(p,s): return ImageFont.truetype(p,s)
def wrap(d,t,f,w):
    out=[];cur=""
    for wd in t.split():
        n=(cur+" "+wd).strip()
        if d.textlength(n,font=f)<=w: cur=n
        else: out.append(cur);cur=wd
    out.append(cur);return out
def block(d,t,f,x,y,w,fill,gap=1.15):
    for ln in wrap(d,t,f,w):
        d.text((x,y),ln,font=f,fill=fill); y+=int(f.size*gap)
    return y
def base(bg,fg,label,n):
    im=Image.new("RGB",(W,H),bg);d=ImageDraw.Draw(im)
    d.rectangle([30,30,W-31,H-31],outline=fg,width=10)
    d.rectangle([70,90,70+len(label)*26+40,160],fill=OR); d.text((90,106),label,font=F(FM,34),fill=BK)
    d.text((W-170,H-130),f"{n}/5",font=F(FM,40),fill=fg)
    d.text((70,H-130),"ZEBONASTIC",font=F(FM,40),fill=fg)
    return im,d
im,d=base(BK,WH,"NOV 30, 2026",1)
y=block(d,"VALVE CANCELLED",F(FB,120),70,420,W-140,WH,1.05)
y=block(d,"THE FEBRUARY",F(FB,120),70,y+10,W-140,WH,1.05)
y=block(d,"STEAM NEXT FEST",F(FB,120),70,y+10,W-140,OR,1.05)
d.text((70,y+60),"Feb 22 to Mar 1, 2027",font=F(FM,44),fill=WH)
im.save(O+"f1.png")
im,d=base(WH,BK,"THE REASON",2)
y=block(d,"A SUBSTANTIAL INCREASE IN GAMES",F(FB,84),70,300,W-140,BK,1.08)
d.rectangle([70,y+30,500,y+44],fill=OR)
d.text((70,y+130),"REVIEW WAIT, NOV 3",font=F(FM,44),fill=GR)
d.text((70,y+200),"12",font=F(FB,300),fill=OR)
d.text((470,y+300),"business days",font=F(FB,64),fill=BK)
block(d,"vs a 3 to 5 day target",F(FB,56),70,y+560,W-140,GR)
im.save(O+"f2.png")
im,d=base(BK,WH,"SteamDB",3)
d.text((70,330),"RELEASES",font=F(FM,44),fill=OR)
mx=27286
for i,(g,v,c) in enumerate([("ALL OF 2025",21185,GR),("2026 TO NOV 18",27286,OR)]):
    yy=470+i*420
    d.text((70,yy),g,font=F(FM,40),fill=WH)
    bw=int((W-140)*v/mx*0.92)
    d.rectangle([70,yy+60,70+bw,yy+240],fill=c)
    d.text((90,yy+110),f"{v:,}",font=F(FB,90),fill=BK)
block(d,"Already above all of 2025, with six weeks left",F(FB,52),70,1360,W-140,WH,1.12)
im.save(O+"f3.png")
im,d=base(WH,BK,"IS IT AI?",4)
y=block(d,"VALVE'S POST DOESN'T NAME AI.",F(FB,92),70,300,W-140,BK,1.06)
d.rectangle([70,y+40,W-70,y+360],outline=BK,width=6)
d.text((100,y+65),"FLAGGED GAMES",font=F(FM,44),fill=OR)
block(d,"carry most or all of the net growth in two datasets",F(FB,56),100,y+135,W-200,BK,1.1)
d.rectangle([70,y+420,W-70,y+740],outline=BK,width=6)
d.text((100,y+445),"NOT SHOWN",font=F(FM,44),fill=OR)
block(d,"what is filling the review queue",F(FB,60),100,y+515,W-200,BK,1.1)
im.save(O+"f4.png")
im,d=base(BK,WH,"WHAT'S NEXT",5)
d.text((70,420),"NEXT TARGET",font=F(FM,44),fill=OR)
d.text((70,500),"JUN 14",font=F(FB,230),fill=WH)
d.text((70,780),"2027",font=F(FB,230),fill=WH)
d.text((70,1060),"238 days",font=F(FB,120),fill=OR)
block(d,"since the October Next Fest. Stated aim, not a confirmed date.",F(FB,50),70,1230,W-140,WH,1.12)
d.rectangle([70,1540,W-70,1690],fill=OR)
d.text((100,1578),"READ THE FULL ARTICLE",font=F(FB,66),fill=BK)
im.save(O+"f5.png")
