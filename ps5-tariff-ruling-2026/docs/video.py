"""Vertical short: 1080x1920 type-led frames, each element revealed on its spoken cue,
Kokoro narration (the measured audio is the clock) and a synthesized music bed."""
import os, subprocess
import numpy as np, soundfile as sf, scipy.signal as ss
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro

D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O="/home/claude/work/ps5-video/"; os.makedirs(O,exist_ok=True)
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
    text(d,"DEC 19",M,290,220,fg); text(d,"PS5 TARIFF RULING",M,570,72,TC)
    text(d,"U.S. District Court, N.D. California",M,720,36,MUTE,FM)
def s1b(d,fg):
    block(d,900,520,fill=TC); text(d,"REFUND",M+50,940,170,DARK); text(d,"CLAIM",M+50,1120,170,DARK); text(d,"DISMISSED",M+50,1300,90,CREAM)

def s2(d,fg):
    text(d,"THE BUYERS ARGUED",M,290,44,MUTE,FM)
    block(d,400,330,outline=fg); text(d,"PAID",M+50,430,110,fg); text(d,"HIGHER PRICES",M+50,580,80,TC)
    text(d,"THEN",M,800,70,fg)
    block(d,920,330,outline=fg); text(d,"SONY GETS",M+50,950,110,fg); text(d,"REFUNDS",M+50,1090,110,TC)

def s3a(d,fg):
    text(d,"REASON ONE",M,290,44,MUTE,FM); text(d,"STANDING",M,380,160,fg)
    text(d,"no legal injury shown",M,590,52,TC,FM)
def s3b(d,fg):
    text(d,"REASON TWO",M,840,44,MUTE,FM); block(d,930,480,fill=INK)
    text(d,"YOU SAW",M+50,970,130,CREAM); text(d,"THE PRICE",M+50,1120,130,CREAM); text(d,"AND PAID IT",M+50,1280,90,TC)

def s4(d,fg):
    text(d,"THE CONTRACT ON REFUNDS",M,290,44,MUTE,FM)
    block(d,420,640,outline=fg); text(d,"SAYS",M+50,480,230,fg); text(d,"NOTHING",M+50,770,170,TC,maxw=CW-60)
    text(d,"silence did not create a right",M,1150,42,MUTE,FM)

def s5a(d,fg):
    text(d,"SONY SAID, JULY 31",M,290,44,MUTE,FM); text(d,"¥80B",M,370,330,TC); text(d,"EXPECTED BACK",M,760,90,fg)
def s5b(d,fg):
    block(d,960,460,fill=INK); text(d,"ALL OF",M+50,1000,150,CREAM); text(d,"SONY GROUP",M+50,1170,120,CREAM,maxw=CW-60)
    text(d,"no PlayStation share given",M+52,1335,40,CREAM,FM)

def s6a(d,fg):
    text(d,"NOT FINAL",M,330,170,fg)
    block(d,600,420,fill=TC); text(d,"45 DAYS",M+50,640,190,DARK,maxw=CW-60); text(d,"TO REFILE",M+50,860,100,DARK)
def s6b(d,fg):
    block(d,1140,370,outline=fg); text(d,"NOT A RULING THAT",M+40,1170,70,fg,maxw=CW-60); text(d,"TARIFFS LEFT",M+40,1270,80,fg,maxw=CW-60); text(d,"PRICES ALONE",M+40,1365,80,fg,maxw=CW-60)

def s8(d,fg):
    block(d,520,520,fill=INK)
    text(d,"FULL",M+50,570,150,CREAM); text(d,"ARTICLE",M+50,730,150,CREAM); text(d,"+ SOURCES",M+50,925,70,TC)
    text(d,"Narration is a synthetic voice.",M,1130,48,MUTE)
    text(d,"Not legal advice.",M,1210,48,MUTE)

scenes=[
 (False,"THE RULING",[(s1a,None,"On December nineteenth, a federal judge ruled on PS five buyers and Sony's tariff refunds."),
                      (s1b,None,"He dismissed their complaint.")]),
 (False,"THE THEORY",[(s2,None,"Buyers argued they paid higher prices, and Sony would get the same costs back from the government.")]),
 (False,"WHY",[(s3a,None,"The court said they had not shown standing to sue."),
               (s3b,None,"And their claims failed, since they saw the price and paid it.")]),
 (False,"THE GAP",[(s4,None,"The sales contract said nothing about refunds, and that silence gave them no right to one.")]),
 (False,"THE NUMBER",[(s5a,None,"In July, Sony said it expected about eighty billion yen back."),
                      (s5b,None,"That is for all of Sony Group, not just PlayStation.")]),
 (True ,"WHAT'S LEFT",[(s6a,None,"Buyers have forty-five days to try again."),
                       (s6b,None,"And this was not a finding that tariffs left PS five prices alone.")]),
 (False,"SOURCES",[(s8,None,"Full article and sources in the description.")]),
]
SAY={"PS five":"P S five"}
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
out=D+"/video/ps5-tariff-ruling-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"v.mp4","-i",O+"mix.wav","-map","0:v","-map","1:a","-c:v","copy",
                "-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",out],check=True)
with open(O+"narration.txt","w") as f:
    for _,label,steps in scenes: f.write(label+": "+" ".join(s[2] for s in steps)+"\n")
print("wrote",out)
