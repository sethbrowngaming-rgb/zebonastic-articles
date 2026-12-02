import soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("/home/claude/work/kokoro-v1.0.onnx","/home/claude/work/voices-v1.0.bin")
lines=[
 "December first. A report says Xbox is close to selling Arkane Lyon, the Marvel's Blade studio.",
 "Back on July sixth, Xbox put the studio into a required French consultation. The law makes big employers search for a buyer. It does not make them accept one.",
 "Microsoft confirmed a one month extension. Outlets report the new deadline as December thirteenth. Another says the consultation runs to the end of December.",
 "The buyer is unnamed. Nothing is signed. Four outlets repeat one report from The Verge. That is one source, not four.",
 "Blade's status is disputed. The union says it's going fine. Others say years remain. Full article in the description.",
]
for i,t in enumerate(lines,1):
    a,sr=k.create(t,voice="am_michael",speed=1.08,lang="en-us")
    sf.write(f"/home/claude/work/n{i}.wav",a,sr); print(i,round(len(a)/sr,2))
