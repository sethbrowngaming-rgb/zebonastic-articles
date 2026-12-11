"""Vertical short: 1080x1920 type-led frames, each element revealed on its spoken cue,
Kokoro narration, synthesized music."""
import os, subprocess
import numpy as np, soundfile as sf, scipy.signal as ss
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro

D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O="/home/claude/work/mh/"; os.makedirs(O,exist_ok=True)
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
    text(d,"THE NEXT HALO",M,290,112,fg)
    block(d,470,300,fill=TC); text(d,"METHODICAL",M+34,500,96,DARK); text(d,"GAMES",M+34,615,96,DARK)
    text(d,"named by Activision, Dec 3, 2026",M,805,38,MUTE,FM)
def s1b(d,fg):
    block(d,940,330,outline=fg)
    text(d,"RALEIGH, NC",M+44,975,100,fg); text(d,"a dedicated Activision",M+44,1110,46,MUTE)
    text(d,"studio for Halo",M+44,1170,46,MUTE)
def s2a(d,fg):
    text(d,"$15M",M,250,300,fg)
    text(d,"seed round, November 2022",M,640,56,fg); text(d,"team of nine people",M,715,56,fg)
    text(d,"GamesBeat; Lightspeed",M,810,40,PALE,FM)
def s2b(d,fg):
    block(d,990,420,fill=TC)
    text(d,"NO GAME",M+34,1020,110,DARK); text(d,"RELEASED",M+34,1145,110,DARK)
    text(d,"its 2022 project never appeared",M+34,1310,38,DARK,FM,maxw=CW-50)
def card(d,y,title,sub,fg):
    block(d,y,235,outline=fg)
    text(d,title,M+40,y+38,66,fg,maxw=CW-60); text(d,sub,M+40,y+145,40,PALE if fg==CREAM else MUTE,FM,maxw=CW-60)
def s3a(d,fg):
    text(d,"5 YEARS",M,270,170,fg); text(d,"since Halo Infinite, Dec 2021",M,480,44,MUTE,FM)
def s3b(d,fg): card(d,620,"LONGEST GAP","6.1 years, Halo 5 to Infinite",fg)
def s3c(d,fg):
    card(d,890,"NO DATE","no platforms or engine either",fg)
    text(d,"as of Dec 10, 2026",M,1165,36,PALE,FM)
def s4a(d,fg):
    text(d,"NEW STUDIOS,",M,270,104,fg); text(d,"FIRST GAMES",M,395,104,TC)
    card(d,560,"343 INDUSTRIES","~5 years to Halo 4",fg)
def s4b(d,fg): card(d,830,"RESPAWN","under 4 years to Titanfall",fg)
def s4c(d,fg):
    card(d,1100,"THE INITIATIVE","closed after ~7 years, no game",fg)
    text(d,"three cases, not a forecast",M,1375,36,PALE,FM)
def s5a(d,fg):
    text(d,"STILL",M,330,160,fg); text(d,"UNKNOWN",M,520,160,fg)
    d.rectangle([M,760,M+420,784],fill=TC)
    text(d,"How big is Methodical now?",M,830,56,fg); text(d,"Why did Activision pick it?",M,910,56,fg)
def s5b(d,fg):
    block(d,1110,330,fill=INK)
    text(d,"FULL ARTICLE",M+40,1155,98,CREAM); text(d,"+ SOURCES BELOW",M+40,1295,70,TC)

# (dark, label, [(draw, narration)])
scenes=[
 (False,"THE NEWS",[(s1a,"On December third, Activision named Methodical Games to lead development of the next Halo."),
                    (s1b,"The Raleigh studio becomes a dedicated Activision studio.")]),
 (True ,"THE STUDIO",[(s2a,"Methodical raised fifteen million dollars in twenty twenty-two, with a team of nine."),
                      (s2b,"By every available account, it has never released a game.")]),
 (False,"THE GAP",[(s3a,"It has been five years since Halo Infinite."),
                   (s3b,"The longest gap so far was just over six."),
                   (s3c,"No date, platforms or engine have been announced.")]),
 (True ,"COMPARISONS",[(s4a,"343 Industries, built for Halo, took about five years to ship its first Halo game."),
                       (s4b,"Respawn, which Methodical's studio head helped found, shipped Titanfall in under four."),
                       (s4c,"The Initiative closed after about seven years, with no game.")]),
 (False,"OPEN",[(s5a,"Still unknown: how big Methodical is now, and why Activision chose it."),
                (s5b,"The full article and sources are below.")]),
]
SAY={"343":"Three forty-three"}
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
out=D+"/video/methodical-halo-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"v.mp4","-i",O+"mix.wav","-map","0:v","-map","1:a","-c:v","copy",
                "-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",out],check=True)
with open(O+"narration.txt","w") as f:
    for _,label,steps in scenes: f.write(label+": "+" ".join(l for _,l in steps)+"\n")
print("wrote",out)
