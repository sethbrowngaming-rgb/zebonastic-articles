"""Vertical short: 1080x1920 type-led frames, each element revealed on its spoken cue,
Kokoro narration (the measured audio is the clock) and a synthesized music bed."""
import os, subprocess
import numpy as np, soundfile as sf, scipy.signal as ss
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro

D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O="/home/claude/work/sony-video/"; os.makedirs(O,exist_ok=True)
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

def s1a(d,fg):
    text(d,"DEC 17",M,290,220,fg); text(d,"SONY CEO INTERVIEW",M,570,66,TC)
    text(d,"recorded Nov 26, posted Dec 17",M,720,40,MUTE,FM)
def s1b(d,fg):
    text(d,"HEADLINE VERBS",M,860,36,MUTE,FM)
    block(d,930,210,outline=fg); text(d,"HINTS",M+50,975,130,fg)
    block(d,1190,210,fill=TC); text(d,"CONFIRMS",M+50,1235,130,DARK)
    text(d,"for the same remark",M,1450,40,MUTE,FM)

def s2(d,fg):
    text(d,"AS TRANSCRIBED",M,290,40,MUTE,FM)
    text(d,"SONY ISN’T IN A",M,380,92,fg); text(d,"SITUATION TO PUSH",M,500,92,fg)
    block(d,680,330,fill=TC); text(d,"A GENERATIONAL",M+40,720,92,DARK,maxw=CW-60); text(d,"TRANSITION",M+40,850,120,DARK,maxw=CW-60)
    text(d,"AGGRESSIVELY",M,1080,120,fg)
    text(d,"IN FIVE OUTLETS’ TRANSCRIPTIONS",M,1330,36,MUTE,FM)

def s3(d,fg):
    text(d,"IN THE PASSAGES QUOTED",M,290,42,MUTE,FM)
    for i,s in enumerate(["NO PS6 NAMED","NO DATE","NO WINDOW","NO PRICE"]):
        y=400+i*215; fillc=TC if i==0 else None
        block(d,y,170,fill=fillc,outline=None if fillc else fg); text(d,s,M+40,y+22,96,DARK if fillc else fg,maxw=CW-80)
    text(d,"the other minutes: not checked",M,1320,38,MUTE,FM)

def s4a(d,fg):
    text(d,"DELAYED",M,420,190,fg)
    d.rectangle([M,548,M+850,572],fill=TC)
    text(d,"FROM WHAT?",M,760,120,TC)
    text(d,"SONY HAS ANNOUNCED NO DATE",M,1000,40,MUTE,FM)
def s4b(d,fg):
    block(d,1120,150,outline=fg); text(d,"RUMOR: 2027",M+36,1145,84,fg,maxw=CW-80)
    block(d,1310,150,outline=fg); text(d,"LEAK: 2028 OR 2029",M+36,1335,84,fg,maxw=CW-80)
    text(d,"Bloomberg, unnamed sources",M,1500,36,MUTE,FM)

def s5(d,fg):
    text(d,"JUL–SEP, YEAR ON YEAR",M,290,42,MUTE,FM)
    text(d,"−35%",M,360,330,TC); text(d,"PS5 SHIPMENTS",M,730,100,fg)
    block(d,930,380,fill=INK)
    text(d,"100M+",M+50,975,200,CREAM); text(d,"shipped in total, as of Nov 10",M+52,1225,42,CREAM,FM,maxw=CW-80)
    text(d,"sell-in: units shipped to retailers",M,1420,38,MUTE,FM)

def s6a(d,fg):
    text(d,"HINTS",M,320,170,fg)
    block(d,600,330,fill=TC); text(d,"FITS",M+50,640,190,DARK)
def s6b(d,fg):
    text(d,"CONFIRMS",M,1040,130,fg)
    block(d,1230,300,outline=fg); text(d,"GOES FURTHER",M+40,1280,104,fg,maxw=CW-60)

def s7a(d,fg):
    text(d,"WE DON’T",M,330,150,CREAM); text(d,"KNOW",M,510,150,TC)
    block(d,780,330,outline=CREAM); text(d,"THE QUESTION",M+50,800,110,CREAM,maxw=CW-80); text(d,"what Totoki was asked",M+52,970,60,CREAM)
    block(d,1160,330,outline=CREAM); text(d,"THE REST",M+50,1180,130,CREAM); text(d,"of the 48 minutes",M+52,1350,60,CREAM)
def s7b(d,fg):
    text(d,"WE HAVEN’T WATCHED IT.",M,1580,48,TC,FM)

def s8(d,fg):
    block(d,520,520,fill=INK)
    text(d,"FULL",M+50,570,150,CREAM); text(d,"ARTICLE",M+50,730,150,CREAM); text(d,"+ SOURCES",M+50,925,70,TC)
    text(d,"Narration is a synthetic voice.",M,1130,48,MUTE)

scenes=[
 (False,"THE HEADLINES",[(s1a,None,"Sony's CEO gave an investor interview on December seventeenth."),
                          (s1b,None,"Headlines said he hints the P S six isn't coming soon, or confirms it's in no rush.")]),
 (False,"THE QUOTE",[(s2,None,"As transcribed, he said Sony isn't in a situation to push a generational transition aggressively.")]),
 (False,"WHAT'S MISSING",[(s3,None,"In the passages quoted, he doesn't name the P S six, or give a date, window or price.")]),
 (False,"THE BASELINE",[(s4a,None,"Sony has announced no date."),
                       (s4b,None,"So any delay is measured against a rumor or a leak.")]),
 (False,"THE NUMBERS",[(s5,None,"P S five shipments fell thirty-five percent year on year in July to September, though the total passed one hundred million.")]),
 (False,"THE VERBS",[(s6a,None,"Hints fits the evidence."),
                    (s6b,None,"Confirms goes further than the passages do.")]),
 (True ,"THE GAPS",[(s7a,None,"We don't know what he was asked, or what the rest of the forty-eight minutes says."),
                    (s7b,None,"We haven't watched the video, only outlets' transcriptions.")]),
 (False,"SOURCES",[(s8,None,"Full article and sources in the description.")]),
]
SAY={}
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
out=D+"/video/sony-ps6-interview-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"v.mp4","-i",O+"mix.wav","-map","0:v","-map","1:a","-c:v","copy",
                "-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",out],check=True)
with open(O+"narration.txt","w") as f:
    for _,label,steps in scenes: f.write(label+": "+" ".join(s[2] for s in steps)+"\n")
print("wrote",out)
