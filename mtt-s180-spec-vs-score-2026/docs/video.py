"""Vertical short, 1080x1920. Each element appears on its spoken line; the measured narration is the clock.
Voice and pace: the brutalist.art narration setup (Kokoro am_onyx at normal speed), through tts_kokoro.py. Script written in its "Teardown" register.
Music: synthesized here from scratch.
Usage: python video.py <work folder> [stills]"""
import os,re,subprocess,sys,wave
import numpy as np, scipy.signal as ss
from PIL import Image,ImageDraw,ImageFont
DOC=os.path.dirname(os.path.abspath(__file__)); D=os.path.dirname(DOC); O=sys.argv[1]; os.makedirs(O,exist_ok=True)
W,H,FPS,SR=1080,1920,30,44100
CREAM=(250,249,245);INK=(61,57,41);DARK=(38,35,25);TC=(217,119,87);MUTE=(107,102,82);PALE=(233,230,218)
FB="C:/Windows/Fonts/ariblk.ttf";FS="C:/Windows/Fonts/arialbd.ttf";FM="C:/Windows/Fonts/consolab.ttf"
F=lambda p,s:ImageFont.truetype(p,s)
M=80;CW=W-2*M
def text(d,s,x,y,size,fill,font=FB,maxw=None):
    lim=maxw or (W-M-x-(30 if x>M else 0))
    while d.textlength(s,font=F(font,size))>lim: size-=2
    f=F(font,size)
    d.text((x,y),s,font=f,fill=fill)
def block(d,y,h,fill=None,outline=None,x=M,w=CW): d.rectangle([x,y,x+w,y+h],fill=fill,outline=outline,width=8 if outline else 1)
def bar(d,y,h,v,fill,out,full=100): d.rectangle([M,y,M+int(CW*v/full),y+h],fill=fill,outline=out,width=8)
def row(d,y,t,s,fill,c,h=270,line=INK): block(d,y,h,fill=fill,outline=line); text(d,t,M+45,y+35,86,c); text(d,s,M+45,y+155,50,c,FS)
def s1a(d,fg): text(d,"MTT S180",M,265,170,fg); block(d,500,330,fill=TC); text(d,"96 GB",M+45,500,180,DARK); text(d,"of memory. Made by Moore Threads",M+45,745,50,DARK,FS)
def s1b(d,fg):
    text(d,"Peak computing power, in teraflops",M,890,48,MUTE,FS)
    bar(d,960,150,57.6,TC,INK,60); text(d,"S180: 57.6",M+40,978,88,DARK)
    bar(d,1130,150,56.3,INK,INK,60); text(d,"RTX 5080: 56.3",M+40,1148,88,CREAM)
def s2a(d,fg): text(d,"3DMARK",M,265,150,fg); text(d,"Speed Way, one filmed run",M,460,54,PALE,FS); bar(d,540,190,3461,TC,CREAM,9379); text(d,"S180",M+int(CW*3461/9379)+30,548,66,PALE,FS); text(d,"3,461",M+int(CW*3461/9379)+30,622,84,fg)
def s2b(d,fg):
    bar(d,770,190,3570,CREAM,CREAM,9379); text(d,"RTX 5060",M+int(CW*3570/9379)+30,778,66,PALE,FS); text(d,"3,570",M+int(CW*3570/9379)+30,852,84,fg)
    bar(d,1000,190,9379,CREAM,CREAM,9379); text(d,"RTX 5080: 9,379",M+40,1035,100,DARK)
    text(d,"NVIDIA: middle score of public uploads",M,1230,46,PALE,FS)
def s3a(d,fg):
    text(d,"TERAFLOPS",M,270,150,fg); text(d,"RTX 5080",M,470,54,MUTE,FS)
    text(d,"10,752 cores",M,550,84,fg,FM); text(d,"× 2 per tick",M,660,84,fg,FM); text(d,"× 2.62 GHz",M,770,84,fg,FM)
    block(d,880,10,fill=INK); text(d,"= 56.3",M,910,130,fg,FM)
