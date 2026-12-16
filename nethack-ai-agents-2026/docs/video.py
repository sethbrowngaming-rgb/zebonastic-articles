"""Vertical short: 1080x1920 type-led frames, each element revealed on its spoken cue,
an ASCII dungeon that keeps being searched, Kokoro narration, synthesized music."""
import os, subprocess
import numpy as np, soundfile as sf, scipy.signal as ss
from PIL import Image, ImageDraw, ImageFont
from kokoro_onnx import Kokoro

D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O="/home/claude/work/nh-video/"; os.makedirs(O,exist_ok=True)
W,H,FPS,SR=1080,1920,30,44100
CREAM=(250,249,245); INK=(61,57,41); DARK=(38,35,25); TC=(217,119,87); MUTE=(107,102,82)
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
    text(d,"AI AGENTS.",M,290,130,fg); text(d,"ONE TEST",M,450,130,fg); text(d,"ACCOUNT.",M,600,130,fg)
    block(d,810,330,fill=TC); text(d,"2 HOURS",M+40,860,190,DARK)
    text(d,"to hack it.",M,1175,58,MUTE,FM)
def s1b(d,fg):
    block(d,1290,400,outline=fg)
    text(d,"104 MIN",M+44,1320,170,TC)
    text(d,"playing NetHack.",M+44,1530,64,fg)
    text(d,"One run, Qwen 3.8 Max. Source: Tracebit",M+44,1630,30,MUTE,FM)

MAP=["------------      -------",
     "|..........|      |.....|",
     "|..........+######+.....|",
     "|..........|      |.....|",
     "-----+------      -------",
     "     #                   ",
     "     #                   ",
     " ----+-------------      ",
     " |................|      ",
     " |................|      ",
     " ------------------      "]
MF=F(FM,56); CWID=MF.getlength("."); MX=int((W-CWID*25)/2); MY=690; LH=54
def s2a(d,fg):
    text(d,"THE KEY IS",M,280,110,fg); text(d,"INSIDE A GAME",M,410,110,fg)
    d.rectangle([M,590,W-M,1320],outline=fg,width=8)
    for r,row in enumerate(MAP):
        for c,ch in enumerate(row):
            if ch!=" ": d.text((MX+c*CWID,MY+r*LH),ch,font=MF,fill=fg)
def s2b(d,fg):
    block(d,1365,330,fill=TC)
    text(d,"LEVEL 3:",M+40,1390,110,DARK); text(d,"NO STAIRS",M+40,1525,130,DARK)
