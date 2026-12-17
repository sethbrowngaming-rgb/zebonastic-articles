"""Vertical short: 1080x1920 type-led frames, each element revealed on its spoken cue,
Kokoro narration (the measured audio is the clock) and a synthesized music bed."""
import os, subprocess
import numpy as np, soundfile as sf, scipy.signal as ss
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro

D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O="/home/claude/work/pm-video/"; os.makedirs(O,exist_ok=True)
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
    text(d,"GOOGLE PLAY",M,290,120,fg)
    block(d,500,470,fill=TC); text(d,"FEB",M+50,520,170,DARK); text(d,"15",M+50,700,230,DARK)
    text(d,"TOO MUCH RAM",M,1070,104,fg); text(d,"= LESS",M,1210,104,fg); text(d,"VISIBILITY",M,1350,104,TC)

BX,BY,BW,BH=M+70,800,CW-140,230
def s2(d,fg):
    text(d,"A 4 GB PHONE",M,290,118,fg); text(d,"A GAME, ON SCREEN",M,450,70,MUTE)
    d.rectangle([BX-8,BY-8,BX+BW+8,BY+BH+8],outline=fg,width=8)
    for g in range(0,5):
        x=BX+BW*g/4; text(d,f"{g}",int(x)-14,BY+BH+34,46,MUTE,FM,maxw=60)
    text(d,"GB",BX,BY+BH+100,40,MUTE,FM)
    text(d,"2.25 GB",M,1280,230,TC)
    text(d,"90th-percentile limit for games",M,1590,38,MUTE,FM)
def bar(im,fr,n):
    d=ImageDraw.Draw(im)
    p=min(1,fr/(0.6*n)); e=1-(1-p)**3
    w=int(BW*2.25/4*e)
    if w>0: d.rectangle([BX,BY,BX+w,BY+BH],fill=INK)
    x=BX+int(BW*2.25/4)
    for yy in range(BY-70,BY+BH,34): d.rectangle([x-4,yy,x+4,yy+20],fill=TC)

def s3a(d,fg):
    text(d,"IN NOVEMBER",M,290,108,fg); text(d,"GOOGLE’S PAGE SAID",M,430,70,MUTE)
    block(d,590,450,outline=fg); text(d,"28 DAYS",M+50,665,196,fg)
def s3b(d,fg):
    d.line([M+40,985,W-M-40,645],fill=TC,width=26)
    text(d,"LIVE NOW",M,1130,70,MUTE)
    block(d,1250,450,fill=TC); text(d,"7 DAYS",M+50,1320,216,DARK)

def s4a(d,fg):
    text(d,"SAY YOU SHIP",M,290,110,fg); text(d,"A MEMORY",M,430,110,fg); text(d,"LEAK",M,570,110,TC)
CS,CG=56,9
def cells(d,y,label,trip,k,fg):
    text(d,label,M,y,56,fg)
    for i in range(14):
        x=M+i*(CS+CG); on=i<k
        col=(TC if i+1>=trip else INK) if on else PALE
        d.rectangle([x,y+95,x+CS,y+95+150],fill=col)
    if k>=trip:
        text(d,f"OVER ON DAY {trip}",M,y+275,66,TC)
def s4b(d,fg):
    text(d,"worked example, invented numbers",M,1680,35,MUTE,FM)
def race(im,fr,n):
    d=ImageDraw.Draw(im)
    k=min(14,int(14*fr/(0.82*n))+1)
    cells(d,800,"7-DAY AVERAGE",3,k,INK); cells(d,1240,"28-DAY AVERAGE",12,k,INK)

def s5(d,fg):
    text(d,"WE DON’T",M,330,150,CREAM); text(d,"KNOW",M,510,150,TC)
    block(d,780,330,outline=CREAM); text(d,"WHY",M+50,800,130,CREAM); text(d,"it changed",M+52,970,70,CREAM)
    block(d,1160,330,outline=CREAM); text(d,"HOW",M+50,1180,130,CREAM); text(d,"the 7 days combine",M+52,1350,70,CREAM)
def s6a(d,fg):
    text(d,"BEFORE",M,290,140,fg); text(d,"FEB 15",M,460,140,TC)
    block(d,720,400,outline=fg)
    text(d,"1",M+50,770,230,TC); text(d,"OPEN",M+250,780,104,fg); text(d,"ANDROID",M+250,900,104,fg)
    text(d,"vitals → memory",M+250,1038,42,MUTE,FM)
def s6b(d,fg):
    block(d,1180,450,fill=TC)
    text(d,"2",M+50,1240,230,DARK); text(d,"CHECK",M+250,1230,104,DARK); text(d,"AGAIN",M+250,1350,104,DARK)
    text(d,"the week after",M+250,1482,42,DARK,FM); text(d,"every update",M+250,1532,42,DARK,FM)
def s7(d,fg):
    block(d,520,520,fill=INK)
    text(d,"FULL",M+50,570,150,CREAM); text(d,"ARTICLE",M+50,730,150,CREAM); text(d,"+ SOURCES",M+50,925,70,TC)
    text(d,"Narration is a synthetic voice.",M,1130,48,MUTE)

# (dark, label, [(draw, per-frame animation or None, narration)])
scenes=[
 (False,"THE RULE",[(s1,None,"Starting February fifteenth, Google Play can cut your Android game's visibility if it uses too much RAM.")]),
 (False,"THE LIMIT",[(s2,bar,"On a four gigabyte phone, the limit is two and a quarter gigs while someone's playing.")]),
 (False,"THE CHANGE",[(s3a,None,"As of November, Google's help page said it would judge that on twenty-eight days of data."),
                      (s3b,None,"The page that's live now says seven.")]),
 (False,"WHY IT MATTERS",[(s4a,None,"Say you ship an update with a memory leak."),
                      (s4b,race,"Averaged over seven days, you could be over the line by day three. Over twenty-eight, not until day twelve.")]),
 (True ,"THE GAPS",[(s5,None,"We don't know why Google changed it, or exactly how it combines those seven days.")]),
 (False,"DO THIS",[(s6a,None,"So before February, open Android vitals and check your memory."),
                   (s6b,None,"Then check it again, the week after every update.")]),
 (False,"SOURCES",[(s7,None,"Full article and sources in the description.")]),
]
SAY={"RAM":"ram"}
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
    if anim is race: base,fg=chrome(dark,label,si+1)   # clear the hook text to make room for the two tracks
    layer=Image.new("RGBA",(W,H),(0,0,0,0)); draw(ImageDraw.Draw(layer),fg)
    if anim is race: text(ImageDraw.Draw(layer),"OVER THE LIMIT?",M,330,104,fg); text(ImageDraw.Draw(layer),"same leak, two windows",M,500,42,MUTE,FM)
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
out=D+"/video/play-memory-limits-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"v.mp4","-i",O+"mix.wav","-map","0:v","-map","1:a","-c:v","copy",
                "-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",out],check=True)
with open(O+"narration.txt","w") as f:
    for _,label,steps in scenes: f.write(label+": "+" ".join(s[2] for s in steps)+"\n")
print("wrote",out)