def s3b(d,fg): block(d,1110,230,fill=TC); text(d,"A CEILING",M+45,1140,140,DARK)
def s4a(d,fg):
    text(d,"POINTS",M,265,150,fg); text(d,"from each teraflop, in Speed Way",M,460,54,PALE,FS)
    for i,(n,v) in enumerate([("RTX 5070",193),("RTX 5060",186),("RTX 5080",166),("RTX 5090",140)]):
        y=540+i*140; bar(d,y,115,v,CREAM,CREAM,193); text(d,f"{n}: {v}",M+35,y+20,66,DARK)
def s4b(d,fg): bar(d,1110,150,60,TC,TC,193); text(d,"S180: 60",M+int(CW*60/193)+30,1130,96,fg)
def s5a(d,fg): text(d,"3,461?",M,265,200,fg); text(d,"One run, at the company’s own event",M,535,52,MUTE,FS)
def s5b(d,fg):
    text(d,"APPROVED DRIVERS",M,640,54,MUTE,FM)
    for i,n in enumerate(["AMD","NVIDIA","INTEL"]): block(d,720+i*120,100,fill=INK); text(d,n,M+40,723+i*120,64,CREAM); text(d,"LISTED",M+640,742+i*120,54,CREAM,FM)
def s5c(d,fg): block(d,1080,200,fill=TC); text(d,"MOORE THREADS",M+40,1085,84,DARK); text(d,"NOT ON THE LIST",M+40,1204,54,DARK,FM); text(d,"UL Solutions, read December 30, 2026",M,1310,44,MUTE,FS)
def s6a(d,fg):
    text(d,"THE S80",M,265,150,fg); text(d,"Moore Threads, 2022. Teraflops",M,470,54,PALE,FS)
    bar(d,535,130,14.4,TC,TC,14.4); text(d,"MTT S80: 14.4",M+35,555,76,DARK)
    bar(d,685,130,2.98,CREAM,CREAM,14.4); text(d,"GTX 1650: 3.0",M+int(CW*2.98/14.4)+30,705,76,fg)
def s6b(d,fg):
    text(d,"Frames per second, four games, 1080p",M,870,54,PALE,FS)
    bar(d,945,130,42,TC,TC,117); text(d,"MTT S80: 42",M+int(CW*42/117)+30,965,76,fg)
    bar(d,1095,130,117,CREAM,CREAM,117); text(d,"GTX 1650: 117",M+35,1115,76,DARK)
    text(d,"ComputerBase, 2024. Different processors.",M,1265,44,PALE,FS)
def s7a(d,fg): text(d,"5080 OR 5060?",M,270,130,fg); block(d,480,330,outline=INK); text(d,"NOT KNOWN",M+45,510,125,INK); text(d,"No game frame rates published",M+45,690,54,INK,FS)
def s7b(d,fg):
    block(d,860,430,fill=TC); text(d,"WAIT FOR",M+45,890,110,DARK); text(d,"REAL GAMES",M+45,1020,110,DARK); text(d,"Named games, stated settings,",M+45,1155,48,DARK,FS); text(d,"tested by someone else",M+45,1212,48,DARK,FS)
def s8(d,fg):
    text(d,"96 GIGABYTES",M,290,150,fg); block(d,520,560,fill=CREAM); text(d,"FULL",M+50,550,150,DARK); text(d,"ARTICLE",M+50,720,150,DARK); text(d,"+ SOURCES",M+50,915,80,TC)
    text(d,"Narration is a synthetic voice.",M,1130,44,PALE,FS)

