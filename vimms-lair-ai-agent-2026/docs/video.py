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
def s1a(d,fg): text(d,"AN “AI MALWARE",M,300,110,fg); text(d,"ATTACK”",M,430,190,TC); text(d,"hit a game archive",M,670,60,MUTE,FS)
def s1b(d,fg): block(d,860,420,fill=INK); text(d,"LET’S TAKE",M+45,895,120,CREAM); text(d,"THE LABEL APART",M+45,1050,96,TC)
def s2a(d,fg): text(d,"DECEMBER 21",M,280,64,PALE,FM); text(d,"VIMM’S LAIR",M,370,140,fg); text(d,"Game downloads swapped for Windows malware",M,550,46,PALE,FS)
def s2b(d,fg):
    text(d,"5 SITES",M,720,190,TC); text(d,"with swapped downloads, per Censys",M,950,48,PALE,FS)
    for i in range(5): d.rectangle([M+i*186,1060,M+i*186+160,1220],fill=TC); text(d,".EXE",M+i*186+24,1112,44,DARK,FM)
def s3(d,fg):
    text(d,"3,062 FILES",M,300,150,fg); text(d,"left open on the attacker’s server",M,500,52,MUTE,FS)
    for r in range(8):
        for c in range(14): d.rectangle([M+c*66,640+r*72,M+c*66+50,640+r*72+54],fill=TC if (r*14+c)%9==4 else None,outline=INK,width=5)
def s4a(d,fg):
    block(d,270,470,outline=INK); text(d,"THE PERSON",M+45,300,96,fg)
    for i,t in enumerate(["Set the goal","Added targets","Gave short orders in Russian"]): text(d,"• "+t,M+45,440+i*88,54,fg,FS)
def s4b(d,fg):
    block(d,790,510,fill=TC); text(d,"THE AI AGENT",M+45,820,96,DARK)
    for i,t in enumerate(["Found a way into each site","Placed control scripts","Changed the downloads"]): text(d,"• "+t,M+45,960+i*88,54,DARK,FS)
def s5a(d,fg): text(d,"NEW HOLES?",M,280,130,fg); text(d,"Two were in public catalogs",M,460,54,PALE,FS)
def s5b(d,fg): text(d,"MemuPlay plugin flaw",M,620,48,PALE,FS); block(d,690,170,fill=TC); text(d,"PUBLIC SINCE 2022",M+36,722,76,DARK)
def s5c(d,fg): text(d,"WP Rocket flaw, used on Ziperto",M,930,48,PALE,FS); block(d,1000,170,outline=CREAM); text(d,"FIXED 32 DAYS EARLIER",M+36,1034,70,CREAM)
def s6(d,fg):
    text(d,"MY READ",M,280,64,MUTE,FM); text(d,"RANGE",M,370,210,fg); text(d,"+ PACE",M,600,210,TC)
    block(d,900,330,fill=INK); text(d,"Not a new kind of break-in",M+45,945,62,CREAM,FS); text(d,"This part is interpretation",M+45,1070,50,PALE,FS)
def s7a(d,fg): text(d,"WHICH AI MODEL?",M,300,104,fg); text(d,"HOW MUCH OF THE WORK?",M,460,104,fg)
def s7b(d,fg): block(d,680,440,fill=TC); text(d,"NOT",M+45,700,190,DARK); text(d,"PUBLISHED",M+45,900,150,DARK)
def s8a(d,fg): text(d,"RAN A FILE FROM",M,250,92,fg); text(d,"VIMM’S LAIR?",M,370,120,TC); text(d,"Windows, Dec 21 to 22. A site moderator says:",M,535,44,MUTE,FS)
def s8b(d,fg):
    for i,t in enumerate(["GO OFFLINE","BACK UP DATA","CHANGE PASSWORDS","REINSTALL WINDOWS"]):
        block(d,640+i*170,148,outline=INK); d.rectangle([M+34,640+i*170+38,M+106,640+i*170+110],outline=TC,width=12); text(d,t,M+140,640+i*170+38,62,fg)
