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
def crate(d,x,y,s,fill,line,w=6):
    d.rectangle([x,y,x+s,y+s],fill=fill,outline=line,width=w); d.line([x+w,y+w,x+s-w,y+s-w],fill=line,width=w-1); d.line([x+s-w,y+w,x+w,y+s-w],fill=line,width=w-1)
def bar(d,y,h,v,fill,out,full=100): d.rectangle([M,y,M+int(CW*v/full),y+h],fill=fill,outline=out,width=8)
def s1a(d,fg):
    text(d,"WARHOUNDS",M,270,140,fg); text(d,"on Xbox, by size",M,440,54,MUTE,FS)
    bar(d,540,170,100,INK,INK); text(d,"~100 GB",M+40,560,110,CREAM)
    bar(d,740,170,18,TC,INK); text(d,"18 GB",M+int(CW*.18)+40,760,110,fg)
def s1b(d,fg): block(d,990,330,fill=TC); text(d,"THE CAUSE?",M+45,1025,60,DARK,FM); text(d,"ONE SETTING",M+45,1110,125,DARK)
def s2a(d,fg):
    text(d,"IN THE LEVEL",M,260,50,PALE,FM)
    for i in range(20): crate(d,M+(i%10)*92,330+(i//10)*92,80,None,CREAM,5)
    text(d,"100 crates (20 shown)",M,530,46,PALE,FS)
def s2b(d,fg):
    text(d,"SHARED",M,640,50,PALE,FM); crate(d,M,710,150,TC,CREAM); text(d,"1 SHAPE SAVED",M+200,735,84,fg)
def s2c(d,fg):
    text(d,"STATIC BATCHING",M,920,50,PALE,FM)
    for i in range(20): crate(d,M+(i%10)*92,990+(i//10)*92,80,TC,CREAM,5)
    text(d,"100 SHAPES SAVED",M,1200,96,fg)
def pair(d,y,t,s,fill,c,out=None): block(d,y,300,fill=fill,outline=out); text(d,t,M+45,y+40,110,c); text(d,s,M+45,y+190,54,c,FS)
def s3a(d,fg): text(d,"THE TRADE",M,270,150,fg); pair(d,500,"FASTER","Fewer orders to the graphics chip",None,INK,INK)
def s3b(d,fg): pair(d,840,"BIGGER","More storage and more memory",TC,DARK); text(d,"Source: Unity’s manual, forum report on size",M,1180,42,MUTE,FS)
def s4a(d,fg):
    text(d,"250+",M,260,220,fg); text(d,"locations, says the studio",M,540,56,PALE,FS)
    for i in range(50): d.rectangle([M+(i%25)*37,640+(i//25)*44,M+(i%25)*37+28,640+(i//25)*44+34],fill=PALE)
def s4b(d,fg): text(d,"82 GB ÷ 250",M,790,96,fg,FM); text(d,"≈ 330 MB",M,920,150,TC,FS); text(d,"in each location",M,1110,56,PALE,FS)
def s4c(d,fg): block(d,1210,150,fill=TC); text(d,"A LOT, BUT POSSIBLE",M+45,1240,76,DARK)
def row(d,y,t,s,mark,fill,c): block(d,y,270,fill=fill,outline=INK); text(d,t,M+45,y+35,86,c); text(d,s,M+45,y+155,50,c,FS); 
def s5a(d,fg): text(d,"THE RECORD",M,270,140,fg); row(d,480,"18 GB: CHECKED","Microsoft: 19.2 billion bytes, or 17.9 GB","",TC,DARK)
def s5b(d,fg): row(d,790,"100 GB: STUDIO’S WORD","The old version is gone from the catalog","",None,INK)
def s5c(d,fg): row(d,1100,"“BATCHING”","It didn’t say which kind. Static is my read","",None,INK)
def s6a(d,fg):
    text(d,"ON STEAM",M,260,170,fg); text(d,"Size, in billions of bytes",M,480,54,PALE,FS)
    bar(d,570,170,75,CREAM,CREAM); text(d,"75 GB",M+40,590,110,DARK); text(d,"PC",M+int(CW*.75)+30,620,64,PALE,FM)
    bar(d,770,170,19.2,TC,CREAM); text(d,"Xbox, 19.2",M+int(CW*.192)+40,800,84,fg)
def s6b(d,fg): block(d,1010,310,outline=CREAM); text(d,"WHY?",M+45,1040,130,CREAM); text(d,"The December post doesn’t say",M+45,1215,54,PALE,FS)
def s7a(d,fg): text(d,"MY READ",M,270,64,MUTE,FM); block(d,370,380,outline=INK); text(d,"ONE SETTING",M+45,405,110,INK); text(d,"COULD DO THIS",M+45,550,110,INK)
def s7b(d,fg): block(d,790,380,fill=TC); text(d,"I CAN’T PROVE",M+45,830,110,DARK); text(d,"THAT IT DID",M+45,975,110,DARK); text(d,"This part is interpretation",M,1215,46,MUTE,FS)
def s8(d,fg):
    text(d,"82 GIGABYTES",M,290,150,fg); block(d,520,560,fill=CREAM); text(d,"FULL",M+50,550,150,DARK); text(d,"ARTICLE",M+50,720,150,DARK); text(d,"+ SOURCES",M+50,915,80,TC)
    text(d,"Narration is a synthetic voice.",M,1130,44,PALE,FS)

scenes=[(False,"THE HEADLINE",[(s1a,"Warhounds just went from 100 gigabytes to 18 on Xbox."),(s1b,"The studio blamed one setting. Let’s take that apart.")]),
(True,"THE MACHINE",[(s2a,"Say a level has a hundred crates."),(s2b,"Normally, the shape is saved once."),(s2c,"Static batching saves a copy for every crate.")]),
(False,"THE TRADE",[(s3a,"That can draw faster."),(s3b,"But it takes more space, and more memory.")]),
(True,"THE MATH",[(s4a,"Warhounds has over 250 locations."),(s4b,"82 gigabytes is about 330 megabytes in each."),(s4c,"That’s a lot. It’s also possible.")]),
(False,"THE CHECK",[(s5a,"Microsoft’s own catalog backs up the 18."),(s5b,"The old 100 is the studio’s number."),(s5c,"And it said batching, not which kind. Static is my read.")]),
(True,"THE TWIST",[(s6a,"On Steam, the PC version still takes up 75."),(s6b,"The post doesn’t say why.")]),
(False,"THE READ",[(s7a,"So, could one setting do this? Yes."),(s7b,"Can I prove it did? No.")]),
(True,"THE REST",[(s8,"Full article in the description.")])]
SAY=[("250","two hundred fifty"),("330","three hundred thirty"),("100 gig","one hundred gig"),("old 100","old one hundred"),("82","eighty two"),("75","seventy five"),("to 18","to eighteen"),("the 18","the eighteen"),("Warhounds","War hounds")]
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
out=D+"/video/one-setting-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"/v.mp4","-i",O+"/mix.wav","-map","0:v","-map","1:a","-c:v","copy","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-ar","44100","-ac","2","-c:a","aac","-b:a","160k","-movflags","+faststart",out],check=True)
open(D+"/video/narration.txt","w",encoding="utf-8").write("\n".join(lines)+"\n"); print("wrote",out)
