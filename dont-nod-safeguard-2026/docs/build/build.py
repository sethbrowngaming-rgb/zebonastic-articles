import json, wave, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.io import wavfile

meta = json.load(open("narr.json"))
durs, rate = meta["durs"], meta["rate"]
GAP, LEAD, TAIL = 0.45, 0.3, 0.6
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
W, H = 1080, 1920
BLACK, WHITE, RED = (10,10,10), (255,255,255), (225,6,0)

def font(p, s): return ImageFont.truetype(p, s)

def wrap(draw, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

slides = [
 dict(big="MAY NOT OPERATE PAST JAN 31, 2027", sub=["DON'T NOD'S OWN WARNING", "SECONDARY REPORTS, PRIMARY UNREAD"], tag="CONFIRMED (SECONDARY)", inv=False),
 dict(big="SAFEGUARD, NOT LIQUIDATION", sub=["PARIS COURT / OCT 20", "DEBTS FROZEN", "MANAGEMENT STAYS"], tag="CONFIRMED / SHACKNEWS", inv=True),
 dict(big="EUR 32.9M TO 15.4M", sub=["CASH, END 2024 TO END 2025", "BEFORE APHELION"], tag="COMPANY FILING / TIER 1", inv=False, huge=True),
 dict(big="90 OR 85 JOBS?", sub=["UP TO 90 IN SEPTEMBER", "UP TO 85 IN OCTOBER", "SOURCES DIFFER"], tag="STRONG INFERENCE", inv=True, huge=True),
 dict(big="-14% OR -56%?", sub=["REVENUE: -14%", "-56% LIKELY ANOTHER METRIC", "SOME HEADLINES MIX THEM"], tag="SOURCES CONFLICT", inv=False, huge=True),
 dict(big="APHELION CAUSED IT?", sub=["WARNING CAME BEFORE APR 28", "NOT SUPPORTED BY THE DATES"], tag="STRONG INFERENCE", inv=True),
 dict(big="WHAT WE DON'T KNOW", sub=["PLAN OUTCOME", "FINAL JOB CUTS", "WHY APHELION UNDERPERFORMED"], tag="FULL ARTICLE + LEDGER: LINK BELOW", inv=True),
]
N = len(slides)
for i, s in enumerate(slides):
    bg, fg = (WHITE, BLACK) if not s["inv"] else (BLACK, WHITE)
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    # frame border
    d.rectangle([40, 40, W-40, H-40], outline=fg, width=10)
    # top bar
    d.rectangle([40, 40, W-40, 170], fill=RED)
    d.text((80, 80), "ZEBONASTIC / EVIDENCE REVIEW", font=font(BOLD, 38), fill=WHITE)
    d.text((W-80, 80), f"{i+1}/{N}", font=font(BOLD, 38), fill=WHITE, anchor="ra")
    # big text
    size = 190 if s.get("huge") else 112
    f = font(BOLD, size)
    lines = wrap(d, s["big"], f, W - 200)
    while len(lines) > 3 or max(d.textlength(l, font=f) for l in lines) > W - 200:
        size -= 6; f = font(BOLD, size); lines = wrap(d, s["big"], f, W - 200)
    y = 520
    for l in lines:
        d.text((100, y), l, font=f, fill=RED if (s.get("huge") and not s["inv"]) else fg)
        y += int(size * 1.15)
    y += 70
    d.rectangle([100, y, W-100, y+12], fill=fg)
    y += 70
    sf = font(BOLD, 54)
    for l in s["sub"]:
        for ll in wrap(d, l, sf, W - 200):
            d.text((100, y), ll, font=sf, fill=fg); y += 78
        y += 14
    # tag box bottom
    tf = font(BOLD, 40)
    tw = d.textlength(s["tag"], font=tf)
    d.rectangle([100, H-330, 100 + tw + 60, H-330 + 90], fill=RED if s["inv"] else BLACK)
    d.text((130, H-330+22), s["tag"], font=tf, fill=WHITE)
    # progress bar
    d.rectangle([100, H-170, W-100, H-140], outline=fg, width=6)
    d.rectangle([100, H-170, 100 + int((W-200)*(i+1)/N), H-140], fill=fg)
    img.save(f"slide{i+1}.png")

# --- narration track at 16 kHz ---
def read(p):
    with wave.open(p) as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
parts, starts, t = [np.zeros(int(LEAD*rate), np.float32)], [], LEAD
for i in range(N):
    a = read(f"seg{i+1}.wav"); starts.append(t)
    parts.append(a); gap = np.zeros(int(GAP*rate), np.float32); parts.append(gap)
    t += len(a)/rate + GAP
parts.append(np.zeros(int(TAIL*rate), np.float32)); t += TAIL
narr = np.concatenate(parts); total = t
wavfile.write("narration.wav", rate, np.clip(narr, -32768, 32767).astype(np.int16))
print("total seconds", round(total, 2))

# slide durations: each slide starts at its segment start (first slide from 0)
bounds = [0.0] + [starts[i] - GAP/2 for i in range(1, N)] + [total]
slide_d = [bounds[i+1] - bounds[i] for i in range(N)]
with open("slides.txt", "w") as f:
    for i, d_ in enumerate(slide_d):
        f.write(f"file 'slide{i+1}.png'\nduration {d_:.3f}\n")
    f.write(f"file 'slide{N}.png'\n")

# --- music bed: dark minor drone + kick + hats, 44.1 kHz ---
sr = 44100; n = int(total*sr); tt = np.arange(n)/sr
bpm = 96; beat = 60/bpm
def saw(freq, t_): return 2*((t_*freq) % 1) - 1
bass_notes = [55.0, 55.0, 65.41, 49.0]  # A1 A1 C2 G1
bass = np.zeros(n)
bar = beat*4
for k in range(int(total/bar)+2):
    f0 = bass_notes[k % 4]
    s0, s1 = int(k*bar*sr), min(n, int((k+1)*bar*sr))
    if s0 >= n: break
    seg = tt[s0:s1]
    env = np.minimum(1, (seg-seg[0])*30) * np.exp(-(seg-seg[0])*0.5)
    bass[s0:s1] += (0.6*saw(f0, seg) + 0.4*np.sin(2*np.pi*f0*seg)) * env
# low-pass the saw by moving average
kernel = np.ones(24)/24; bass = np.convolve(bass, kernel, mode="same")
pad = 0.25*np.sin(2*np.pi*110*tt)*0.5 + 0.2*np.sin(2*np.pi*164.81*tt+0.5)  # A + E drone
pad *= 0.5*(1+0.2*np.sin(2*np.pi*0.1*tt))
kick = np.zeros(n); hats = np.zeros(n)
rng = np.random.default_rng(7)
for k in range(int(total/beat)+1):
    s0 = int(k*beat*sr)
    L = int(0.25*sr)
    if s0+L > n: break
    tk = np.arange(L)/sr
    f_ = 110*np.exp(-tk*28)+45
    kick[s0:s0+L] += np.sin(2*np.pi*np.cumsum(f_)/sr) * np.exp(-tk*14)
    h0 = s0 + int(beat*0.5*sr); HL = int(0.05*sr)
    if h0+HL < n:
        hats[h0:h0+HL] += rng.standard_normal(HL) * np.exp(-np.arange(HL)/sr*90) * 0.25
music = 0.9*bass*0.5 + pad*0.35 + kick*0.75 + hats
music /= np.max(np.abs(music)); music *= 0.8
fade = np.ones(n); fo = int(1.5*sr); fade[-fo:] = np.linspace(1, 0, fo); fade[:int(0.3*sr)] = np.linspace(0, 1, int(0.3*sr))
music *= fade
wavfile.write("music.wav", sr, (music*32767).astype(np.int16))
