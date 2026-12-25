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
BL=set()
for a in "38,53,91,99-108,110,111,113-116,125-127,132,135-146,148-154,160,161,164-166,168,170-174,179,180,184,185,190,193,194,199,204-210,212,234-245,247-256,258-268,271,273".split(","):
    a=[int(v) for v in a.split("-")]; BL|=set(range(a[0],a[-1]+1))
assert len(BL)==104

def s1a(d,fg): text(d,"ROBLOX",M,300,200,fg); text(d,"IS BEING SUED",M,560,100,TC); text(d,"FTC + Utah + Pennsylvania",M,720,52,MUTE,FM)
def s1b(d,fg):
    block(d,860,430,fill=INK); text(d,"ROBLOX CALLS THE",M+45,895,68,CREAM); text(d,"CLAIMS FLAWED",M+45,985,86,TC); text(d,"Nothing is proven yet",M+45,1150,60,CREAM,FS)
def s2a(d,fg): text(d,"281",M,215,250,fg); text(d,"fact paragraphs",M,535,56,PALE,FS)
def s2b(d,fg):
    text(d,"104 BLACKED OUT",M,630,96,TC); text(d,"1 square = 1 paragraph (my count)",M,758,38,PALE,FM)
    for i in range(281):
        x=M+(i%20)*46; y=830+(i//20)*38
        d.rectangle([x,y,x+38,y+28],fill=TC if i+1 in BL else (86,81,64))
def s3b(d,fg):
    text(d,"THE DEFAULT",M,290,104,fg)
    d.rounded_rectangle([M,480,M+460,700],110,fill=TC); d.ellipse([M+260,500,M+440,680],fill=CREAM)
    text(d,"CHAT",M+500,480,120,fg); text(d,"ON",M+500,600,96,TC); text(d,"until November 2024, the complaint says",M,745,44,MUTE,FS)
def s3c(d,fg):
    text(d,"Any user to any other, adults and children",M,815,44,MUTE,FS)
    block(d,920,420,fill=INK); text(d,"A DEFAULT IS",M+45,960,104,CREAM); text(d,"A DECISION",M+45,1110,130,TC)
def s4a(d,fg):
    text(d,"TO JOIN",M,270,80,fg)
    for i,t in enumerate(["Birth date","Username","Password"]): block(d,390+i*92,78,outline=INK); text(d,t,M+30,404+i*92,44,fg,FS)
def s4b(d,fg):
    text(d,"TO DELETE",M,680,80,TC)
    for i,t in enumerate(["Support form","Emailed code","Government ID","Selfie"]): block(d,800+i*92,78,fill=TC); text(d,t,M+30,814+i*92,44,DARK,FS)
def s4c(d,fg):
    block(d,1184,92,outline=INK); text(d,"Trade-off: ID check, but a slow exit",M+30,1203,46,fg,FS)
def s4d(d,fg):
    block(d,1292,92,fill=INK); text(d,"Delete button: about Aug 2026",M+30,1311,46,CREAM,FS)
def s5(d,fg):
    text(d,"ROBLOX’S SIDE",M,290,96,fg); block(d,480,640,fill=TC)
    text(d,"AGE",M+45,500,210,DARK); text(d,"CHECKS",M+45,730,170,DARK); text(d,"BEFORE CHAT",M+45,940,100,CREAM)
    text(d,"since January 2026",M,1170,54,PALE,FM)
def s6a(d,fg): text(d,"PARENTS:",M,280,130,fg); text(d,"CHECK ALL THREE",M,450,88,TC)
def s6b(d,fg):
    for i,t in enumerate(["DIRECT CHAT","PARTY CHAT","PRIVATE SERVERS"]):
        block(d,620+i*190,165,outline=INK); d.rectangle([M+36,620+i*190+42,M+116,620+i*190+122],outline=TC,width=12); text(d,t,M+150,620+i*190+42,68,fg)
def s7a(d,fg): text(d,"CAN A DEFAULT",M,280,110,fg); text(d,"BREAK THE LAW?",M,420,110,TC)
def s7o(d,fg): text(d,"In this case, still an open question",M,575,54,MUTE,FS)
def s7b(d,fg):
    block(d,720,500,fill=INK); text(d,"FULL",M+50,745,150,CREAM); text(d,"ARTICLE",M+50,915,150,CREAM); text(d,"+ SOURCES",M+50,1100,70,TC)
    text(d,"Narration is a synthetic voice.",M,1265,44,MUTE,FS); text(d,"Not legal advice.",M,1325,44,MUTE,FS)

scenes=[(False,"THE CASE",[(s1a,"The FTC and two states are suing Roblox. Let’s take it apart."),(s1b,"Roblox calls the claims flawed. Nothing is proven yet.")]),
(True,"THE PAPERWORK",[(s2a,"The complaint has 281 fact paragraphs."),(s2b,"104 are completely blacked out.")]),
(False,"THE DEFAULT",[(s3b,"The complaint says that until November 2024, any user could chat with any other by default."),(s3c,"People tend to keep a default. So a default is a decision.")]),
(False,"IN AND OUT",[(s4a,"The FTC says getting in takes a birth date, username and password."),(s4b,"Deleting a child’s account took a form, an emailed code, a government ID and a selfie."),(s4c,"ID checks can stop a stranger. The trade-off is a slow exit."),(s4d,"Roblox added a delete button around August.")]),
(True,"THE OTHER SIDE",[(s5,"Roblox says it was the first major platform to require age checks for chat.")]),
(False,"FOR PARENTS",[(s6a,"Parents, check three settings."),(s6b,"Direct chat, party chat and private servers. The complaint says turning off direct chat alone is not enough.")]),
(False,"STILL OPEN",[(s7a,"Can a default break the law?"),(s7o,"That’s still open."),(s7b,"Full article in the description.")])]
SAY=[("FTC","F T C"),("281","two hundred eighty one"),("104 are","One hundred four are"),("November 2024","November twenty twenty four"),("government ID","government I D"),("ID checks","I D checks")]
def say(s):
    for a,b in SAY: s=s.replace(a,b)
    return s.replace("’","'")
lines=[l for *_,st in scenes for _,l in st]
open(O+"/lines.txt","w",encoding="utf-8").write("\n".join(map(say,lines)))
PY=sys.executable  # run this script with the Python that has kokoro_onnx, scipy and PIL (3.12 here)
subprocess.run([PY,"-X","utf8",DOC+"/tts_kokoro.py",os.path.expanduser("~/grw-references/brutalist.art"),O+"/lines.txt",O],check=True)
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
enc=None if STILLS else subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","18","-preset","medium","-pix_fmt","yuv420p",O+"/v.mp4"],stdin=subprocess.PIPE)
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
out=D+"/video/ftc-roblox-on-by-default-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"/v.mp4","-i",O+"/mix.wav","-map","0:v","-map","1:a","-c:v","copy","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-ar","44100","-ac","2","-c:a","aac","-b:a","160k","-movflags","+faststart",out],check=True)
open(D+"/video/narration.txt","w",encoding="utf-8").write("\n".join(lines)+"\n"); print("wrote",out)