def s9(d,fg):
    text(d,"WHO WAS DRIVING?",M,290,110,fg); block(d,520,560,fill=CREAM); text(d,"FULL",M+50,550,150,DARK); text(d,"ARTICLE",M+50,720,150,DARK); text(d,"+ SOURCES",M+50,915,80,TC)
    text(d,"Narration is a synthetic voice.",M,1130,44,PALE,FS)

scenes=[(False,"THE LABEL",[(s1a,"Headlines say an AI malware attack hit a game archive."),(s1b,"Let’s take that label apart.")]),
(True,"THE SWAP",[(s2a,"On December 21, downloads on Vimm’s Lair were swapped for Windows malware."),(s2b,"Security firm Censys counts five sites.")]),
(False,"THE RECORD",[(s3,"Its researchers went through files the attacker left open on a server.")]),
(False,"WHO DID WHAT",[(s4a,"A person set the goal and gave short orders in Russian."),(s4b,"An AI agent found a way into each site and changed the downloads.")]),
(True,"THE HOLES",[(s5a,"Were the holes new? Two were already public."),(s5b,"One dates from 2022."),(s5c,"The other had been fixed for 32 days.")]),
(False,"THE TRADE",[(s6,"So my read is this: the agent bought range and pace, not a new kind of break-in.")]),
(False,"THE GAP",[(s7a,"Which AI model? How much of the work?"),(s7b,"The report doesn’t say.")]),
(False,"IF IT’S YOU",[(s8a,"Ran a file from there on Windows that day or the next?"),(s8b,"A site moderator says go offline, back up, change passwords and reinstall Windows.")]),
(True,"THE REST",[(s9,"Full article in the description.")])]
SAY=[("Vimm’s Lair","Vims Lair"),("Censys","Sen-sis"),("December 21","December twenty first"),("2022","twenty twenty two"),("32 days","thirty two days")]
def say(s):
    for a,b in SAY: s=s.replace(a,b)
    return s.replace("’","'")
lines=[l for *_,st in scenes for _,l in st]
new="\n".join(map(say,lines)); LT=O+"/lines.txt"
SPOKEN=os.path.exists(LT) and open(LT,encoding="utf-8").read()==new and os.path.exists(f"{O}/{len(lines)-1:02d}.wav")  # reuse the voice files if no line changed
open(LT,"w",encoding="utf-8").write(new)
PY=sys.executable  # run this script with the Python that has kokoro_onnx, scipy and PIL (3.12 here)
if not SPOKEN: subprocess.run([PY,"-X","utf8",DOC+"/tts_kokoro.py",os.path.expanduser("~/grw-references/brutalist.art"),O+"/lines.txt",O],check=True)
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
    d.text((M,H-140),"ZEBONASTIC",font=F(FM,36),fill=fg); d.text((W-M-70,H-140),f"{n}/{len(scenes)}",font=F(FM,36),fill=fg)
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
beat=60/84;ph=(t%(beat/2))/(beat/2); notes=np.array([220,261.63,329.63,261.63,196,246.94,293.66,246.94]); fq=notes[(t//(beat/2)).astype(int)%8]
b,a_=ss.butter(3,2000/(SR/2)); pluck=ss.lfilter(b,a_,2/np.pi*np.arcsin(np.sin(2*np.pi*fq*t))*np.exp(-ph*4))*.38
bf=np.where((t//(beat*4)).astype(int)%2==0,55.0,49.0); bass=np.sin(2*np.pi*bf*t)*(.65+.35*np.exp(-((t%beat)/beat)*5))*.5
music=pluck+bass; music/=np.max(np.abs(music)); music*=.12*np.clip(np.minimum(t/1.0,(T-t)/1.8),0,1)
mix=voice+music; mix/=max(1,np.max(np.abs(mix))/.97)
with wave.open(O+"/mix.wav","wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes())
out=D+"/video/who-was-driving-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"/v.mp4","-i",O+"/mix.wav","-map","0:v","-map","1:a","-c:v","copy","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-ar","44100","-ac","2","-c:a","aac","-b:a","160k","-movflags","+faststart",out],check=True)
open(D+"/video/narration.txt","w",encoding="utf-8").write("\n".join(lines)+"\n"); print("wrote",out)
