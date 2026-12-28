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
def s1a(d,fg): text(d,"VALVE GOT",M,300,150,fg); text(d,"STRICTER?",M,480,170,TC); text(d,"That is what the headlines say",M,720,56,MUTE,FS)
def s1b(d,fg): block(d,880,400,fill=INK); text(d,"LET’S DATE",M+45,915,120,CREAM); text(d,"THE RULES",M+45,1070,120,TC)
def s2a(d,fg):
    text(d,"NOVEMBER 20, 2026",M,280,60,PALE,FM); text(d,"The Steam review page, in words",M,365,50,PALE,FS)
    block(d,480,150,fill=PALE,w=163); text(d,"797",M+190,484,96,CREAM); block(d,670,150,fill=TC,w=920); text(d,"4,502",M+40,672,96,DARK)
def s2b(d,fg): text(d,"LONGER ISN’T",M,940,120,fg); text(d,"STRICTER",M,1090,170,TC)
def s3(d,fg):
    text(d,"15 RULES",M,290,180,fg); text(d,"taken from the news coverage",M,520,54,MUTE,FS)
    for i in range(15):
        x=M+(i%5)*186; y=660+(i//5)*200; d.rectangle([x,y,x+160,y+170],outline=INK,width=8); t=str(i+1); d.text((x+80-d.textlength(t,font=F(FB,70))/2,y+32),t,font=F(FB,70),fill=INK)
def row(d,y,n,t,sub,fill,fg,sc):
    block(d,y,320,fill=fill,outline=None if fill else INK); d.text((M+45,y+15),n,font=F(FB,210),fill=sc); text(d,t,M+260,y+75,72,fg); text(d,sub,M+260,y+180,44,fg,FS)
def s4a(d,fg): row(d,270,"9","HAVE OLDER TEXT","7 in print, 2 on a related point",INK,CREAM,TC)
def s4b(d,fg): row(d,630,"2","CAME NOV 3","In a post by Valve",None,INK,INK)
def s4c(d,fg): row(d,990,"4","NOTHING OLDER","in the public pages I searched",TC,DARK,DARK)
def s5a(d,fg): text(d,"ONE RULE",M,290,150,fg); text(d,"GOT LOOSER",M,470,150,TC)
def s5b(d,fg):
    text(d,"CONCEPT ART IN SCREENSHOTS",M,740,56,PALE,FM)
    block(d,840,190,outline=CREAM); text(d,"BEFORE: NO",M+40,880,90,CREAM); block(d,1070,190,fill=TC); text(d,"NOW: IF LABELED",M+40,1110,84,DARK)
def s6a(d,fg): text(d,"THE CLEAREST NEW HURDLE",M,290,60,MUTE,FM); text(d,"5:00",M,360,340,fg); text(d,"of play through Steam, before review",M,800,54,fg,FS)
def s6b(d,fg): block(d,940,330,fill=INK); text(d,"SOME BUILDS HAD",M+45,980,90,CREAM); text(d,"NEVER BEEN PLAYED THERE",M+45,1110,70,TC)
def s7(d,fg):
    text(d,"MY READ",M,280,64,MUTE,FM); block(d,380,380,fill=TC); text(d,"THE CHECKLIST",M+45,420,100,DARK); text(d,"RAISED THE BAR",M+45,570,100,DARK)
    block(d,800,380,outline=INK); text(d,"THE GUIDE MOSTLY",M+45,840,90,INK); text(d,"WROTE IT DOWN",M+45,990,100,INK)
    text(d,"This part is interpretation",M,1230,46,MUTE,FS)
def s8a(d,fg): text(d,"MORE GAMES",M,300,130,fg); text(d,"SENT BACK?",M,460,130,fg)
def s8b(d,fg): block(d,720,440,fill=TC); text(d,"NO NUMBERS",M+45,750,120,DARK); text(d,"FOUND",M+45,905,170,DARK)
def s9(d,fg):
    text(d,"WRITTEN DOWN",M,290,120,fg); block(d,520,560,fill=CREAM); text(d,"FULL",M+50,550,150,DARK); text(d,"ARTICLE",M+50,720,150,DARK); text(d,"+ SOURCES",M+50,915,80,TC)
    text(d,"Narration is a synthetic voice.",M,1130,44,PALE,FS)

scenes=[(False,"THE HEADLINE",[(s1a,"Headlines say Valve just got stricter about new Steam games."),(s1b,"Let’s date the rules.")]),
(True,"THE PAGE",[(s2a,"On November 20, its public review page went from 797 words to about 4,500."),(s2b,"But longer isn’t stricter.")]),
(False,"THE TEST",[(s3,"I took 15 rules from the coverage, and looked for the oldest public Valve text behind each one.")]),
(False,"THE SPLIT",[(s4a,"Nine trace back to older Valve text."),(s4b,"Two came with a checklist Valve announced on November 3."),(s4c,"For four, I found nothing older.")]),
(True,"THE TWIST",[(s5a,"One rule even got looser."),(s5b,"Concept art used to be off limits in screenshots. Now it’s fine, if it’s labeled.")]),
(False,"THE HURDLE",[(s6a,"The clearest new hurdle is five minutes of play through Steam."),(s6b,"Valve says some builds had never been played there.")]),
(False,"THE TRADE",[(s7,"So my read is this: the checklist raised the bar. The guide mostly wrote it down.")]),
(True,"THE GAP",[(s8a,"Are more games getting sent back?"),(s8b,"I found no numbers from Valve.")]),
(True,"THE REST",[(s9,"Full article in the description.")])]
SAY=[("November 20","November twentieth"),("November 3","November third"),("797","seven hundred ninety seven"),("4,500","forty five hundred"),("15 rules","fifteen rules")]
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
out=D+"/video/written-down-short.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-i",O+"/v.mp4","-i",O+"/mix.wav","-map","0:v","-map","1:a","-c:v","copy","-af","loudnorm=I=-16:TP=-1.5:LRA=11","-ar","44100","-ac","2","-c:a","aac","-b:a","160k","-movflags","+faststart",out],check=True)
open(D+"/video/narration.txt","w",encoding="utf-8").write("\n".join(lines)+"\n"); print("wrote",out)
