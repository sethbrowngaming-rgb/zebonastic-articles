"""Vertical short: 1080x1920 type-led frames, each element revealed on its spoken cue,
Kokoro narration, synthesized music."""
import os, subprocess
import numpy as np, soundfile as sf, scipy.signal as ss
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro

D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O="/home/claude/work/lb/"; os.makedirs(O,exist_ok=True)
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
    text(d,"UK LOOT BOX",M,290,118,fg); text(d,"RULES",M,430,118,fg)
    block(d,630,300,fill=TC); text(d,"NOT FULLY",M+34,660,96,DARK); text(d,"EFFECTIVE",M+34,775,96,DARK)
    text(d,"government research, Dec 4, 2026",M,965,38,MUTE,FM)
def s1b(d,fg):
    block(d,1090,400,outline=fg)
    text(d,"UKIE",M+44,1120,120,fg); text(d,"agreed to drive a",M+44,1275,46,MUTE)
    text(d,"FOUR-POINT PLAN",M+44,1345,76,fg,maxw=CW-70)
def s2a(d,fg):
    text(d,"45%",M,250,360,fg)
    text(d,"of children spent money",M,730,60,fg); text(d,"on loot boxes",M,808,60,fg)
    text(d,"government press release",M,905,40,PALE,FM)
def s2b(d,fg):
    block(d,1060,440,fill=TC)
    text(d,"CONVENIENCE",M+34,1090,94,DARK); text(d,"SAMPLE",M+34,1200,94,DARK)
    text(d,"20 schools; the report says it",M+34,1340,38,DARK,FM,maxw=CW-50)
    text(d,"can't estimate a national rate",M+34,1395,38,DARK,FM,maxw=CW-50)
def card(d,y,title,sub,fg):
    block(d,y,235,outline=fg)
    text(d,title,M+40,y+38,66,fg,maxw=CW-60); text(d,sub,M+40,y+145,40,MUTE,FM,maxw=CW-60)
def s3a(d,fg):
    text(d,"IN 13 GAMES",M,280,112,fg); text(d,"with paid loot boxes, 2025",M,425,44,MUTE,FM)
    card(d,530,"AGE CHECK","self-declared only",fg)
def s3b(d,fg): card(d,800,"AT PURCHASE","age never checked again",fg)
def s3c(d,fg):
    card(d,1070,"ODDS FOR EVERY BOX","only 2 of 8 mobile games",fg)
    text(d,"Study for DCMS, published Dec 2026",M,1345,36,PALE,FM)
def s4a(d,fg):
    text(d,"LATE JAN",M,280,150,fg); text(d,"2027",M,455,150,TC)
    text(d,"Ukie implementation plan due",M,650,42,PALE,FM)
def s4b(d,fg):
    text(d,"+6 & +12 MONTHS",M,780,84,fg); text(d,"progress reports to government",M,900,42,PALE,FM)
def s4c(d,fg):
    block(d,1040,340,fill=TC)
    text(d,"IF IT FALLS SHORT",M+34,1075,62,DARK,maxw=CW-50); text(d,"LEGISLATION",M+34,1160,104,DARK,maxw=CW-50)
    text(d,"will be considered",M+34,1310,40,DARK,FM)
def s5a(d,fg):
    text(d,"STILL",M,360,160,fg); text(d,"UNKNOWN",M,550,160,fg)
    d.rectangle([M,790,M+420,814],fill=TC)
    text(d,"Does PEGI 16 change",M,860,58,fg); text(d,"what children buy?",M,940,58,fg)
def s5b(d,fg):
    block(d,1110,330,fill=INK)
    text(d,"FULL ARTICLE",M+40,1155,98,CREAM); text(d,"+ SOURCES BELOW",M+40,1295,70,TC)

# (dark, label, [(draw, narration)])
scenes=[
 (False,"THE NEWS",[(s1a,"On December fourth, the UK government said the games industry's loot box rules have not been fully effective."),
                    (s1b,"The trade body Ukie has agreed to a four-point plan.")]),
 (True ,"THE HEADLINE",[(s2a,"The headline: forty-five percent of children spent money on loot boxes."),
                        (s2b,"But that survey was a convenience sample from twenty schools. The report says it can't estimate a national rate.")]),
 (False,"THE GAPS",[(s3a,"In thirteen games with paid loot boxes, age checks were self-declared."),
                    (s3b,"No game checked age again at purchase."),
                    (s3c,"Only two of eight mobile games showed odds for every loot box found.")]),
 (True ,"THE PLAN",[(s4a,"Ukie's plan is due in late January, twenty twenty-seven,"),
                    (s4b,"with progress reports at six and twelve months."),
                    (s4c,"If progress falls short, the government says it will consider legislation.")]),
 (False,"OPEN",[(s5a,"Still unknown: whether the new PEGI sixteen ratings change what children buy."),
                (s5b,"The full article and sources are below.")]),
]
SAY={"Ukie":"Yookee","PEGI":"Peggy"}
def say(s):
    for k_,v in SAY.items(): s=s.replace(k_,v)
    return s

# ---- narration, one clip per step so reveals land on cue
k=Kokoro("/home/claude/work/kokoro-v1.0.onnx","/home/claude/work/voices-v1.0.bin")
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
out=D+"/video/uk-loot-box-review-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"v.mp4","-i",O+"mix.wav","-map","0:v","-map","1:a","-c:v","copy",
                "-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",out],check=True)
with open(O+"narration.txt","w") as f:
    for _,label,steps in scenes: f.write(label+": "+" ".join(l for _,l in steps)+"\n")
print("wrote",out)
