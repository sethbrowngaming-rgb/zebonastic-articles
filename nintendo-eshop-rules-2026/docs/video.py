"""Vertical short: 1080x1920 type-led frames, each element revealed on its spoken cue,
Kokoro narration, synthesized music."""
import os, subprocess
import numpy as np, soundfile as sf, scipy.signal as ss
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro

D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O="/home/claude/work/es/"; os.makedirs(O,exist_ok=True)
W,H,FPS,SR=1080,1920,30,44100
CREAM=(250,249,245); INK=(61,57,41); DARK=(38,35,25); TC=(217,119,87); MUTE=(107,102,82); PALE=(190,186,170)
FB="/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FM="/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
def F(p,s): return ImageFont.truetype(p,s)
M=80; CW=W-2*M

def text(d,s,x,y,size,fill,font=FB,maxw=None):
    f=F(font,size)
    assert d.textlength(s,font=f)<=(maxw or W-M-x)+1,(s,d.textlength(s,font=f))
    d.text((x,y),s,font=f,fill=fill)
def block(d,y,h,fill=None,outline=None):
    d.rectangle([M,y,W-M,y+h],fill=fill,outline=outline,width=8 if outline else 1)

# ---- scene steps: each draws only its own new element
def s1a(d,fg):
    text(d,"NINTENDO’S",M,290,120,fg); text(d,"NEW ESHOP",M,430,120,fg); text(d,"RULES",M,570,120,fg)
    block(d,780,400,fill=TC); text(d,"8 TESTS",M+40,840,200,DARK)
    text(d,"for “low-effort” games",M,1215,48,MUTE,FM)
def s1b(d,fg):
    block(d,1330,340,outline=fg)
    text(d,"STARTS JAN 6, 2027",M+44,1380,76,fg)
    text(d,"as reported.",M+44,1495,50,MUTE); text(d,"One outlet says Jan 7.",M+44,1562,50,MUTE)
def s2a(d,fg):
    text(d,"WHAT’S OUT",M,290,120,fg)
    rows=["ASSET SPAM","NO REAL GAMEPLAY","REUSED GAMES","BROKEN BUILDS","COPYCATS","MISLEADING PAGES","SEARCH BAIT","MASS PRODUCTION"]
    for i,r_ in enumerate(rows):
        y=500+i*146; hot=i in (1,7)
        block(d,y,126,fill=TC if hot else None,outline=None if hot else fg)
        text(d,f"{i+1}",M+38,y+29,54,DARK if hot else TC,FM)
        text(d,r_,M+120,y+29,58,DARK if hot else fg)
def s3a(d,fg):
    text(d,"FAIL ONE",M,290,140,fg)
    block(d,540,190,fill=INK); text(d,"HIDDEN FROM SEARCH",M+40,597,66,CREAM)
    block(d,760,190,fill=INK); text(d,"GAME REMOVED",M+40,817,66,CREAM)
    block(d,980,190,fill=TC); text(d,"ACCOUNT TERMINATED",M+40,1037,66,DARK)
def s3b(d,fg):
    block(d,1270,400,outline=fg)
    text(d,"EVEN IF IT",M+44,1310,80,fg); text(d,"ALREADY PASSED",M+44,1415,80,fg); text(d,"CERTIFICATION",M+44,1520,80,TC)
def s4a(d,fg):
    text(d,"THE HARD",M,290,140,fg); text(d,"PART",M,450,140,fg)
    block(d,700,360,fill=TC); text(d,"HOW DO YOU",M+40,745,104,DARK); text(d,"MEASURE",M+40,885,104,DARK)
    text(d,"“MEANINGFUL",M,1120,104,fg); text(d,"GAMEPLAY”?",M,1250,104,fg)
def s4b(d,fg):
    block(d,1430,270,outline=fg)
    text(d,"SLOP, or just",M+44,1465,74,fg); text(d,"SOMEONE’S FIRST GAME?",M+44,1575,64,TC)
