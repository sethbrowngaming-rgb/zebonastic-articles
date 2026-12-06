import numpy as np, soundfile as sf, subprocess, os
import scipy.signal as ss
W="/home/claude/work/"
SR=44100
durs=[];nar=[]
for i in range(1,6):
    a,sr=sf.read(W+f"n{i}.wav")
    if sr!=SR: a=ss.resample_poly(a,SR,sr)
    nar.append(a); durs.append(len(a)/SR+0.6+0.15)
print([round(x,2) for x in durs], sum(durs))
parts=[]
for a,dsc in zip(nar,durs):
    n=int(dsc*SR); t=np.zeros(n); s=int(0.15*SR); t[s:s+len(a)]=a/np.max(np.abs(a))*0.9; parts.append(t)
voice=np.concatenate(parts); T=len(voice)/SR
t=np.arange(len(voice))/SR
def sine(f,amp): return amp*np.sin(2*np.pi*f*t)
pad=sine(55,.5)+sine(65.41,.35)+sine(98,.3)+sine(130.81,.22)+sine(155.56,.15)
pad*=0.75+0.25*np.sin(2*np.pi*t/6)
beat=60/90; ph=(t%beat)/beat
pulse=np.sin(2*np.pi*55*t)*np.exp(-ph*7)*0.9
hat=(np.random.RandomState(2).randn(len(t)))*np.exp(-(((t%(beat/2))/(beat/2))*30))*0.05
music=pad*0.5+pulse*0.5+hat
music/=np.max(np.abs(music)); music*=0.13
music*=np.minimum(1,np.minimum(t/1.5,(T-t)/2.0))
mix=voice+music; mix/=max(1,np.max(np.abs(mix))/0.97)
sf.write(W+"mix.wav",mix,SR)
for i,dsc in enumerate(durs,1):
    subprocess.run(["ffmpeg","-y","-v","error","-loop","1","-framerate","30","-i",W+f"f{i}.png","-t",f"{dsc:.3f}","-vf","format=yuv420p,fade=t=in:st=0:d=0.2","-c:v","libx264","-crf","18","-preset","veryfast","-r","30",W+f"s{i}.mp4"],check=True)
open(W+"list.txt","w").write("".join(f"file 's{i}.mp4'\n" for i in range(1,6)))
subprocess.run(f"ffmpeg -y -v error -f concat -safe 0 -i {W}list.txt -c copy {W}v.mp4",shell=True,check=True)
out="/home/claude/zebonastic-articles/steam-survey-two-numbers-2026/video/steam-survey-two-numbers-short.mp4"
subprocess.run(f"ffmpeg -y -v error -i {W}v.mp4 -i {W}mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest {out}",shell=True,check=True)
