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
def s1a(d,fg): text(d,"SONY CAN NOW",M,290,130,fg); text(d,"TRAIN AI",M,440,190,TC); text(d,"on PlayStation players’ data?",M,690,60,MUTE,FS)
def s1b(d,fg): block(d,860,450,fill=INK); text(d,"READ THE",M+45,895,130,CREAM); text(d,"CLAUSE",M+45,1060,170,TC)
def s2a(d,fg): text(d,"IN EFFECT SINCE",M,280,60,PALE,FM); text(d,"SEPT 29",M,350,220,fg); text(d,"PlayStation privacy policy, Version 10",M,630,50,PALE,FS)
TEN="including developing and training artificial intelligence and machine learning models".split()
def s2b(d,fg):
    for i,w in enumerate(TEN):
        x=M+(i%2)*465; y=740+(i//2)*126; d.rectangle([x,y,x+455,y+116],fill=TC); d.text((x+18,y+36),str(i+1),font=F(FM,36),fill=DARK); text(d,w,x+78,y+30,48,DARK,FS,360)
def s3a(d,fg): text(d,"THE EMAIL",M,290,170,fg); text(d,"Earliest report I found: December 24",M,540,54,MUTE,FS)
def s3b(d,fg):
    block(d,680,300,outline=INK); text(d,"MENTIONS",M+45,715,54,MUTE,FM); text(d,"AI TOOLS",M+45,785,120,INK)
    block(d,1010,300,fill=TC); text(d,"DOES NOT MENTION",M+45,1045,54,DARK,FM); text(d,"TRAINING",M+45,1115,120,DARK)
def blank(d,y,t,big):
    block(d,y,310,outline=INK); text(d,t,M+45,y+45,96,INK); block(d,y+185,80,fill=PALE,x=M+45,w=CW-90); text(d,big,M+70,y+202,44,MUTE,FM)
def s4a(d,fg): blank(d,280,"WHICH DATA?","NOT STATED")
def s4b(d,fg): blank(d,630,"WHICH MODELS?","NOT STATED")
def s4c(d,fg): blank(d,980,"HAS IT STARTED?","NOT STATED")
def s5a(d,fg):
    text(d,"7 CHOICES",M,290,170,fg)
    for i,t in enumerate(["Purchase recommendations","Personalized ads","Device data","Communication","Social information","Shared content","Voice data"]):
        y=530+i*78; d.rectangle([M,y+6,M+44,y+50],outline=CREAM,width=6); text(d,t,M+75,y,48,CREAM,FS)
def s5b(d,fg): block(d,1110,230,fill=TC); text(d,"NONE NAMES AI TRAINING",M+45,1175,90,DARK)
def col(d,i,n,fill,out,t1,t2,tc):
    x=M+i*312
    for k in range(n): d.rectangle([x,1085-(k+1)*98,x+290,1085-(k+1)*98+90],fill=fill,outline=out,width=8)
    s=str(n); d.text((x+145-d.textlength(s,font=F(FB,120))/2,1085-n*98-160),s,font=F(FB,120),fill=tc)
    text(d,t1,x,1115,40,INK,FS,300); text(d,t2,x,1165,40,INK,FS,300)
def s6a(d,fg): text(d,"12 POLICIES",M,250,130,fg); d.rectangle([M,1090,W-M,1098],fill=INK)
def s6b(d,fg): col(d,0,4,None,INK,"No mention","of AI",INK)
def s6c(d,fg): col(d,1,5,INK,INK,"Tied to a use","or data type",INK)
def s6d(d,fg): col(d,2,3,TC,INK,"Neither one","beside it",TC); text(d,"PlayStation, EA, and Microsoft",M,1255,52,INK,FS); text(d,"Microsoft links to a page with more",M,1322,42,MUTE,FS)
def s7a(d,fg): text(d,"ALREADY",M,290,190,fg); text(d,"USING AI",M,500,190,TC)
def s7b(d,fg): block(d,800,470,outline=CREAM); text(d,"$700M+",M+45,830,200,CREAM); text(d,"extra revenue in 3 years, from",M+45,1090,52,PALE,FS); text(d,"AI payment routing, says Sony",M+45,1160,52,PALE,FS)
def s8a(d,fg): text(d,"MY READ",M,280,64,MUTE,FM); block(d,380,380,outline=INK); text(d,"PARTLY",M+45,415,110,INK); text(d,"CATCHING UP",M+45,560,110,INK)
def s8b(d,fg): block(d,800,380,fill=TC); text(d,"BUT WIDER THAN",M+45,840,100,DARK); text(d,"THOSE TOOLS",M+45,985,110,DARK); text(d,"This part is interpretation",M,1230,46,MUTE,FS)
def s9a(d,fg): text(d,"TRAINED ON",M,300,140,fg); text(d,"YOUR DATA?",M,470,140,fg)
def s9b(d,fg): block(d,730,440,fill=TC); text(d,"THE POLICY",M+45,765,125,DARK); text(d,"DOESN’T SAY",M+45,930,125,DARK)
def s10(d,fg):
    text(d,"TEN WORDS",M,290,150,fg); block(d,520,560,fill=CREAM); text(d,"FULL",M+50,550,150,DARK); text(d,"ARTICLE",M+50,720,150,DARK); text(d,"+ SOURCES",M+50,915,80,TC)
    text(d,"Narration is a synthetic voice.",M,1130,44,PALE,FS)

scenes=[(False,"THE HEADLINE",[(s1a,"Headlines say Sony can now train AI on PlayStation players’ data."),(s1b,"Let’s read the clause.")]),
(True,"THE CLAUSE",[(s2a,"It’s been in the policy since September 29."),(s2b,"Ten words let Sony use personal information to train AI.")]),
(False,"THE EMAIL",[(s3a,"Players reported an email around Christmas."),(s3b,"It mentioned AI tools, not training.")]),
(False,"THE BLANKS",[(s4a,"The policy doesn’t say which data,"),(s4b,"which models,"),(s4c,"or whether it’s started.")]),
(True,"THE SETTINGS",[(s5a,"It lists seven privacy choices."),(s5b,"None names AI training.")]),
(False,"THE TEST",[(s6a,"I compared 12 policies."),(s6b,"Four never mention AI."),(s6c,"Five tie it to a use or a type of data."),(s6d,"Three, PlayStation included, do neither.")]),
(True,"THE TWIST",[(s7a,"But Sony was already using AI."),(s7b,"In May, it said AI payment tools brought in over $700 million.")]),
(False,"THE READ",[(s8a,"So my read: the policy is partly catching up."),(s8b,"But its words reach further.")]),
(True,"THE GAP",[(s9a,"Has Sony trained anything on your data?"),(s9b,"The policy doesn’t say.")]),
(True,"THE REST",[(s10,"Full article in the description.")])]
SAY=[("September 29","September twenty ninth"),("12 policies","twelve policies"),("$700 million","seven hundred million dollars")]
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
out=D+"/video/ten-words-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"/v.mp4","-i",O+"/mix.wav","-map","0:v","-map","1:a","-c:v","copy","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-ar","44100","-ac","2","-c:a","aac","-b:a","160k","-movflags","+faststart",out],check=True)
open(D+"/video/narration.txt","w",encoding="utf-8").write("\n".join(lines)+"\n"); print("wrote",out)
