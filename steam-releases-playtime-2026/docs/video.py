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
def s1a(d,fg): text(d,"36,144",M,265,230,fg); block(d,600,275,fill=TC); text(d,"NEW GAMES",M+45,610,120,DARK); text(d,"on Steam in 2026, up 71% (SteamDB)",M+45,775,46,DARK,FS)
def s1b(d,fg):
    text(d,"Share of playtime spent on new games",M,925,48,MUTE,FS)
    bar(d,995,140,14,INK,INK,15); text(d,"2025: 14%",M+40,1010,88,CREAM)
    bar(d,1150,140,10,TC,INK,15); text(d,"2026: 10%",M+40,1165,88,DARK)
def s2a(d,fg): text(d,"IS IT",M,300,170,fg); text(d,"THE FLOOD?",M,500,170,fg); text(d,"Some reports link the two numbers",M,740,52,PALE,FS)
def s2b(d,fg): block(d,880,330,fill=TC); text(d,"CHECK",M+45,900,130,DARK); text(d,"five years of Valve’s numbers",M+45,1090,52,DARK,FS)
def s3a(d,fg):
    text(d,"2023",M,262,140,fg); bar(d,450,130,11831,INK,INK,18708); text(d,"11,831 releases",M+35,476,54,CREAM)
    bar(d,595,130,9,TC,INK,17); text(d,"9%",M+35,608,84,DARK); text(d,"of playtime",M+int(CW*9/17)+30,625,58,fg,FS)
def s3b(d,fg):
    text(d,"2024",M,780,140,fg); bar(d,968,130,16014,INK,INK,18708); text(d,"16,014 releases",M+35,994,54,CREAM)
    bar(d,1113,130,15,TC,INK,17); text(d,"15% of playtime",M+35,1126,84,DARK)
    text(d,"Releases: my count of Steam’s store. Share: Valve.",M,1290,42,MUTE,FS)
def s4a(d,fg): text(d,"WHICH WAY?",M,265,140,fg); text(d,"An hour in an extra new game",M,480,54,PALE,FS)
def s4b(d,fg):
    block(d,580,290,fill=TC); text(d,"+1 HOUR",M+45,580,150,DARK); text(d,"for new games",M+45,775,60,DARK,FS)
    block(d,905,270,outline=CREAM); text(d,"+0",M+45,895,150,CREAM); text(d,"for older games",M+45,1085,60,CREAM,FS)
    text(d,"They could only hurt by hiding better ones.",M,1215,50,PALE,FS)
def s5a(d,fg):
    text(d,"83%",M,262,300,fg); text(d,"of November’s releases",M,640,66,fg,FS)
    for i in range(100):
        c,r=i%20,i//20; x=M+c*46; y=780+r*80; d.rectangle([x,y,x+36,y+62],fill=INK if i<83 else TC)
def s5b(d,fg): text(d,"Never above 10 players at once",M,1195,56,fg,FS); text(d,"Games, demos and add-ons. Alinea Analytics estimate.",M,1290,42,MUTE,FS)
def s6a(d,fg):
    text(d,"THE TOP 100",M,265,140,fg); text(d,"Steam’s most-played games. New that year:",M,470,50,PALE,FS)
    bar(d,560,230,18,CREAM,CREAM,19); text(d,"2025: 18",M+45,575,150,DARK)
def s6b(d,fg):
    x1=M+int(CW*11/19); x2=M+int(CW*13/19); d.rectangle([x1,830,x2,1060],outline=TC,width=8)
    bar(d,830,230,11,TC,TC,19); text(d,"2026: 11",M+40,868,104,DARK,maxw=CW*11//19-70); text(d,"maybe 13",x2+25,905,58,fg,FS)
    text(d,"Two entries could not be identified.",M,1105,48,PALE,FS); text(d,"Valve’s list, ranked by number of players",M,1175,48,PALE,FS)
def s7a(d,fg): text(d,"BURIED?",M,265,190,fg); block(d,540,240,fill=TC); text(d,"POSSIBLE",M+45,565,140,DARK)
def s7b(d,fg):
    block(d,830,420,outline=INK); text(d,"NOT SHOWN",M+45,860,130,INK); text(d,"One number counts games.",M+45,1045,54,INK,FS); text(d,"The other counts hours.",M+45,1120,54,INK,FS)
def s8(d,fg):
    text(d,"TWO TRUE FACTS",M,290,150,fg); block(d,520,560,fill=CREAM); text(d,"FULL",M+50,550,150,DARK); text(d,"ARTICLE",M+50,720,150,DARK); text(d,"+ SOURCES",M+50,915,80,TC)
    text(d,"Narration is a synthetic voice.",M,1130,44,PALE,FS)

scenes=[(False,"THE HEADLINES",[(s1a,"Steam got more than 36,000 new games in 2026."),(s1b,"And new games got a smaller share of playtime.")]),
(True,"THE STORY",[(s2a,"So is the flood of games to blame?"),(s2b,"Check the numbers first.")]),
(False,"THE TEST",[(s3a,"In 2023, releases went up. New games got 9% of playtime."),(s3b,"In 2024, releases went up even faster. And the share jumped to 15%.")]),
(True,"THE DIRECTION",[(s4a,"Now look at which way it pushes."),(s4b,"An hour in an extra new game counts for new games. Not against them.")]),
(False,"THE SIZE",[(s5a,"And by one estimate, 83% of November’s releases"),(s5b,"never had more than ten players at once.")]),
(True,"THE TOP",[(s6a,"So look at the hits. In 2025, 18 of Steam’s 100 most played were new."),(s6b,"In 2026, it was 11. Maybe 13.")]),
(False,"THE CATCH",[(s7a,"Could the flood still be burying good games? Yes."),(s7b,"But these two numbers can’t show it.")]),
(True,"THE REST",[(s8,"Full article in the description.")])]
SAY=[("36,000","thirty six thousand"),("2026","twenty twenty six"),("2025","twenty twenty five"),("2024","twenty twenty four"),("2023","twenty twenty three"),("9% of","nine percent of"),("15%","fifteen percent"),("83%","eighty three percent"),("18 of","eighteen of"),("100 most","one hundred most"),("was 11","was eleven"),("Maybe 13","Maybe thirteen")]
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
out=D+"/video/more-games-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"/v.mp4","-i",O+"/mix.wav","-map","0:v","-map","1:a","-c:v","copy","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-ar","44100","-ac","2","-c:a","aac","-b:a","160k","-movflags","+faststart",out],check=True)
open(D+"/video/narration.txt","w",encoding="utf-8").write("\n".join(lines)+"\n"); print("wrote",out)
