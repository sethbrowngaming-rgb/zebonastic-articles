"""Vertical short: 1080x1920 type-led frames revealed in steps, Kokoro narration, synthesized music."""
import os, subprocess
import numpy as np, soundfile as sf, scipy.signal as ss
from PIL import Image, ImageDraw, ImageFont

D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O="/home/claude/work/gp/"; os.makedirs(O,exist_ok=True)
W,H=1080,1920
CREAM=(250,249,245); INK=(61,57,41); DARK=(38,35,25); TC=(217,119,87); MUTE=(107,102,82); PALE=(190,186,170)
FB="/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FM="/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
def F(p,s): return ImageFont.truetype(p,s)
M=80; CW=W-2*M

def lines(d,text,font,w):
    out=[""]
    for word in text.split():
        t=(out[-1]+" "+word).strip()
        if d.textlength(t,font=font)<=w: out[-1]=t
        else: out.append(word)
    return [l for l in out if l]

def para(d,text,y,size,fill,x=M,w=CW,font=FB,gap=1.18):
    f=F(font,size)
    for l in lines(d,text,f,w):
        assert d.textlength(l,font=f)<=w+1, l
        d.text((x,y),l,font=f,fill=fill); y+=int(size*gap)
    return y

def base(dark,label,n):
    bg,fg=(DARK,CREAM) if dark else (CREAM,INK)
    im=Image.new("RGB",(W,H),bg); d=ImageDraw.Draw(im)
    f=F(FM,34)
    d.rectangle([M,150,M+int(d.textlength(label,font=f))+44,220],fill=fg)
    d.text((M+22,166),label,font=f,fill=bg)
    d.text((M,H-150),"ZEBONASTIC",font=F(FM,36),fill=fg)
    d.text((W-M-90,H-150),f"{n}/5",font=F(FM,36),fill=fg)
    return im,d,fg

def row(d,y,name,status,new,star=False):
    d.rectangle([M,y,W-M,y+250],outline=INK,width=6)
    d.text((M+40,y+40),name,font=F(FB,66),fill=INK)
    if new:
        d.rectangle([M+40,y+140,W-M-40,y+220],fill=TC)
        d.text((M+62,y+155),status+("*" if star else ""),font=F(FM,42),fill=DARK)
    else:
        d.rectangle([M+40,y+140,W-M-40,y+220],fill=INK)
        d.text((M+62,y+155),status,font=F(FM,42),fill=CREAM)

# each scene: (dark, label, [step functions drawn cumulatively], [relative start of each step])
def s1a(d,fg):
    para(d,"Google Play developers:",330,64,MUTE)
    y=para(d,"DECLARE BY",540,128,fg); para(d,"FEB 1, 2027",y,150,fg)
def s1b(d,fg):
    d.rectangle([M,1060,W-M,1210],fill=TC); d.text((M+40,1090),"TRADER",font=F(FB,74),fill=DARK)
    d.text((M,1240),"or",font=F(FB,56),fill=MUTE)
    d.rectangle([M,1340,W-M,1490],outline=fg,width=8); d.text((M+40,1370),"NON-TRADER",font=F(FB,74),fill=fg)
def s2a(d,fg):
    para(d,"FROM MARCH 1, 2027",360,66,PALE)
    y=para(d,"PHONE",540,190,TC); y=para(d,"+ ADDRESS",y,150,TC)
def s2b(d,fg):
    y=para(d,"Shown for individual traders",1100,68,fg)
    para(d,"To users everywhere",y+40,68,fg)
def s3a(d,fg):
    para(d,"SELL APPS OR IN-APP ITEMS?",330,92,fg)
def s3b(d,fg): row(d,700,"ADDRESS","ALREADY REQUIRED",False)
def s3c(d,fg):
    row(d,1000,"PHONE NUMBER","NEW IN 2027",True)
    para(d,"Personal accounts",1320,46,MUTE)
def s4a(d,fg):
    y=para(d,"ADS ONLY, DECLARING AS A TRADER?",300,88,fg)
def s4b(d,fg):
    row(d,740,"ADDRESS","APPEARS NEW",True,True); row(d,1040,"PHONE NUMBER","APPEARS NEW",True,True)
