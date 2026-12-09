"""Vertical short: 1080x1920 type-led frames, each element revealed on its spoken cue,
Kokoro narration, synthesized music."""
import os, subprocess
import numpy as np, soundfile as sf, scipy.signal as ss
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro

D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O="/home/claude/work/gd/"; os.makedirs(O,exist_ok=True)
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
    text(d,"GODOT",M,300,170,fg); text(d,"CONSOLE PORTS",M,500,100,fg)
    block(d,680,250,fill=TC); text(d,"SET TO GO FREE",M+34,712,86,DARK)
    text(d,"for approved developers",M+34,858,40,DARK,FM)
def s1b(d,fg):
    block(d,1040,445,outline=fg)
    text(d,"W4 GAMES",M+44,1075,84,fg); text(d,"donated its porting tech to",M+44,1200,46,MUTE)
    text(d,"THE GODOT",M+44,1270,66,fg); text(d,"FOUNDATION",M+44,1345,66,fg)
def s2a(d,fg):
    text(d,"FREE VERSION",M,320,96,fg); text(d,"NOT YET",M,445,150,TC)
    text(d,"2027",M,680,300,fg); text(d,"target, no exact date",M,1060,52,PALE,FM)
def s2b(d,fg):
    block(d,1220,300,fill=TC)
    text(d,"W4 STANDALONE LICENSES",M+34,1262,58,DARK,maxw=CW-50)
    text(d,"NO LONGER SOLD",M+34,1370,84,DARK)
def s3a(d,fg):
    text(d,"TEAMS UP TO 8",M,300,104,fg); text(d,"announced yearly price",M,445,48,MUTE,FM)
    text(d,"1 PLATFORM",M,620,62,fg)
    d.rectangle([M,720,M+340,880],fill=INK); text(d,"$800",M+375,725,112,fg)
def s3b(d,fg):
    text(d,"3 PLATFORMS",M,1000,62,fg)
    d.rectangle([M,1100,M+850,1260],fill=TC); text(d,"$2,000",M,1290,200,fg)
    text(d,"W4, December 2023",M,1550,42,MUTE,FM)
def card(d,y,title,sub,fg):
    block(d,y,235,outline=fg)
    text(d,title,M+40,y+38,66,fg,maxw=CW-60); text(d,sub,M+40,y+145,40,MUTE,FM,maxw=CW-60)
def s4a(d,fg):
    text(d,"WHAT STAYS",M,290,112,fg); card(d,470,"APPROVAL","from the console maker",fg)
def s4b(d,fg): card(d,740,"NDA","source access is restricted",fg)
def s4c(d,fg): card(d,1010,"DEV HARDWARE","may still cost money",fg)
def s4d(d,fg): card(d,1280,"ADAPTING YOUR GAME","still your job",fg)
def route(d,y,title,sub,fill):
    block(d,y,260,fill=fill)
    text(d,title,M+40,y+45,68,DARK,maxw=CW-60); text(d,sub,M+40,y+165,40,DARK,FM,maxw=CW-60)
def s5a(d,fg):
    text(d,"UNTIL THEN",M,290,118,fg); route(d,500,"W4 SERVICES","paid, early port access",TC)
def s5b(d,fg): route(d,800,"PORTING PARTNER","some also publish",CREAM)
def s5c(d,fg):
    route(d,1100,"BUILD YOUR OWN","needs platform SDK access",CREAM)
    text(d,"Routes listed in the sources",M,1440,40,PALE,FM)
def s6a(d,fg):
    text(d,"NO EXACT",M,420,160,fg); text(d,"DATE YET",M,620,160,fg)
    d.rectangle([M,860,M+420,884],fill=TC)
def s6b(d,fg):
    block(d,1040,330,fill=INK)
    text(d,"FULL ARTICLE",M+40,1085,98,CREAM); text(d,"+ SOURCES BELOW",M+40,1225,70,TC)

# (dark, label, [(draw, narration)])
scenes=[
 (False,"THE NEWS",[(s1a,"Console porting for Godot is set to become free for approved developers."),
                    (s1b,"W four Games has donated its porting tech to the Godot Foundation.")]),
 (True ,"THE CATCH",[(s2a,"But the free version isn't here yet. The target is twenty twenty-seven."),
                     (s2b,"And W four says it no longer sells standalone console licenses.")]),
 (False,"THE OLD PRICE",[(s3a,"For teams of up to eight, the announced price was eight hundred dollars a year for one platform,"),
                         (s3b,"and two thousand for three.")]),
 (False,"STILL REQUIRED",[(s4a,"Releasing it yourself? You still need the console maker's approval."),
                          (s4b,"The code stays behind a non-disclosure agreement."),
                          (s4c,"Hardware may still cost money."),
                          (s4d,"And adapting your game is your job.")]),
 (True ,"THE GAP",[(s5a,"Until the free ports arrive, you could pay W four for services,"),
                   (s5b,"find a porting partner,"),
                   (s5c,"or build your own port.")]),
 (False,"OPEN",[(s6a,"No exact date has been set."),
                (s6b,"The full article and sources are below.")]),
]

# ---- narration, one clip per step so reveals land on cue
k=Kokoro("/home/claude/work/kokoro-v1.0.onnx","/home/claude/work/voices-v1.0.bin")
clips=[]
for _,_,steps in scenes:
    row=[]
    for _,line in steps:
        a,sr=k.create(line,voice="am_michael",speed=1.1,lang="en-us")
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
out=D+"/video/godot-console-donation-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"v.mp4","-i",O+"mix.wav","-map","0:v","-map","1:a","-c:v","copy",
                "-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",out],check=True)
with open(O+"narration.txt","w") as f:
    for _,label,steps in scenes: f.write(label+": "+" ".join(l for _,l in steps)+"\n")
print("wrote",out)
