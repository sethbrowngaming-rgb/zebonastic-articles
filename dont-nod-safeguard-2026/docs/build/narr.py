import subprocess, wave, json
segs = [
 "Don't Nod, the studio behind Life is Strange, has warned it may not be able to operate past January thirty-first, twenty twenty-seven.",
 "On October twentieth, a Paris court opened safeguard proceedings. That is not liquidation. Debts are frozen, and management stays in charge.",
 "The twenty twenty-five filing already showed cash down from thirty-two point nine million euros to fifteen point four.",
 "Reports said up to ninety jobs in France were at risk, later up to eighty-five. The sources differ.",
 "Some headlines say revenue fell fifty-six percent. Reports put revenue down fourteen percent. The fifty-six likely describes a different measure.",
 "Did Aphelion cause the crisis? The going-concern paragraph came before its April twenty-eighth launch.",
 "What we don't know: the outcome of the plan, the final job cuts, and why Aphelion underperformed. Full article and claim ledger, linked below.",
]
durs = []
for i, t in enumerate(segs):
    out = f"seg{i+1}.wav"
    subprocess.run(["python3", "-I", "-m", "piper", "--model", "/home/claude/tts/voice/en-us-lessac-medium.onnx",
                    "--length_scale", "0.92", "--output_file", out], input=t.encode(), check=True, capture_output=True)
    with wave.open(out) as w:
        durs.append(w.getnframes() / w.getframerate())
        rate = w.getframerate()
print([round(d, 2) for d in durs], "sum", round(sum(durs), 2), "rate", rate)
json.dump({"segs": segs, "durs": durs, "rate": rate}, open("narr.json", "w"))