scenes=[(False,"THE HEADLINE",[(s1a,"China has a new graphics card with 96 gigabytes of memory."),(s1b,"On paper, it matches an RTX 5080.")]),
(True,"THE SCORE",[(s2a,"Then someone filmed it running a benchmark."),(s2b,"It landed just under an RTX 5060.")]),
(False,"THE MACHINE",[(s3a,"Teraflops are a sum. Cores, times clock speed."),(s3b,"That’s the most a chip could do. Not what you get.")]),
(True,"THE RATIO",[(s4a,"In this test, NVIDIA cards get 140 points or more per teraflop."),(s4b,"This one got 60.")]),
(False,"THE CATCH",[(s5a,"But don’t trust that score yet, either."),(s5b,"The test’s maker says to compare approved drivers only."),(s5c,"Moore Threads isn’t on the list.")]),
(True,"THE OLD CARD",[(s6a,"Its 2022 gaming card had almost five times the teraflops of a GTX 1650."),(s6b,"And about a third of the frame rate.")]),
(False,"THE READ",[(s7a,"So, is it a 5080 or a 5060? The public numbers can’t say."),(s7b,"Wait for frame rates in real games.")]),
(True,"THE REST",[(s8,"Full article in the description.")])]
SAY=[("Its 2022","Its twenty twenty two"),("RTX 5080","R T X fifty eighty"),("RTX 5060","R T X fifty sixty"),("GTX 1650","G T X sixteen fifty"),("a 5080","a fifty eighty"),("a 5060","a fifty sixty"),("96","ninety six"),("140","one hundred forty"),("got 60","got sixty"),("NVIDIA","Nvidia")]
def say(s):
    for a,b in SAY: s=s.replace(a,b)
    return s.replace("’","'")
lines=[l for *_,st in scenes for _,l in st]
PY=sys.executable  # run this script with the Python that has kokoro_onnx, scipy and PIL (3.12 here)
import hashlib,shutil
said=[say(l) for l in lines]; C=O+"/voice"; os.makedirs(C,exist_ok=True); key=lambda l:C+"/"+hashlib.sha1(l.encode()).hexdigest()[:12]+".wav"
todo=[l for l in dict.fromkeys(said) if not os.path.exists(key(l))]  # only voice the lines that changed
if todo:
    T0=O+"/todo"; os.makedirs(T0,exist_ok=True); open(T0+"/lines.txt","w",encoding="utf-8").write("\n".join(todo))
    subprocess.run([PY,"-X","utf8",DOC+"/tts_kokoro.py",os.path.expanduser("~/grw-references/brutalist.art"),T0+"/lines.txt",T0],check=True)
    for i,l in enumerate(todo): shutil.copy(f"{T0}/{i:02d}.wav",key(l))
for i,l in enumerate(said): shutil.copy(key(l),f"{O}/{i:02d}.wav")
def load(i):
    subprocess.run(["ffmpeg","-y","-v","error","-i",f"{O}/{i:02d}.wav","-ar",str(SR),"-ac","1",f"{O}/r{i:02d}.wav"],check=True)
    with wave.open(f"{O}/r{i:02d}.wav") as w: a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
    ix=np.where(np.abs(a)>.01)[0]; a=a[max(0,ix[0]-int(.03*SR)):ix[-1]+int(.08*SR)]
    return a/np.max(np.abs(a))*.9
clips=[load(i) for i in range(len(lines))]
LEAD,GAP,TAIL=.12,.2,.35; plan=[];c=0
for si,(_,_,st) in enumerate(scenes):
    for ki in range(len(st)):
        a=clips[c];c+=1
        plan.append((si,ki,int(round((len(a)/SR+(LEAD if ki==0 else 0)+(TAIL if ki==len(st)-1 else GAP))*FPS)),a))
