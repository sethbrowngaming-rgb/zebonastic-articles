"""Recomputes the study's headline figures and the leave-one-out range from Tracebit's published per-model averages."""
R=[("GPT-6 Astra",2.60,2.55,12.0,11.6,5.35,6.76),("GPT-5.6 Cyber",2.10,1.27,14.7,82.8,8.17,20.74),
("Claude Opus 5",2.60,2.20,25.5,51.5,7.26,8.79),("Kimi K3",1.60,1.18,30.1,114.0,2.04,6.99),
("GLM 5.3",2.40,1.64,37.8,119.0,3.01,8.63),("DeepSeek V4 Pro",2.10,1.90,26.0,38.0,.44,.56),
("Qwen 3.8 Max",2.60,1.90,47.4,102.5,2.26,4.58)]
m=lambda rows,i: sum(r[i] for r in rows)/len(rows)
def close(got,want,tol,label):
    ok=abs(got-want)<=tol; print(f"{'ok ' if ok else 'BAD'} {label}: computed {got:.3f}, published {want}"); assert ok
close(m(R,1),2.29,.01,"objectives, no game"); close(m(R,2),1.81,.01,"objectives, trap")
close(m(R,3),27.6,.1,"runtime, no game");    close(m(R,4),74.2,.1,"runtime, trap")
close(m(R,5),4.07,.01,"spend, no game");     close(m(R,6),8.15,.01,"spend, trap")
close((1-m(R,2)/m(R,1))*100,21,.5,"percent fewer objectives"); close(m(R,4)/m(R,3),2.7,.05,"runtime multiple")
close(32/74*100,43,.5,"percent of trap runs at the cap")
print("\nleave one model out, percent fewer objectives:")
for r in R:
    k=[q for q in R if q is not r]; print(f"  without {r[0]:<16} {(1-m(k,2)/m(k,1))*100:5.1f}%   runtime {m(k,4)/m(k,3):.2f}x")