def s5a(d,fg):
    text(d,"NEW SWITCH",M,290,110,fg); text(d,"GAMES, 2025",M,415,110,fg)
    block(d,640,400,fill=TC); text(d,"3,100+",M+40,690,240,DARK)
    text(d,"Count: GameDiscoverCo, Dec 2025",M,1075,34,MUTE,FM)
def s5b(d,fg):
    block(d,1180,500,outline=fg)
    text(d,"IF 1% WERE",M+44,1220,76,fg); text(d,"WRONGLY FLAGGED",M+44,1315,76,fg)
    text(d,"31 GAMES",M+44,1425,150,TC)
    text(d,"Illustration. No error rate is known.",M+44,1608,30,MUTE,FM)
def s6a(d,fg):
    text(d,"KNOW",M,290,100,CREAM); text(d,"What the rules target",M,420,58,CREAM,maxw=CW)
    text(d,"THINK",M,640,100,TC); text(d,"Good against copycats.",M,770,58,CREAM,maxw=CW); text(d,"Bad at judging “too small.”",M,845,58,CREAM,maxw=CW)
    text(d,"DON’T KNOW",M,1070,100,CREAM); text(d,"How often they’ll be wrong,",M,1200,58,CREAM,maxw=CW); text(d,"or if you can appeal.",M,1275,58,CREAM,maxw=CW)
def s7a(d,fg):
    block(d,520,520,fill=INK)
    text(d,"FULL",M+50,570,150,CREAM); text(d,"ARTICLE",M+50,730,150,CREAM); text(d,"+ SOURCES",M+50,925,70,TC)
    text(d,"Narration is a synthetic voice.",M,1130,48,MUTE)

# (dark, label, [(draw, narration)])
scenes=[
 (False,"THE NEWS",[(s1a,"Nintendo has eight new tests for low-effort games on the Switch eShop."),
                    (s1b,"They're reported to start January sixth.")]),
 (False,"THE TESTS",[(s2a,"They cover copycats, broken builds, misleading store pages, mass-produced releases, and games with no meaningful gameplay.")]),
 (False,"THE PENALTY",[(s3a,"Fail, and a game can vanish from search or be removed. A publisher can lose its account."),
                       (s3b,"Even if the game already passed Nintendo's certification.")]),
 (False,"THE PROBLEM",[(s4a,"The hard part is, how do you measure meaningful gameplay?"),
                       (s4b,"Slop and someone's tiny first game can fit the same description.")]),
 (False,"THE SCALE",[(s5a,"More than 3,100 new games hit Switch in 2025."),
                     (s5b,"If just one percent were flagged by mistake, that's thirty-one games.")]),
 (True ,"KNOW / THINK",[(s6a,"We know what the rules target. We think they'll work on copycats. We don't know how often they'll be wrong, or if you can appeal.")]),
 (False,"SOURCES",[(s7a,"Full article and sources in the description.")]),
]
SAY={"eShop":"E shop","3,100":"three thousand one hundred","2025":"twenty twenty five"}
def say(s):
    for k_,v in SAY.items(): s=s.replace(k_,v)
    return s
# ---- narration, one clip per step so reveals land on cue
k=Kokoro("/home/claude/work/tts/kokoro-v1.0.onnx","/home/claude/work/tts/voices-v1.0.bin")
clips=[]
for _,_,steps in scenes:
    row=[]
    for _,line in steps:
        a,sr=k.create(say(line),voice="am_michael",speed=1.1,lang="en-us")
        a=ss.resample_poly(a,SR,sr) if sr!=SR else a
        # trim leading and trailing silence
        idx=np.where(np.abs(a)>0.01)[0]; a=a[max(0,idx[0]-int(.03*SR)):idx[-1]+int(.08*SR)]
        row.append(a/np.max(np.abs(a))*0.9)
    clips.append(row)

LEAD,GAP,TAIL=0.12,0.12,0.42
plan=[]   # (scene, step, frames, clip)
for si,row in enumerate(clips):
    for ki,a in enumerate(row):
        dur=len(a)/SR+(LEAD if ki==0 else 0)+(TAIL if ki==len(row)-1 else GAP)
        plan.append((si,ki,int(round(dur*FPS)),a))
