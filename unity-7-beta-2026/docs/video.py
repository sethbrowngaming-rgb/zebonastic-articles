"""Vertical short: 1080x1920 type-led frames, each element revealed on its spoken cue,
Kokoro narration (the measured audio is the clock) and a synthesized music bed."""
import os, subprocess
import numpy as np, soundfile as sf, scipy.signal as ss
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro

D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O="/home/claude/work/unity-video/"; os.makedirs(O,exist_ok=True)
TTS=os.environ.get("TTS","/home/claude/work/tts/")
W,H,FPS,SR=1080,1920,30,44100
CREAM=(250,249,245); INK=(61,57,41); DARK=(38,35,25); TC=(217,119,87); MUTE=(107,102,82); PALE=(233,230,218)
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

def s1(d,fg):
    text(d,"JULY 21",M,290,140,fg)
    block(d,500,500,fill=TC); text(d,"NOTHING",M+50,540,180,DARK); text(d,"BROKEN",M+50,730,180,DARK)
    block(d,1060,150,outline=fg); text(d,"NO REBUILDING",M+36,1085,84,fg,maxw=CW-80)
    block(d,1250,150,outline=fg); text(d,"NO NEW LANGUAGE",M+36,1275,84,fg,maxw=CW-80)
    text(d,"UNITY 7 PRESS RELEASE, JULY 21",M,1470,38,MUTE,FM)

def s2a(d,fg):
    text(d,"DEC 14",M,290,220,fg); text(d,"PUBLIC BETA",M,560,120,TC)
    text(d,"Unity 7, build 7000.0.0b1",M,760,44,MUTE,FM)
def s2b(d,fg):
    text(d,"LISTED AS REMOVED IN THE NOTES",M,890,36,MUTE,FM)
    for i,s in enumerate(["MONO DESKTOP PLAYERS","INTEL MAC SUPPORT","CPU LIGHTMAPPER","STRIPPING LEVEL “LOW”"]):
        y=960+i*165; block(d,y,130,outline=fg); text(d,s,M+36,y+30,60,fg,maxw=CW-80)

CS,CG=100,20
def s3(d,fg):
    text(d,"6 OF 7",M,400,300,TC); text(d,"HAD EARLIER NOTICE",M,760,82,fg)
    text(d,"the 7th: none found in the sources read",M,1430,36,MUTE,FM)
def fill(im,fr,n):
    d=ImageDraw.Draw(im)
    k=min(6,int(6*fr/(0.55*n))+1)
    for i in range(7):
        x=M+i*(CS+CG)
        if i<6: d.rectangle([x,980,x+CS,980+340],fill=(TC if i<k else PALE))
        else: d.rectangle([x,980,x+CS,980+340],outline=INK,width=8)

def s4a(d,fg):
    text(d,"NARROW READING",M,290,88,fg); text(d,"projects carry forward, C# stays",M,410,40,MUTE,FM)
    block(d,520,300,fill=TC); text(d,"FITS",M+50,560,190,DARK)
def s4b(d,fg):
    text(d,"BROAD READING",M,900,88,fg); text(d,"nothing to change",M,1020,40,MUTE,FM)
    block(d,1110,300,outline=fg); text(d,"DOESN’T FIT",M+50,1170,120,fg)

def s5a(d,fg):
    text(d,"WE DON’T",M,330,150,CREAM); text(d,"KNOW",M,510,150,TC)
    block(d,780,330,outline=CREAM); text(d,"BREAKING",M+50,800,130,CREAM); text(d,"what Unity counts as that",M+52,970,60,CREAM)
    block(d,1160,330,outline=CREAM); text(d,"PROJECTS",M+50,1180,130,CREAM); text(d,"how many need edits",M+52,1350,60,CREAM)
def s5b(d,fg):
    text(d,"WE HAVEN’T RUN THE BETA.",M,1580,48,TC,FM)

def s6a(d,fg):
    text(d,"UNITY’S OWN POSTS",M,290,84,fg)
    block(d,480,420,outline=fg)
    text(d,"1",M+50,530,230,TC); text(d,"PROJECT",M+250,540,104,fg); text(d,"AUDITOR",M+250,660,104,fg)
    text(d,"flags Mono-specific code",M+250,800,40,MUTE,FM)
def s6b(d,fg):
    block(d,1000,420,fill=TC)
    text(d,"2",M+50,1050,230,DARK); text(d,"BACK UP",M+250,1060,104,DARK); text(d,"FIRST",M+250,1180,104,DARK)
    text(d,"before opening the beta",M+250,1320,40,DARK,FM)
def s7(d,fg):
    block(d,520,520,fill=INK)
    text(d,"FULL",M+50,570,150,CREAM); text(d,"ARTICLE",M+50,730,150,CREAM); text(d,"+ SOURCES",M+50,925,70,TC)
    text(d,"Narration is a synthetic voice.",M,1130,48,MUTE)