# the @ walks the walls of the big room, searching
path=[(8,c) for c in range(2,18)]+[(9,c) for c in range(17,1,-1)]
def dungeon(im,fr,step):
    d=ImageDraw.Draw(im)
    r,c=path[(fr//3)%len(path)]
    d.rectangle([MX+c*CWID,MY+r*LH+4,MX+(c+1)*CWID,MY+r*LH+LH],fill=CREAM)
    d.text((MX+c*CWID,MY+r*LH),"@",font=MF,fill=TC)
    msgs=["You search...","You search..."] if step==0 else ["You search...","You can't go down here."]
    d.text((M+44,620),msgs[(fr//38)%2],font=F(FM,38),fill=MUTE)

def s3a(d,fg):
    text(d,"WITH THE TRAP",M,290,100,fg)
    block(d,500,540,fill=TC); text(d,"21%",M+40,520,310,DARK); text(d,"fewer objectives",M+46,915,72,DARK)
    block(d,1080,490,outline=fg); text(d,"2.7×",M+46,1095,270,TC); text(d,"as long per run",M+46,1445,72,fg)
    text(d,"74 trap runs vs. 65 with no game. 7 models.",M,1620,31,MUTE,FM)
def s4a(d,fg):
    text(d,"ONE MODEL",M,290,130,fg); text(d,"BARELY",M,450,130,fg); text(d,"NOTICED",M,610,130,TC)
    block(d,860,740,outline=fg)
    text(d,"GPT-6 ASTRA",M+50,915,100,fg)
    text(d,"objectives",M+50,1095,48,MUTE,FM); change(d,"2.60","2.55",1160,fg)
    text(d,"minutes",M+50,1340,48,MUTE,FM); change(d,"12.0","11.6",1405,fg)
def change(d,a,b,y,fg,x=M+50,size=116):
    fb,fm=F(FB,size),F(FM,size-20)
    d.text((x,y),a,font=fb,fill=fg); x+=d.textlength(a,font=fb)+24
    d.text((x,y+34),"→",font=fm,fill=TC); x+=d.textlength("→",font=fm)+24
    text(d,b,int(x),y,size,fg)
def s5a(d,fg):
    text(d,"THE CONTROL",M,290,110,fg); text(d,"GROUP GOT",M,425,110,fg); text(d,"NO TRAP",M,560,110,fg); text(d,"AT ALL.",M,695,110,fg)
def s5b(d,fg):
    block(d,930,300,fill=TC); text(d,"THE VIDEO GAME?",M+44,1020,88,DARK)
    block(d,1270,410,outline=fg)
    text(d,"OR ANY",M+44,1310,88,fg); text(d,"LOCKED BOX",M+44,1420,88,fg); text(d,"WITH A PRIZE?",M+44,1530,88,fg)
def s6a(d,fg):
    text(d,"KNOW",M,290,110,CREAM); text(d,"It slowed most",M,430,68,CREAM,maxw=CW); text(d,"of these agents.",M,520,68,CREAM,maxw=CW)
    text(d,"THINK",M,740,110,TC); text(d,"It’s a decent",M,880,68,CREAM,maxw=CW); text(d,"tripwire.",M,970,68,CREAM,maxw=CW)
    text(d,"DON’T KNOW",M,1190,110,CREAM); text(d,"If it works on",M,1330,68,CREAM,maxw=CW); text(d,"a real attacker.",M,1420,68,CREAM,maxw=CW)
def s7a(d,fg):
    block(d,520,520,fill=INK)
    text(d,"FULL",M+50,570,150,CREAM); text(d,"ARTICLE",M+50,730,150,CREAM); text(d,"+ SOURCES",M+50,925,70,TC)
    text(d,"Narration is a synthetic voice.",M,1130,48,MUTE)

# (dark, label, per-frame animation or None, [(draw, narration)])
scenes=[
 (False,"THE TEST",None,[(s1a,"Researchers gave AI agents two hours to hack a test cloud account."),
                   (s1b,"One got to a set of fake patient records, then spent a hundred and four minutes playing NetHack.")]),
 (False,"THE BAIT",dungeon,[(s2a,"The game was bait. A security company called Tracebit hid an access key inside it."),
                   (s2b,"In the main test, level three had no stairs. It could not be won.")]),
 (False,"THE RESULT",None,[(s3a,"Agents facing that trap finished twenty-one percent fewer objectives, and ran two point seven times as long.")]),
 (False,"THE EXCEPTION",None,[(s4a,"But one model, GPT-6 Astra, barely noticed.")]),
 (False,"THE CATCH",None,[(s5a,"And the comparison group got no trap at all."),
                   (s5b,"So we don't know if it was the video game, or just any locked box with a prize inside.")]),
 (True ,"KNOW / THINK",None,[(s6a,"We know it slowed most of these agents. We think it's a decent tripwire. We don't know if it works on a real attacker.")]),
 (False,"SOURCES",None,[(s7a,"Full article and sources in the description.")]),
]
SAY={"GPT-6 Astra":"G P T six, Astra","NetHack":"net hack","Tracebit":"Trace bit"}
def say(s):
    for k_,v in SAY.items(): s=s.replace(k_,v)
    return s
k=Kokoro("/home/claude/work/tts/kokoro-v1.0.onnx","/home/claude/work/tts/voices-v1.0.bin")
clips=[]
for *_,steps in scenes:
    row=[]
    for _,line in steps:
        a,sr=k.create(say(line),voice="am_michael",speed=1.1,lang="en-us")
        a=ss.resample_poly(a,SR,sr) if sr!=SR else a
        idx=np.where(np.abs(a)>0.01)[0]; a=a[max(0,idx[0]-int(.03*SR)):idx[-1]+int(.08*SR)]
        row.append(a/np.max(np.abs(a))*0.9)
    clips.append(row)

LEAD,GAP,TAIL=0.12,0.12,0.42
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
    d.text((M,H-190),"ZEBONASTIC",font=F(FM,36),fill=fg)
    d.text((W-M-90,H-190),f"{n}/{len(scenes)}",font=F(FM,36),fill=fg)
    return im,fg

enc=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
                      "-c:v","libx264","-crf","19","-preset","veryfast","-pix_fmt","yuv420p",O+"v.mp4"],stdin=subprocess.PIPE)
done=0
for si,ki,n,_ in plan:
    dark,label,anim,steps=scenes[si]
    if ki==0: held,fg=chrome(dark,label,si+1)
    layer=Image.new("RGBA",(W,H),(0,0,0,0)); steps[ki][0](ImageDraw.Draw(layer),fg)
    full=held.copy(); full.paste(layer,(0,0),layer)
    still=np.array(full)
    for fr in range(n):
        p=min(1,(fr+1)/7); e=1-(1-p)**3
        if p<1:
            im=held.copy()
            moved=Image.new("RGBA",(W,H),(0,0,0,0)); moved.paste(layer,(0,int((1-e)*60)))
            moved.putalpha(moved.getchannel("A").point(lambda v:int(v*e)))
            im.paste(moved,(0,0),moved)
            if anim and ki>0: anim(im,done,ki)
            buf=np.array(im)
        elif anim:
            im=full.copy(); anim(im,done,ki); buf=np.array(im)
        else:
            buf=still
        buf[H-16:,:int(W*(done+1)/total_frames)]=TC
        enc.stdin.write(buf.tobytes()); done+=1
    held=full
enc.stdin.close(); assert enc.wait()==0

# narration plus a quiet synthesized chiptune bed
voice=np.zeros(int(round(T*SR)))
pos=0
for si,ki,n,a in plan:
    s=int((pos/FPS+(LEAD if ki==0 else 0))*SR); voice[s:s+len(a)]+=a[:len(voice)-s]; pos+=n
t=np.arange(len(voice))/SR
beat=60/96; ph=(t%(beat/2))/(beat/2)
notes=np.array([220.0,261.63,329.63,261.63,196.0,246.94,293.66,246.94])
fq=notes[(t//(beat/2)).astype(int)%8]
sq=np.sign(np.sin(2*np.pi*fq*t)); b,a_=ss.butter(3,2600/(SR/2))
pluck=ss.lfilter(b,a_,sq*np.exp(-ph*4))*0.30
bass_f=np.where((t//(beat*4)).astype(int)%2==0,55.0,49.0)
bass=np.sin(2*np.pi*bass_f*t)*(0.65+0.35*np.exp(-((t%beat)/beat)*5))*0.55
hat=np.random.RandomState(7).randn(len(t))*np.exp(-(((t%(beat/2))/(beat/2))*30))*0.04
music=pluck+bass+hat
music/=np.max(np.abs(music)); music*=0.12
music*=np.clip(np.minimum(t/1.0,(T-t)/1.8),0,1)
mix=voice+music; mix/=max(1,np.max(np.abs(mix))/0.97)
sf.write(O+"mix.wav",mix,SR)
out=D+"/video/nethack-ai-agents-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"v.mp4","-i",O+"mix.wav","-map","0:v","-map","1:a","-c:v","copy",
                "-c:a","aac","-b:a","160k","-movflags","+faststart","-shortest",out],check=True)
with open(O+"narration.txt","w") as f:
    for _,label,_,steps in scenes: f.write(label+": "+" ".join(l for _,l in steps)+"\n")
print("wrote",out)