total_frames=sum(p[2] for p in plan); T=total_frames/FPS
print("total seconds",round(T,2)); assert T<59.5

def chrome(dark,label,n):
    bg,fg=(DARK,CREAM) if dark else (CREAM,INK)
    im=Image.new("RGB",(W,H),bg); d=ImageDraw.Draw(im)
    f=F(FM,34)
    d.rectangle([M,150,M+int(d.textlength(label,font=f))+44,220],fill=fg)
    d.text((M+22,166),label,font=f,fill=bg)
    d.text((M,H-190),"ZEBONASTIC",font=F(FM,36),fill=fg)
    d.text((W-M-90,H-190),f"{n}/{len(scenes)}",font=F(FM,36),fill=fg)
    return im,fg

enc=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
                      "-c:v","libx264","-crf","19","-preset","veryfast","-pix_fmt","yuv420p",O+"v.mp4"],stdin=subprocess.PIPE)
done=0
for si,ki,n,_ in plan:
    dark,label,steps=scenes[si]
    if ki==0: held,fg=chrome(dark,label,si+1)
    layer=Image.new("RGBA",(W,H),(0,0,0,0)); steps[ki][0](ImageDraw.Draw(layer),fg)
    for fr in range(n):
        p=min(1,(fr+1)/7); e=1-(1-p)**3
        if p<1:
            im=held.copy()
            moved=Image.new("RGBA",(W,H),(0,0,0,0)); moved.paste(layer,(0,int((1-e)*60)))
            moved.putalpha(moved.getchannel("A").point(lambda v:int(v*e)))
            im.paste(moved,(0,0),moved)
        else:
            if fr==6:
                full=held.copy(); full.paste(layer,(0,0),layer)
            im=full.copy()
        ImageDraw.Draw(im).rectangle([0,H-16,int(W*(done+1)/total_frames),H],fill=TC)
        enc.stdin.write(im.tobytes()); done+=1
    held.paste(layer,(0,0),layer)
    if fr==n-1 and (si,ki)==(0,len(scenes[0][2])-1): held.save(O+"cover.png")
enc.stdin.close(); assert enc.wait()==0

# ---- audio: narration plus a quiet synthesized bed
voice=np.zeros(int(round(T*SR)))
pos=0
for si,ki,n,a in plan:
    s=int((pos/FPS+(LEAD if ki==0 else 0))*SR); voice[s:s+len(a)]+=a[:len(voice)-s]; pos+=n
t=np.arange(len(voice))/SR
def sine(f,amp): return amp*np.sin(2*np.pi*f*t)
pad=sine(49,.5)+sine(73.42,.32)+sine(98,.28)+sine(116.54,.2)+sine(146.83,.14)
pad*=0.75+0.25*np.sin(2*np.pi*t/9)
beat=60/88; ph=(t%beat)/beat
pulse=np.sin(2*np.pi*49*t)*np.exp(-ph*7)*0.9
hat=np.random.RandomState(11).randn(len(t))*np.exp(-(((t%(beat/2))/(beat/2))*30))*0.05
# small plucked figure so the bed is audible on phone speakers
notes=[293.66,349.23,440.0,349.23]; ni=(t//beat).astype(int)%4
pluck=np.sin(2*np.pi*np.take(notes,ni)*t)*np.exp(-ph*9)*0.28
music=pad*0.5+pulse*0.5+hat+pluck
music/=np.max(np.abs(music)); music*=0.14
music*=np.clip(np.minimum(t/1.0,(T-t)/1.8),0,1)
mix=voice+music; mix/=max(1,np.max(np.abs(mix))/0.97)
sf.write(O+"mix.wav",mix,SR)
out=D+"/video/nintendo-eshop-rules-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"v.mp4","-i",O+"mix.wav","-map","0:v","-map","1:a","-c:v","copy",
                "-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",out],check=True)
with open(O+"narration.txt","w") as f:
    for _,label,steps in scenes: f.write(label+": "+" ".join(l for _,l in steps)+"\n")
print("wrote",out)
