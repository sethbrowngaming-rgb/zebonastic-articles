"""Counts how many numbered fact paragraphs (1-281) of the public FTC complaint against Roblox have no readable words.

Input: the text of the complaint PDF made with `pdftotext -layout` (source 2 in the article).
Rule: page furniture, punctuation and the section headings that follow a paragraph are dropped.
Zero words left = fully blacked out. Partly blacked-out paragraphs count as readable.
Usage: python redaction-tally.py complaint.txt"""
import re,sys
sys.stdout.reconfigure(encoding="utf-8")
t=open(sys.argv[1],encoding="utf-8",errors="replace").read()
t=t[t.index("I.         SUMMARY OF THE CASE"):t.index("X.         VIOLATIONS OF FEDERAL")]
p={};cur=0
for l in t.replace("\f","\n").split("\n"):
    m=re.match(r"^\s*(\d{1,3})\.(?:\s+(.*))?$",l)
    if m and int(m[1])==cur+1:
        cur+=1; p[cur]=[m[2] or ""]; continue
    if re.search(r"Case 2:26-cv-01275|^\s*COMPLAINT\b|^\s*\d{1,3}\s*$",l): continue
    if cur: p[cur].append(l.strip())
HEAD=re.compile(r"(^|\s)(?:[A-I]\. [A-Z][A-Z’' ,]{8,}|IX\.\s+DEFENDANTS|\d\. (?:Defendants|Roblox['’]s)\b|[a-e]\. (?:Defendants|Roblox|Until|Children|Adults)\b).*$",re.S)
blank=[k for k in p if not re.findall(r"[A-Za-z]{2,}",HEAD.sub("",re.sub(r"\s+"," "," ".join(p[k]))))]
S=[("Case summary, law, parties",1,26),("Background",27,44),("Directed to children",45,53),("Safety claims in marketing",54,86),
   ("What happened despite the claims",87,94),("Chat features",95,154),("Text filters",155,174),("Children's data",175,185),
   ("Parental controls",186,212),("Account deletion",213,229),("Safety enforcement",230,268),("Injury",269,281)]
print(f"{len(blank)} of {len(p)} paragraphs fully blacked out ({len(blank)/len(p):.0%})")
for n,a,b in S: print(f"{n:34} paras {a}-{b}: {sum(a<=k<=b for k in blank)} of {b-a+1}")
print(blank)
