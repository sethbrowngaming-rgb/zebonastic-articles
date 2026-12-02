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
im,d=base(BK,WH,"DEC 1, 2026",1)
y=block(d,"XBOX IS REPORTEDLY",F(FB,110),70,420,W-140,WH,1.05)
y=block(d,"CLOSE TO SELLING",F(FB,110),70,y+10,W-140,WH,1.05)
y=block(d,"ARKANE LYON",F(FB,110),70,y+10,W-140,OR,1.05)
d.text((70,y+60),"Source: The Verge, relayed",font=F(FM,44),fill=WH)
im.save(O+"f1.png")
im,d=base(WH,BK,"THE LAW",2)
y=block(d,"FRENCH LAW REQUIRES A BUYER SEARCH",F(FB,84),70,300,W-140,BK,1.08)
d.rectangle([70,y+30,500,y+44],fill=OR)
d.text((70,y+130),"1,000+",font=F(FB,260),fill=OR)
d.text((70,y+450),"employees: search required",font=F(FM,44),fill=BK)
block(d,"Accepting an offer is not required",F(FB,60),70,y+560,W-140,GR)
im.save(O+"f2.png")
im,d=base(BK,WH,"THE CLOCK",3)
d.text((70,330),"REPORTED END DATES",font=F(FM,44),fill=OR)
for i,(g,v,c) in enumerate([("NOV 13 ORIGINAL",130,GR),("DEC 13 REPORTED",160,OR),("END OF DEC REPORTED",178,BL)]):
    yy=470+i*330
    d.text((70,yy),g,font=F(FM,40),fill=WH)
    bw=int((W-140)*v/178*0.92)
    d.rectangle([70,yy+60,70+bw,yy+200],fill=c)
    d.text((90,yy+85),f"day {v}",font=F(FB,70),fill=BK)
block(d,"Days since the July 6 memo. Microsoft confirmed only one month.",F(FB,46),70,1500,W-140,WH,1.12)
im.save(O+"f3.png")
im,d=base(WH,BK,"ONE SOURCE",4)
y=block(d,"FOUR OUTLETS. ONE REPORT.",F(FB,100),70,300,W-140,BK,1.06)
d.rectangle([70,y+40,W-70,y+360],outline=BK,width=6)
d.text((100,y+65),"NOT NAMED",font=F(FM,44),fill=OR)
block(d,"the buyer",F(FB,80),100,y+135,W-200,BK,1.1)
d.rectangle([70,y+420,W-70,y+740],outline=BK,width=6)
d.text((100,y+445),"NOT SIGNED",font=F(FM,44),fill=OR)
block(d,"consultation unfinished",F(FB,70),100,y+515,W-200,BK,1.1)
im.save(O+"f4.png")
im,d=base(BK,WH,"BLADE",5)
d.text((70,420),"STATUS IS DISPUTED",font=F(FM,44),fill=OR)
d.text((70,500),"GOING FINE",font=F(FB,140),fill=WH)
d.text((70,680),"vs",font=F(FB,100),fill=OR)
d.text((70,820),"YEARS LEFT",font=F(FB,140),fill=WH)
block(d,"Union says one. Sources close to the studio say the other.",F(FB,50),70,1060,W-140,WH,1.12)
d.rectangle([70,1540,W-70,1690],fill=OR)
d.text((100,1578),"READ THE FULL ARTICLE",font=F(FB,66),fill=BK)
im.save(O+"f5.png")
