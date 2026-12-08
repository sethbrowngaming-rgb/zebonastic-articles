import soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("/home/claude/work/kokoro-v1.0.onnx","/home/claude/work/voices-v1.0.bin")
lines=[
 "Google Play developers have until February first, twenty twenty seven, to declare whether they are a trader or a non-trader.",
 "From March first, individual traders will show a phone number and an address, to users everywhere.",
 "Already selling apps or in-app purchases from a personal account? Google's rules already require your address to be public. The phone number is what's new.",
 "Only earning from ads, and declaring as a trader? Then both appear to be new. That is my reading of Google's help pages, not something Google says.",
 "European and U K rules call for seller contact details there. Why Google shows them everywhere is not established. This is not legal advice. Full article in the description.",
]
total=0
for i,t in enumerate(lines,1):
    a,sr=k.create(t,voice="am_michael",speed=1.08,lang="en-us")
    sf.write(f"/home/claude/work/gp-n{i}.wav",a,sr); total+=len(a)/sr; print(i,round(len(a)/sr,2))
print("speech total",round(total,1))
