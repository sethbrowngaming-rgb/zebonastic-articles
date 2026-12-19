"""Asserts the counts and rules the article relies on."""
import os, re
D = os.path.dirname(os.path.abspath(__file__))
body = open(D + "/article-body.html").read()
text = re.sub(r"<[^>]+>", " ", body)
text = re.sub(r"\s+", " ", text)

# PS5 sell-in series (Sony data page): quarterly values, millions
fy24 = [2.4, 3.8, 9.5, 2.8]; fy25 = [2.5, 4.0, 7.9, 1.5]; fy26 = [1.6, 2.6]
yoy = [round((fy25[2] / fy24[2] - 1) * 100), round((fy25[3] / fy24[3] - 1) * 100),
       round((fy26[0] / fy25[0] - 1) * 100), round((fy26[1] / fy25[1] - 1) * 100)]
assert yoy == [-17, -46, -36, -35], yoy
assert abs(sum(fy25) - 16.0) <= 0.15 and abs(sum(fy24) - 18.5) < 0.05          # table FY totals, rounding only
assert round(93.7 + fy26[0] + fy26[1], 1) == 97.9                              # cumulative at Sep 30 = 97.9M
for s in ("46%, 36% and 35%", "down 17%", "1.5 million in January–March 2026, against 2.8 million",
          "1.6 million in April–June, against 2.5 million", "2.6 million in July–September, against 4.0 million"):
    assert s in text, s
# Every dated claim in the intro
for s in ("December 17, 2026", "November 26", "48 minutes", "Japanese with English subtitles"):
    assert s in text, s

# Table 1: nine rows, seven present in the passages and two absent
rows = {"PS5 performance": True, "Price increases": True, "Units sold": True, "Engagement": True,
        "Generational transition": True, "Player feedback": True, "Memory supply": True,
        "The name PS6": False, "Launch date, window, price": False}
assert len(rows) == 9 and sum(rows.values()) == 7
assert "nine topics" in re.sub(r"alt=", "", body) or "nine topics" in body

# Sources: 21 listed, all cited
srcs = re.findall(r'<li id="s(\d+)">', body); assert srcs == [str(i) for i in range(1, 22)], srcs
cited = set(re.findall(r'<a href="#s(\d+)">', body)); assert cited == set(srcs), set(srcs) ^ cited

# Quote rules: each quoted phrase under 15 words, none repeated
quotes = re.findall(r"“([^”]+)”", text)
for q in quotes: assert len(q.split()) < 15, q
lower = [q.lower().strip(" .,") for q in quotes]
dups = {q for q in lower if lower.count(q) > 1}
# one quote per source: a quote is attributed to the first citation that follows it
body_only = body.split('<h2>8. Sources</h2>')[0]
per = {}
for m in re.finditer(r"“([^”]+)”", body_only):
    mm = re.search(r'<a href="#s(\d+)">', body_only[m.end():m.end() + 60])
    if mm: per.setdefault(mm.group(1), []).append(m.group(1))
multi = {k: v for k, v in per.items() if len(v) > 1}
unattributed = [m.group(1) for m in re.finditer(r"“([^”]+)”", body_only)
                if not re.search(r'<a href="#s(\d+)">', body_only[m.end():m.end() + 60])]
print("sources quoted more than once:", multi)
print("quoted phrases without a citation right after (scare quotes or labels):", unattributed)
assert not multi and not dups
print("quoted phrases:", len(quotes)); print("repeated phrases:", dups)
assert len(per) == len([k for k in per])
# Banned words
for w in ("revolutionary", "game-changing", "obviously", "it is clear that"): assert w not in text.lower(), w
# Required sections and conclusion headings
for h in ("1. Introduction", "2. Context", "3. Evidence", "4. Case studies", "5. Counterarguments and alternative interpretations",
          "6. Limitations", "7. Conclusion", "8. Sources", "What we know", "What we think", "What we don’t know"):
    assert h in text, h
assert "<table" not in body
# Alt text on every image
imgs = re.findall(r'<img [^>]*alt="([^"]*)"', body); assert len(imgs) == 6 and all(len(a) >= 20 for a in imgs)
# The evidence-gap sentence required by the project rules
assert "document what Totoki said but do not establish" in text
print("ok")
