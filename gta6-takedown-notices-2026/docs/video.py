"""Vertical short: 1080x1920 type-led frames, each element revealed on its spoken cue,
Kokoro narration, synthesized music."""
import os, subprocess
import numpy as np, soundfile as sf, scipy.signal as ss
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro

D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O="/home/claude/work/gt/"; os.makedirs(O,exist_ok=True)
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
    text(d,"TAKE-TWO’S",M,290,100,fg); text(d,"TAKEDOWNS",M,410,100,fg)
    block(d,590,370,fill=TC); text(d,"20 / 22",M+40,600,250,DARK)
    text(d,"GTA VI notices share one sentence",M,990,34,MUTE,FM)
def s1b(d,fg):
    block(d,1100,470,outline=fg)
    text(d,"“PRIOR TO",M+44,1140,100,fg); text(d,"TAKE-TWO’S",M+44,1260,100,fg); text(d,"COMMERCIAL RELEASE”",M+44,1380,66,TC)
def s2a(d,fg):
    text(d,"HEADLINES",M,290,130,fg); text(d,"SAID",M,440,130,fg)
    block(d,640,260,fill=TC); text(d,"“CONFIRMED”",M+30,700,104,DARK)
    text(d,"for a PC version of GTA VI",M,930,40,MUTE,FM)
def s2b(d,fg):
    block(d,1080,560,outline=fg)
    text(d,"THE SENTENCE NAMES",M+44,1120,60,fg)
    text(d,"NO PLATFORM",M+44,1230,92,fg); text(d,"NO DATE",M+44,1350,92,fg); text(d,"NO PRICE",M+44,1470,92,fg)
def s3a(d,fg):
    text(d,"TAKE-TWO’S",M,290,100,fg); text(d,"NOV 9 LINEUP",M,410,100,fg)
    text(d,"for GTA VI",M,545,48,MUTE)
    block(d,650,170,fill=TC); text(d,"PS5",M+44,670,120,DARK)
    block(d,860,170,fill=TC); text(d,"XBOX SERIES X|S",M+44,895,86,DARK)
    text(d,"PC is not listed",M,1070,50,fg)
def s3b(d,fg):
    block(d,1190,500,outline=fg)
    text(d,"A FAIR READING",M+44,1225,70,TC); text(d,"A further release,",M+44,1335,62,fg)
    text(d,"most plausibly PC.",M+44,1425,62,fg); text(d,"An inference, not an",M+44,1515,50,MUTE); 
    text(d,"announcement.",M+44,1575,50,MUTE)
def s4a(d,fg):
    text(d,"DEC 1",M,290,150,fg)
    block(d,500,250,fill=TC); text(d,"11 NOTICES",M+40,540,150,DARK)
    text(d,"about",M,790,56,MUTE); text(d,"7,900",M,860,300,fg)
    text(d,"repositories",M,1205,80,fg)
def s4b(d,fg):
    block(d,1345,345,outline=fg)
    text(d,"WHOLE FORK NETWORKS",M+44,1375,60,fg)
    text(d,"not 7,900",M+44,1460,100,TC); text(d,"separate projects",M+44,1590,60,fg)
def s4c(d,fg):
    text(d,"1 OF THE 11",M,290,120,fg)
    block(d,470,400,fill=TC)
    text(d,"A FAN REMAKE",M+40,500,96,DARK); text(d,"OF AN ARCADE",M+40,615,96,DARK); text(d,"MINIGAME",M+40,730,96,DARK)
    text(d,"not a PC port",M,930,70,fg)
def s5a(d,fg):
    text(d,"KNOW",M,290,100,CREAM); text(d,"20 of 22 share the sentence",M,420,56,CREAM,maxw=CW)
    text(d,"THINK",M,640,100,TC); text(d,"It points to a further release",M,770,50,CREAM,maxw=CW)
    text(d,"DON’T KNOW",M,990,100,CREAM); text(d,"Whether it is a plan,",M,1120,56,CREAM); text(d,"or when.",M,1195,56,CREAM)
def s6a(d,fg):
    block(d,520,520,fill=INK)
    text(d,"FULL",M+50,570,150,CREAM); text(d,"ARTICLE",M+50,730,150,CREAM); text(d,"+ SOURCES BELOW",M+50,925,70,TC)
    text(d,"Narration is a synthetic voice.",M,1130,48,MUTE)

# (dark, label, [(draw, narration)])
scenes=[
 (False,"THE SENTENCE",[(s1a,"Take-Two's GTA VI takedown notices repeat one sentence. Twenty of twenty two."),
                        (s1b,"It says a PC version was built prior to Take-Two's commercial release.")]),
 (False,"THE HEADLINES",[(s2a,"Several outlets called that a confirmed PC version."),
                         (s2b,"But it names no platform, no date, no price.")]),
 (False,"THE LINEUP",[(s3a,"Take-Two's November lineup lists only PS5, and Xbox Series X and S."),
                      (s3b,"A fair reading: a further release, most plausibly PC. An inference, not an announcement.")]),
 (False,"THE COUNTS",[(s4a,"The counts are looser too. Eleven notices on December first reached about 7,900 repositories."),
                      (s4b,"Those are whole fork networks, not separate projects.")]),
 (False,"THE ODD ONE",[(s4c,"One of the eleven was an arcade minigame remake, not a port.")]),
 (True ,"KNOW / THINK",[(s5a,"We know the sentence is real. We think it points to a further release. We don't know if it is a plan, or when.")]),
 (False,"SOURCES",[(s6a,"The full article, with sources, is below.")]),
]
SAY={"GTA VI":"G T A six","Take-Two":"Take Two","X|S":"X and S","7,900":"seven thousand nine hundred","13,900":"thirteen thousand nine hundred"}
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
out=D+"/video/gta6-takedown-notices-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"v.mp4","-i",O+"mix.wav","-map","0:v","-map","1:a","-c:v","copy",
                "-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",out],check=True)
with open(O+"narration.txt","w") as f:
    for _,label,steps in scenes: f.write(label+": "+" ".join(l for _,l in steps)+"\n")
print("wrote",out)
