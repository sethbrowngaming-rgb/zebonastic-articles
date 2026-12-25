"""Speaks each line of a text file with the brutalist.art narration setup (Kokoro, voice am_onyx) and saves numbered WAV files.
Uses that toolkit's own engine loader and pronunciation fixes, so the voice matches its videos.
Usage: python tts_kokoro.py <brutalist.art folder> <lines.txt> <out folder> [voice] [speed]"""
import os,sys,wave
import numpy as np
home,lines,out=sys.argv[1:4]; voice=sys.argv[4] if len(sys.argv)>4 else "am_onyx"; speed=float(sys.argv[5]) if len(sys.argv)>5 else 1.0
os.environ["ART_HOME"]=home; sys.path.insert(0,os.path.join(home,"runtime","scripts"))
from generate_audio_kokoro import load_engine,normalize_for_tts,lang_for
k=load_engine()
for i,l in enumerate(open(lines,encoding="utf-8").read().splitlines()):
    a,sr=k.create(normalize_for_tts(l,voice),voice=voice,speed=speed,lang=lang_for(voice))
    with wave.open(f"{out}/{i:02d}.wav","wb") as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-1,1)*32767).astype(np.int16).tobytes())
    print(f"{i:02d} {len(a)/sr:5.2f}s {l}")
