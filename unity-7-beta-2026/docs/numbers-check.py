"""Asserts the counts and rules the article relies on."""
import os, re
D = os.path.dirname(os.path.abspath(__file__))
body = open(D + "/article-body.html").read()
text = re.sub(r"<[^>]+>", " ", body)
# Table 2: earlier notice found (True) or not
rows = {"Mono desktop players": True, "Mono-based Editor": True, "macOS Intel Editor and Player": True,
        "Managed Stripping Low": True, "Progressive CPU Lightmapper": True, "Entities Journaling": True, "Math.Pow": False}
assert len(rows) == 7 and sum(rows.values()) == 6
assert "Six of the seven lines in Table 2" in text and "Six of seven items in Table 2" in text
# Sources: 26 listed, all cited
srcs = re.findall(r'<li id="s(\d+)">', body); assert srcs == [str(i) for i in range(1, 27)]
cited = set(re.findall(r'<a href="#s(\d+)">', body)); assert cited == set(srcs)
# Quote rules: each quoted phrase under 15 words, no phrase repeated
quotes = re.findall(r"“([^”]+)”", text)
for q in quotes: assert len(q.split()) < 15, q
lower = [q.lower().strip(" .,") for q in quotes]
dups = {q for q in lower if lower.count(q) > 1}
# one quote per source: a quote is attributed to the first citation after it (sources-list titles are skipped)
body_only = body.split('<h2>8. Sources</h2>')[0]
per = {}
for m in re.finditer(r"“([^”]+)”", body_only):
    mm = re.search(r'<a href="#s(\d+)">', body_only[m.end():m.end()+60])
    if mm: per.setdefault(mm.group(1), []).append(m.group(1))
multi = {k: v for k, v in per.items() if len(v) > 1}
print("sources quoted more than once:", multi)
assert not multi and not dups
print("quoted phrases:", len(quotes)); print("repeated phrases:", dups)
assert "nothing broken in the transition" in lower and lower.count("nothing broken in the transition") == 1
# Banned words
for w in ("revolutionary", "game-changing", "obviously", "it is clear that"): assert w not in text.lower(), w
# Required sections and conclusion headings
for h in ("1. Introduction", "2. Context", "3. Evidence", "4. Case studies", "5. Counterarguments and alternative interpretations",
          "6. Limitations", "7. Conclusion", "8. Sources", "What we know", "What we think", "What we don’t know"):
    assert h in text, h
assert "<table" not in body
# Alt text on every image
imgs = re.findall(r'<img [^>]*alt="([^"]*)"', body); assert len(imgs) == 7 and all(len(a) >= 20 for a in imgs)
print("ok")
