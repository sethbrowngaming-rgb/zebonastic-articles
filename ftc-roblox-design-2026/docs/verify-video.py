"""Transcribes the finished short offline and grabs six frames, to compare with narration.txt. Usage: python verify-video.py <work folder>"""
import os,sys,subprocess
os.environ["HF_HUB_OFFLINE"]="1"
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));V=sys.argv[1];MP=D+"/video/ftc-roblox-on-by-default-short.mp4"
from faster_whisper import WhisperModel
from PIL import Image
g,_=WhisperModel("base",device="cpu",compute_type="int8").transcribe(MP,language="en"); print(" ".join(x.text.strip() for x in g))
s=Image.new("RGB",(6*306,533),"red")
for i,t in enumerate([7,13,20,34,45,56]):
    subprocess.run(["ffmpeg","-y","-v","error","-ss",str(t),"-i",MP,"-frames:v","1","-vf","scale=300:-1",f"{V}/c{t}.png"],check=True); s.paste(Image.open(f"{V}/c{t}.png"),(i*306,0))
s.save(V+"/check.png")
