"""Vertical short: 1080x1920 type-led frames, each element revealed on its spoken cue,
Kokoro narration, synthesized music."""
import os, subprocess
import numpy as np, soundfile as sf, scipy.signal as ss
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro

D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O="/home/claude/work/ue/"; os.makedirs(O,exist_ok=True)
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
    text(d,"UNREAL ENGINE’S",M,290,92,fg); text(d,"NEW LICENSE SAYS",M,405,92,fg)
    block(d,570,380,fill=TC); text(d,"$10M",M+44,575,280,DARK)
    text(d,"Unreal Engine 5.9 · December 10, 2026",M,985,34,MUTE,FM)
def s1b(d,fg):
    block(d,1090,450,outline=fg)
    text(d,"NOT A NEW",M+44,1140,100,fg); text(d,"ROYALTY",M+44,1260,100,fg); text(d,"ALLOWANCE",M+44,1380,100,fg)
def s2a(d,fg):
    text(d,"SEAT LICENSE",M,290,100,fg); text(d,"for royalty-free work",M,425,48,MUTE)
    text(d,"$1M",M,540,190,MUTE); d.rectangle([M,665,M+int(d.textlength("$1M",font=F(FB,190))),683],fill=MUTE)
    block(d,810,330,fill=TC); text(d,"$10M",M+44,820,240,DARK)
    text(d,"company revenue, last 12 months",M,1170,36,MUTE,FM)
def s2b(d,fg):
    block(d,1270,380,outline=fg)
    text(d,"ONLY GAMES FOR",M+44,1300,76,fg); text(d,"THE PUBLIC?",M+44,1395,76,fg)
    text(d,"no seats, before or now",M+44,1540,48,fg,maxw=CW-60)
def s3a(d,fg):
    text(d,"ROYALTY",M,290,130,fg)
    text(d,"5%",M,480,400,fg)
    block(d,990,400,outline=fg)
    text(d,"after the first",M+44,1025,66,fg); text(d,"$1 MILLION",M+44,1125,118,fg); text(d,"per product",M+44,1280,66,fg)
    block(d,1460,150,fill=TC); text(d,"DID NOT MOVE",M+44,1488,76,DARK)
def item(d,y,s,fg):
    block(d,y,150,outline=fg); text(d,s,M+40,y+34,66,fg,maxw=CW-60)
def s4a(d,fg):
    text(d,"NOW NAMED AS",M,270,88,fg); text(d,"ROYALTY REVENUE",M,380,88,TC)
    item(d,530,"SPONSORSHIPS",fg); item(d,710,"BRAND DEALS",fg); item(d,890,"PLAYER DATA",fg)
def s4b(d,fg):
    block(d,1070,370,fill=TC)
    text(d,"SIMILAR GAMEPLAY",M+34,1090,72,DARK)
    text(d,"as written, can be enough",M+34,1200,52,DARK); text(d,"for a “Port” that shares",M+34,1275,52,DARK); text(d,"one $1M allowance",M+34,1350,52,DARK)
def s4c(d,fg):
    text(d,"SEQUELS?",M,1455,120,fg); text(d,"the license does not say",M,1610,46,PALE,FM)
def s5a(d,fg):
    text(d,"ENGINE",M,330,170,fg); text(d,"SOURCE",M,520,170,fg)
    d.rectangle([M,760,M+420,784],fill=TC)
    text(d,"Publish it to anyone,",M,840,66,fg); text(d,"license attached.",M,930,66,fg)
def s5b(d,fg):
    block(d,1120,360,outline=fg)
    text(d,"YOUR CHANGES:",M+44,1155,76,fg); text(d,"Epic gets a license",M+44,1270,66,fg); text(d,"to what you publish",M+44,1355,66,fg)
def s6a(d,fg):
    block(d,520,520,fill=INK)
    text(d,"FULL",M+50,570,150,CREAM); text(d,"ARTICLE",M+50,730,150,CREAM); text(d,"+ SOURCES BELOW",M+50,925,70,TC)
    text(d,"Not legal advice.",M,1130,56,MUTE)

# (dark, label, [(draw, narration)])
scenes=[
 (False,"THE HEADLINE",[(s1a,"Unreal Engine's new license says ten million dollars."),
                        (s1b,"That is not a new royalty allowance.")]),
 (False,"SEATS",[(s2a,"It is the seat line, for royalty free work. It rose from one million to ten million in company revenue."),
                 (s2b,"If you only make games for the public, you never needed seats.")]),
 (False,"ROYALTY",[(s3a,"The royalty numbers did not move. Five percent, after the first million dollars each product earns.")]),
 (True ,"NEW WORDING",[(s4a,"Two things did change. Sponsorships, brand deals and player data are now named as royalty revenue."),
                       (s4b,"And as written, substantially similar gameplay alone can make a product a port, sharing the original's allowance."),
                       (s4c,"The license does not say how that applies to sequels.")]),
 (False,"SOURCE CODE",[(s5a,"You can also publish engine source to anyone, with the license attached."),
                       (s5b,"Publish your own changes, though, and Epic gets a license to them.")]),
 (False,"SOURCES",[(s6a,"The full article and sources are below. This is not legal advice.")]),
]
SAY={}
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
out=D+"/video/unreal-eula-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"v.mp4","-i",O+"mix.wav","-map","0:v","-map","1:a","-c:v","copy",
                "-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",out],check=True)
with open(O+"narration.txt","w") as f:
    for _,label,steps in scenes: f.write(label+": "+" ".join(l for _,l in steps)+"\n")
print("wrote",out)
