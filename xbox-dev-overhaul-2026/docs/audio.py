import soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("/home/claude/work/kokoro-v1.0.onnx","/home/claude/work/voices-v1.0.bin")
lines=[
 "December second. Xbox says it removed the up-front concept approval step for new games.",
 "Xbox says that saves up to fourteen business days. The post gives no baseline. Other checks, including certification, remain.",
 "Members of ID at Xbox can now activate a retail console as a devkit. The post does not mention fees or limits.",
 "Playtest can share private builds with up to ten thousand players, without certification. Review codes start December fourth.",
 "One studio said last December it still had no devkits. No data yet shows whether this fixes that. Full article in the description.",
]
for i,t in enumerate(lines,1):
    a,sr=k.create(t,voice="am_michael",speed=1.08,lang="en-us")
    sf.write(f"/home/claude/work/n{i}.wav",a,sr); print(i,round(len(a)/sr,2))