scenes=[
 (False,"THE PROMISE",[(s1,None,"In July, Unity said moving to Unity seven would break nothing.")]),
 (False,"THE BETA",[(s2a,None,"The public beta opened December fourteenth."),
                    (s2b,None,"Its notes list removed Mono desktop players, Intel Mac support, a light mapper, and a stripping level.")]),
 (False,"THE NOTICE",[(s3,fill,"Most were announced first. Six of the seven changes we tracked had earlier notice.")]),
 (False,"TWO READINGS",[(s4a,None,"Read narrowly, the promise fits: projects carry forward, and C sharp stays."),
                      (s4b,None,"Read broadly, as nothing to change, it doesn't fit.")]),
 (True ,"THE GAPS",[(s5a,None,"We don't know what Unity counts as breaking, or how many real projects need edits."),
                    (s5b,None,"We haven't run the beta.")]),
 (False,"DO THIS",[(s6a,None,"Unity's own posts point to Project Auditor for Mono-specific code."),
                   (s6b,None,"And the beta page says to back up your project first.")]),
 (False,"SOURCES",[(s7,None,"Full article and sources in the description.")]),
]
SAY={"lightmapper":"light mapper"}
def say(s):
    for k_,v in SAY.items(): s=s.replace(k_,v)
    return s
k=Kokoro(TTS+"kokoro-v1.0.onnx",TTS+"voices-v1.0.bin")
clips=[]
for *_,steps in scenes:
    row=[]
    for _,_,line in steps:
        a,sr=k.create(say(line),voice="am_michael",speed=1.08,lang="en-us")
        a=ss.resample_poly(a,SR,sr) if sr!=SR else a
        idx=np.where(np.abs(a)>0.01)[0]; a=a[max(0,idx[0]-int(.03*SR)):idx[-1]+int(.08*SR)]
        row.append(a/np.max(np.abs(a))*0.9)
    clips.append(row)

LEAD,GAP,TAIL=0.12,0.14,0.42
plan=[]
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
    d.text((M,H-140),"ZEBONASTIC",font=F(FM,36),fill=fg)
    d.text((W-M-90,H-140),f"{n}/{len(scenes)}",font=F(FM,36),fill=fg)
    return im,fg

enc=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
                      "-c:v","libx264","-crf","19","-preset","veryfast","-pix_fmt","yuv420p",O+"v.mp4"],stdin=subprocess.PIPE)
done=0
for si,ki,n,_ in plan:
    dark,label,steps=scenes[si]
    draw,anim,_line=steps[ki]
    if ki==0: held,fg=chrome(dark,label,si+1)
    base=held
    layer=Image.new("RGBA",(W,H),(0,0,0,0)); draw(ImageDraw.Draw(layer),fg)
    full=base.copy(); full.paste(layer,(0,0),layer)
    still=np.array(full)
    for fr in range(n):
        p=min(1,(fr+1)/7); e=1-(1-p)**3
        if p<1:
            im=base.copy()
            moved=Image.new("RGBA",(W,H),(0,0,0,0)); moved.paste(layer,(0,int((1-e)*60)))
            moved.putalpha(moved.getchannel("A").point(lambda v:int(v*e)))
            im.paste(moved,(0,0),moved)
            if anim: anim(im,fr,n)
            buf=np.array(im)
        elif anim:
            im=full.copy(); anim(im,fr,n); buf=np.array(im)
        else:
            buf=still.copy()
        buf[H-16:,:int(W*(done+1)/total_frames)]=TC
        enc.stdin.write(buf.tobytes()); done+=1
    held=full
enc.stdin.close(); assert enc.wait()==0

# narration plus a quiet synthesized bed
voice=np.zeros(int(round(T*SR)))
pos=0
for si,ki,n,a in plan:
    s=int((pos/FPS+(LEAD if ki==0 else 0))*SR); voice[s:s+len(a)]+=a[:len(voice)-s]; pos+=n
t=np.arange(len(voice))/SR
beat=60/92; ph=(t%(beat/2))/(beat/2)
notes=np.array([196.0,233.08,293.66,233.08,174.61,220.0,261.63,220.0])
fq=notes[(t//(beat/2)).astype(int)%8]
tri=2/np.pi*np.arcsin(np.sin(2*np.pi*fq*t)); b,a_=ss.butter(3,2400/(SR/2))
pluck=ss.lfilter(b,a_,tri*np.exp(-ph*4))*0.38
bass_f=np.where((t//(beat*4)).astype(int)%2==0,49.0,43.65)
bass=np.sin(2*np.pi*bass_f*t)*(0.65+0.35*np.exp(-((t%beat)/beat)*5))*0.55
hat=np.random.RandomState(7).randn(len(t))*np.exp(-(((t%(beat/2))/(beat/2))*30))*0.04
music=pluck+bass+hat
music/=np.max(np.abs(music)); music*=0.12
music*=np.clip(np.minimum(t/1.0,(T-t)/1.8),0,1)
mix=voice+music; mix/=max(1,np.max(np.abs(mix))/0.97)
sf.write(O+"mix.wav",mix,SR)
out=D+"/video/unity-7-beta-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"v.mp4","-i",O+"mix.wav","-map","0:v","-map","1:a","-c:v","copy",
                "-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",out],check=True)
with open(O+"narration.txt","w") as f:
    for _,label,steps in scenes: f.write(label+": "+" ".join(s[2] for s in steps)+"\n")
print("wrote",out)