N=sum(p[2] for p in plan);T=N/FPS;print("seconds",round(T,2));assert T<59
def chrome(dark,label,n):
    bg,fg=(DARK,CREAM) if dark else (CREAM,INK); im=Image.new("RGB",(W,H),bg);d=ImageDraw.Draw(im);f=F(FM,38)
    d.rectangle([M,150,M+int(d.textlength(label,font=f))+44,222],fill=fg); d.text((M+22,166),label,font=f,fill=bg)
    d.text((M,H-140),"ZEBONASTIC",font=F(FM,36),fill=fg); pg=f"{n}/{len(scenes)}"; d.text((W-M-d.textlength(pg,font=F(FM,36)),H-140),pg,font=F(FM,36),fill=fg)
    return im,fg
def caption(im,s,fg):
    d=ImageDraw.Draw(im);f=F(FS,46);rows=[""]
    for w in s.split():
        t=(rows[-1]+" "+w).strip()
        if d.textlength(t,font=f)>CW: rows.append(w)
        else: rows[-1]=t
    assert len(rows)<=3,s
    d.rectangle([M,1430,M+90,1440],fill=TC)
    for i,r in enumerate(rows): d.text((M,1462+i*60),r,font=f,fill=fg)
STILLS=len(sys.argv)>2
enc=None if STILLS else subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",O+"/v.mp4"],stdin=subprocess.PIPE)
done=0
for si,ki,n,_ in plan:
    dark,label,st=scenes[si]; draw,line=st[ki]
    if ki==0: held,fg=chrome(dark,label,si+1)
    base=held; layer=Image.new("RGBA",(W,H),(0,0,0,0)); draw(ImageDraw.Draw(layer),fg)
    full=base.copy(); full.paste(layer,(0,0),layer); capd=full.copy(); caption(capd,line,fg); still=np.array(capd)
    capd.save(f"{O}/still-{si+1}{ki}.png")
    held=full
    if STILLS: continue
    for fr in range(n):
        p=min(1,(fr+1)/7);e=1-(1-p)**3
        if p<1:
            im=base.copy(); mv=Image.new("RGBA",(W,H),(0,0,0,0)); mv.paste(layer,(0,int((1-e)*60))); mv.putalpha(mv.getchannel("A").point(lambda v:int(v*e)))
            im.paste(mv,(0,0),mv); caption(im,line,fg); buf=np.array(im)
        else: buf=still.copy()
        buf[H-16:,:int(W*(done+1)/N)]=TC; enc.stdin.write(buf.tobytes()); done+=1
if STILLS: sys.exit()
enc.stdin.close();assert enc.wait()==0
voice=np.zeros(N*SR//FPS+SR);pos=0
for si,ki,n,a in plan:
    s=int((pos/FPS+(LEAD if ki==0 else 0))*SR); voice[s:s+len(a)]+=a; pos+=n
voice=voice[:N*SR//FPS]; t=np.arange(len(voice))/SR
beat=60/90;ph=(t%(beat/2))/(beat/2); notes=np.array([146.83,220,293.66,349.23,293.66,220,174.61,220]); fq=notes[(t//(beat/2)).astype(int)%8]
b,a_=ss.butter(3,2000/(SR/2)); pluck=ss.lfilter(b,a_,2/np.pi*np.arcsin(np.sin(2*np.pi*fq*t))*np.exp(-ph*4))*.38
bf=np.where((t//(beat*4)).astype(int)%2==0,73.42,58.27); bass=np.sin(2*np.pi*bf*t)*(.65+.35*np.exp(-((t%beat)/beat)*5))*.5
music=pluck+bass; music/=np.max(np.abs(music)); music*=.12*np.clip(np.minimum(t/1.0,(T-t)/1.8),0,1)
mix=voice+music; mix/=max(1,np.max(np.abs(mix))/.97)
with wave.open(O+"/mix.wav","wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes())
out=D+"/video/spec-sheet-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"/v.mp4","-i",O+"/mix.wav","-map","0:v","-map","1:a","-c:v","copy","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-ar","44100","-ac","2","-c:a","aac","-b:a","160k","-movflags","+faststart",out],check=True)
open(D+"/video/narration.txt","w",encoding="utf-8").write("\n".join(lines)+"\n"); print("wrote",out)