def s4c(d,fg):
    para(d,"*My reading of Google's help pages, not a Google statement",1350,48,MUTE)
def s5a(d,fg):
    y=para(d,"EU AND UK RULES",330,86,fg); para(d,"call for seller contact details there",y+20,60,PALE)
def s5b(d,fg):
    y=para(d,"WHY EVERYWHERE?",720,82,fg); para(d,"NOT ESTABLISHED",y+10,92,TC)
def s5c(d,fg):
    d.rectangle([M,1230,W-M,1400],fill=TC)
    d.text((M+36,1275),"FULL ARTICLE BELOW",font=F(FB,62),fill=DARK)
    para(d,"Not legal advice.",1470,48,PALE)

scenes=[
 (False,"TRADER STATUS",[s1a,s1b],[0,0.55]),
 (True ,"WHAT APPEARS",[s2a,s2b],[0,0.55]),
 (False,"PAID SELLERS",[s3a,s3b,s3c],[0,0.40,0.75]),
 (False,"AD-FUNDED",[s4a,s4b,s4c],[0,0.40,0.65]),
 (True ,"OPEN QUESTION",[s5a,s5b,s5c],[0,0.30,0.70]),
]

SR=44100
nar=[]; durs=[]
for i in range(1,6):
    a,sr=sf.read(f"/home/claude/work/gp-n{i}.wav")
    if sr!=SR: a=ss.resample_poly(a,SR,sr)
    nar.append(a); durs.append(round((len(a)/SR+0.15+0.45)*30)/30)
print("scene seconds",[round(x,2) for x in durs],"total",round(sum(durs),2))
assert sum(durs)<60

# frames and segments
segs=[]
for n,((dark,label,steps,starts),dur) in enumerate(zip(scenes,durs),1):
    total=round(dur*30); marks=[round(s*total) for s in starts]+[total]
    for k in range(len(steps)):
        im,d,fg=base(dark,label,n)
        for fn in steps[:k+1]: fn(d,fg)
        png=f"{O}f{n}-{k}.png"; im.save(png)
        seg=f"{O}s{n}-{k}.mp4"; frames=marks[k+1]-marks[k]
        subprocess.run(["ffmpeg","-y","-v","error","-loop","1","-framerate","30","-i",png,"-frames:v",str(frames),
                        "-vf","format=yuv420p","-c:v","libx264","-crf","18","-preset","veryfast","-r","30",seg],check=True)
        segs.append(seg)

# audio
parts=[]
for a,dur in zip(nar,durs):
    t=np.zeros(int(round(dur*SR))); s=int(0.15*SR); t[s:s+len(a)]=a/np.max(np.abs(a))*0.9; parts.append(t)
voice=np.concatenate(parts); T=len(voice)/SR; t=np.arange(len(voice))/SR
def sine(f,amp): return amp*np.sin(2*np.pi*f*t)
pad=sine(55,.5)+sine(82.41,.32)+sine(110,.28)+sine(130.81,.2)+sine(164.81,.14)
pad*=0.75+0.25*np.sin(2*np.pi*t/8)
beat=60/84; ph=(t%beat)/beat
pulse=np.sin(2*np.pi*55*t)*np.exp(-ph*7)*0.9
hat=np.random.RandomState(7).randn(len(t))*np.exp(-(((t%(beat/2))/(beat/2))*30))*0.05
music=pad*0.5+pulse*0.5+hat
music/=np.max(np.abs(music)); music*=0.13
music*=np.clip(np.minimum(t/1.5,(T-t)/2.0),0,1)
mix=voice+music; mix/=max(1,np.max(np.abs(mix))/0.97)
sf.write(O+"mix.wav",mix,SR); sf.write(O+"music-only.wav",music,SR)

open(O+"list.txt","w").write("".join(f"file '{s}'\n" for s in segs))
subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",O+"list.txt","-c","copy",O+"v.mp4"],check=True)
out=D+"/video/google-play-trader-address-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"v.mp4","-i",O+"mix.wav","-map","0:v","-map","1:a","-c:v","copy",
                "-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",out],check=True)
print("wrote",out)
