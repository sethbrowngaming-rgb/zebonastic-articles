import soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("/home/claude/work/kokoro-v1.0.onnx","/home/claude/work/voices-v1.0.bin")
lines=[
 "November thirtieth. Valve cancelled the February Steam Next Fest.",
 "Its stated reason: a substantial increase in games, and slow reviews. On November third, reviews were taking up to twelve business days. The target is three to five.",
 "Steam had twenty seven thousand releases by mid November. All of last year: twenty one thousand.",
 "Is it AI? Valve's announcement doesn't name it. Flagged games carry most of the growth, but no source shows what is filling the review queue.",
 "The next Next Fest is aimed at June fourteenth. That's a gap of two hundred thirty eight days. Full article in the description.",
]
tot=0
for i,t in enumerate(lines,1):
    a,sr=k.create(t,voice="am_michael",speed=1.08,lang="en-us")
    sf.write(f"/home/claude/work/n{i}.wav",a,sr); d=len(a)/sr; tot+=d+0.75; print(i,round(d,2))
print("total",round(tot,1))
