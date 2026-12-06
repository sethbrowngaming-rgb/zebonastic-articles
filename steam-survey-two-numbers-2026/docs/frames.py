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
# 1
im,d=base(BK,WH,"NOV 2026 SURVEY",1)
y=block(d,"STEAM'S SURVEY",F(FB,110),70,420,W-140,WH,1.05)
y=block(d,"RANKS THE",F(FB,110),70,y+10,W-140,WH,1.05)
y=block(d,"RTX 5070",F(FB,170),70,y+20,W-140,OR,1.05)
y=block(d,"FIRST",F(FB,170),70,y+10,W-140,OR,1.05)
d.text((70,y+70),"Source: Valve survey pages",font=F(FM,44),fill=WH)
im.save(O+"f1.png")
# 2
im,d=base(WH,BK,"TWO NUMBERS",2)
d.text((70,300),"VALVE'S PAGE",font=F(FM,46),fill=GR)
d.text((70,370),"3.91 vs 3.74",font=F(FB,150),fill=BK)
d.text((70,590),"RTX 5070  vs  RTX 3060",font=F(FM,44),fill=BK)
d.rectangle([70,720,W-70,732],fill=BK)
d.text((70,800),"OTHER OUTLETS PRINTED",font=F(FM,46),fill=GR)
d.text((70,870),"3.68 vs 3.57",font=F(FB,150),fill=OR)
y=block(d,"Same month. Same two cards.",F(FB,62),70,1140,W-140,BK)
block(d,"Which Valve view the second set came from: not stated.",F(FB,50),70,y+30,W-140,GR)
im.save(O+"f2.png")
# 3
im,d=base(BK,WH,"THE RANKING",3)
y=block(d,"EVERY SET",F(FB,120),70,380,W-140,WH,1.05)
y=block(d,"PUTS THE 5070",F(FB,120),70,y+10,W-140,WH,1.05)
y=block(d,"AHEAD",F(FB,120),70,y+10,W-140,OR,1.05)
d.text((70,y+70),"LEAD: 0.11 TO 0.17 POINTS",font=F(FM,52),fill=WH)
d.rectangle([70,y+190,W-70,y+420],outline=WH,width=6)
block(d,"Which view each outlet used: not established by the sources",F(FB,54),100,y+225,W-200,WH,1.15)
im.save(O+"f3.png")
# 4
im,d=base(WH,BK,"LANGUAGE MIX",4)
d.text((70,280),"SIMPLIFIED CHINESE CLIENT SHARE",font=F(FM,38),fill=GR)
d.text((70,336),"AND THE 5070'S SHARE",font=F(FM,38),fill=GR)
rows=[("FEB","54.60%","9.42%",OR),("SEP","31.39%","6.15%",OR),("NOV","21.90%","3.91%",BL)]
y=470
for m,a,b,c in rows:
    d.rectangle([70,y,W-70,y+240],outline=BK,width=6)
    d.rectangle([70,y,70+8*3+14,y+240],fill=c)
    d.text((130,y+28),m,font=F(FB,64),fill=BK)
    d.text((330,y+20),a,font=F(FB,84),fill=BK)
    d.text((330,y+130),"language share",font=F(FM,32),fill=GR)
    d.text((720,y+20),b,font=F(FB,84),fill=c)
    d.text((720,y+130),"5070 share",font=F(FM,32),fill=GR)
    y+=290
y=block(d,"An association across five months. Not a proven cause.",F(FB,56),70,y+50,W-140,BK)
im.save(O+"f4.png")
# 5
im,d=base(BK,WH,"UNKNOWN",5)
y=block(d,"SAMPLE SIZE:",F(FB,120),70,420,W-140,WH,1.05)
y=block(d,"NOT PUBLISHED",F(FB,120),70,y+10,W-140,OR,1.05)
block(d,"How much a lead this small means is unknown.",F(FB,62),70,y+70,W-140,WH,1.15)
d.rectangle([70,1540,W-70,1690],fill=OR)
d.text((100,1578),"READ THE FULL ARTICLE",font=F(FB,66),fill=BK)
im.save(O+"f5.png")
print("frames ok")
