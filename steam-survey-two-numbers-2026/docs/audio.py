import soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro("/home/claude/work/kokoro-v1.0.onnx","/home/claude/work/voices-v1.0.bin")
lines=[
 "Steam's November survey puts the GeForce RTX five thousand seventy first among graphics cards.",
 "Valve's page shows three point nine one percent for the five thousand seventy, against three point seven four for the thirty sixty. Other outlets printed three point six eight against three point five seven.",
 "Every set puts the five thousand seventy ahead, by between point one one and point one seven points. The sources don't say which Valve view each outlet used.",
 "In February and September, the five thousand seventy led as the Simplified Chinese share jumped. In November it did not. That's an association, not a proven cause.",
 "Valve's page gives no sample size, so how much a lead this small means is unknown. Full article in the description.",
]
for i,t in enumerate(lines,1):
    a,sr=k.create(t,voice="am_michael",speed=1.08,lang="en-us")
    sf.write(f"/home/claude/work/n{i}.wav",a,sr); print(i,round(len(a)/sr,2))
