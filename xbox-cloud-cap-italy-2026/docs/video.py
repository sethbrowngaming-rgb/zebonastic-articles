"""Vertical short: 1080x1920 type-led frames, each element revealed on its spoken cue,
Kokoro narration (the measured audio is the clock) and a synthesized music bed."""
import os, subprocess
import numpy as np, soundfile as sf, scipy.signal as ss
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro

D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O="/home/claude/work/xbox-video/"; os.makedirs(O,exist_ok=True)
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
    text(d,"DEC 21",M,290,220,fg); text(d,"ITALY VS THE CAP",M,570,80,TC)
    text(d,"Xbox Cloud Gaming",M,720,44,MUTE,FM)
def s1b(d,fg):
    block(d,900,520,fill=TC); text(d,"UNDER",M+50,940,170,DARK); text(d,"REVIEW",M+50,1120,170,DARK); text(d,"NO VERDICT YET",M+50,1305,80,CREAM,maxw=CW-60)

def s2(d,fg):
    text(d,"HOURS PER MONTH",M,290,44,MUTE,FM)
    for i,(n,v,c) in enumerate([("ULTIMATE","15",TC),("PREMIUM","10",INK),("ESSENTIAL","5",PALE)]):
        y=420+i*360; block(d,y,320,fill=c)
        ink=CREAM if c==INK else DARK
        text(d,v,M+50,y+30,220,ink); text(d,n,M+430,y+135,62,ink,maxw=CW-450)

def s3a(d,fg):
    text(d,"ITALY'S RULE",M,290,44,MUTE,FM); text(d,"CHANGES",M,380,170,fg); text(d,"HAVE CONDITIONS",M,590,82,TC)
def s3b(d,fg):
    block(d,780,520,fill=INK)
    text(d,"ADVANCE",M+50,820,130,CREAM); text(d,"NOTICE",M+50,980,130,CREAM); text(d,"+ FREE EXIT",M+50,1150,100,TC)
def s3c(d,fg):
    block(d,1340,330,outline=fg); text(d,"UNLESS THE OLD",M+40,1380,80,fg,maxw=CW-60); text(d,"SERVICE STAYS",M+40,1475,80,fg,maxw=CW-60); text(d,"AT NO EXTRA COST",M+40,1575,70,TC,maxw=CW-60)

def s4a(d,fg):
    text(d,"REPORTED",M,290,44,PALE,FM); text(d,"SOME",M,380,230,fg); text(d,"KEPT UNLIMITED",M,660,90,TC)
    text(d,"outside the US, Canada, UK",M,800,42,PALE,FM)
def s4b(d,fg):
    block(d,960,500,fill=TC); text(d,"ITALY?",M+50,1010,220,DARK,maxw=CW-60); text(d,"UNKNOWN",M+50,1270,130,CREAM,maxw=CW-60)

def s5(d,fg):
    text(d,"MICROSOFT EXPECTED",M,290,44,MUTE,FM); text(d,"4%",M,380,420,TC)
    text(d,"of all Game Pass subscribers",M,900,44,MUTE,FM)
    block(d,1060,360,outline=fg); text(d,"NOT THE WHOLE",M+40,1110,82,fg,maxw=CW-60); text(d,"LEGAL ANSWER",M+40,1240,90,fg,maxw=CW-60)

def s6(d,fg):
    text(d,"GOT THE EMAIL?",M,330,104,fg)
    block(d,560,620,fill=TC); text(d,"READ IT",M+50,620,170,DARK,maxw=CW-60); text(d,"BEFORE YOU",M+50,820,110,DARK,maxw=CW-60); text(d,"CANCEL",M+50,960,170,DARK,maxw=CW-60)
    text(d,"rejoining brings the cap",M,1260,46,fg,FM)

def s8(d,fg):
    block(d,520,520,fill=INK)
    text(d,"FULL",M+50,570,150,CREAM); text(d,"ARTICLE",M+50,730,150,CREAM); text(d,"+ SOURCES",M+50,925,70,TC)
    text(d,"Narration is a synthetic voice.",M,1130,48,MUTE)
    text(d,"Not legal advice.",M,1210,48,MUTE)

scenes=[
 (False,"THE CASE",[(s1a,None,"On December twenty first, Italy's competition authority opened a case against Microsoft."),
                    (s1b,None,"No violation has been found.")]),
 (False,"THE CAP",[(s2,None,"At issue are monthly cloud gaming limits: fifteen hours on Game Pass Ultimate, ten on Premium, five on Essential.")]),
 (False,"THE TEST",[(s3a,None,"Italian law lets a company change a paid service, on conditions."),
                    (s3b,None,"If the harm is more than minor, customers need advance notice and a free exit."),
                    (s3c,None,"Unless they can keep the old service at no extra cost.")]),
 (True ,"THE EXEMPTION",[(s4a,None,"Some members in other countries were reportedly allowed to keep unlimited play."),
                         (s4b,None,"Whether Italy is included is unknown.")]),
 (False,"THE NUMBER",[(s5,None,"Microsoft expected four percent of Game Pass subscribers to be affected. That alone does not settle the legal question.")]),
 (False,"BEFORE YOU ACT",[(s6,None,"If you got an exemption email, read it before cancelling. Rejoining brings the cap.")]),
 (False,"SOURCES",[(s8,None,"Full article and sources in the description.")]),
]
SAY={"Xbox":"X box"}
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
out=D+"/video/xbox-cloud-cap-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"v.mp4","-i",O+"mix.wav","-map","0:v","-map","1:a","-c:v","copy",
                "-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",out],check=True)
with open(O+"narration.txt","w") as f:
    for _,label,steps in scenes: f.write(label+": "+" ".join(s[2] for s in steps)+"\n")
print("wrote",out)
