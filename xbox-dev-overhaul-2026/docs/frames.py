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
im,d=base(BK,WH,"DEC 2, 2026",1)
y=block(d,"XBOX REMOVED",F(FB,120),70,420,W-140,WH,1.05)
y=block(d,"CONCEPT",F(FB,120),70,y+10,W-140,OR,1.05)
y=block(d,"APPROVAL",F(FB,120),70,y+10,W-140,OR,1.05)
d.text((70,y+60),"Source: Xbox Wire post",font=F(FM,44),fill=WH)
im.save(O+"f1.png")
im,d=base(WH,BK,"THE NUMBER",2)
d.text((70,330),"SAVES UP TO",font=F(FM,48),fill=BK)
d.text((70,420),"14",font=F(FB,420),fill=OR)
d.text((70,900),"business days",font=F(FB,90),fill=BK)
y=block(d,"Xbox's claim. No baseline given.",F(FB,60),70,1100,W-140,GR)
block(d,"Certification and other checks remain.",F(FB,60),70,y+30,W-140,BK)
im.save(O+"f2.png")
im,d=base(BK,WH,"DEVKIT",3)
y=block(d,"RETAIL CONSOLE",F(FB,110),70,380,W-140,WH,1.05)
y=block(d,"AS A DEVKIT",F(FB,110),70,y+10,W-140,OR,1.05)
d.text((70,y+80),"ID@Xbox members only",font=F(FM,48),fill=WH)
block(d,"Fees and limits: not stated",F(FB,64),70,y+200,W-140,BL if False else WH)
im.save(O+"f3.png")
im,d=base(WH,BK,"PLAYTEST",4)
d.text((70,330),"UP TO",font=F(FM,48),fill=BK)
d.text((70,420),"10,000",font=F(FB,250),fill=OR)
y=block(d,"players per private build, without certification",F(FB,70),70,780,W-140,BK,1.1)
d.rectangle([70,y+60,W-70,y+260],outline=BK,width=6)
d.text((100,y+110),"Review codes start Dec 4",font=F(FB,64),fill=BK)
im.save(O+"f4.png")
im,d=base(BK,WH,"UNKNOWN",5)
d.text((70,420),"WILL IT WORK?",font=F(FB,130),fill=WH)
y=block(d,"One studio reported no devkits in Dec 2025. No data yet on whether this fixes that.",F(FB,58),70,640,W-140,WH,1.15)
d.rectangle([70,1540,W-70,1690],fill=OR)
d.text((100,1578),"READ THE FULL ARTICLE",font=F(FB,66),fill=BK)
im.save(O+"f5.png")
