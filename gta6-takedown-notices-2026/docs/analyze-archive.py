"""Reads Take-Two notices from a local copy of github/dmca and writes notice-data.json.
Usage: python3 analyze-archive.py /path/to/github/dmca
Repository names are not written out; notices get anonymous ids (N01...)."""
import re, sys, glob, os, json
A = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/github/dmca"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "notice-data.json")
PHRASE = "prior to Take-Two's commercial release"

def parse_net(note):
    """GitHub's note gives the network size, exact below 1,000 and rounded ('3.4k', '1k') above.
    Returns (value, low, high)."""
    m = re.search(r"network of ([\d.,]+)(k?) repositor", note)
    if not m: return None
    raw, k = m.group(1), m.group(2)
    if not k:
        v = int(raw.replace(",", "")); return v, v, v, False
    v = float(raw) * 1000
    half = 50                                   # one decimal shown: true value within +/-50 ('1k' read as 1.0k)
    return int(v), int(v - half), int(v + half - 1), True

rows = []
files = sorted(glob.glob(f"{A}/2026/11/*take-two*.md") + glob.glob(f"{A}/2026/12/*take-two*.md"))
for f in files:
    t = open(f, encoding="utf-8", errors="replace").read()
    t2 = t.replace("’", "'")
    note = t.split("\n---\n")[0] if t.startswith("Note:") else ""
    date = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(f)).group(1)
    if "GRAND THEFT AUTO VI" in t2: work = "GTA VI"
    elif "GRAND THEFT AUTO V" in t2: work = "GTA V"
    else: work = "?"
    net = parse_net(note)
    port = bool(re.search(r"PC build|PC recompilation|run GTA VI on PC|Native PC", t2, re.I)) and work == "GTA VI"
    rows.append(dict(
        date=date, work=work,
        net=net[0] if net else None, net_low=net[1] if net else None, net_high=net[2] if net else None,
        net_rounded=net[3] if net else None,
        phrase=PHRASE in t2,
        s1201_claim="1201" in t2,
        gh_1201_note="did not find sufficient information to determine a valid anti-circumvention claim" in t2,
        mentions_unreleased="unreleased console builds" in t2,
        pc_port=port,
        arcade_remake=("Street Trash" in t2),
    ))
for i, r in enumerate(rows, 1): r["id"] = f"N{i:02d}"

def agg(sel):
    rs = [r for r in rows if sel(r)]
    nets = [r for r in rs if r["net"] is not None]
    return dict(notices=len(rs), net=sum(r["net"] for r in nets), low=sum(r["net_low"] for r in nets), high=sum(r["net_high"] for r in nets), missing_net=len(rs)-len(nets))
summary = dict(
    archive_head_note="snapshot of github/dmca read Dec 14, 2026",
    total_notices=len(rows),
    gta5=agg(lambda r: r["work"]=="GTA V"),
    nov24=agg(lambda r: r["date"]=="2026-11-24"),
    dec01=agg(lambda r: r["date"]=="2026-12-01"),
    dec03=agg(lambda r: r["date"]=="2026-12-03"),
    gta6=agg(lambda r: r["work"]=="GTA VI"),
    phrase_count=sum(r["phrase"] for r in rows),
    s1201_claim_count=sum(r["s1201_claim"] for r in rows),
    gh_note_count=sum(r["gh_1201_note"] for r in rows),
    unreleased_count=sum(r["mentions_unreleased"] for r in rows),
    pc_port_gta6=sum(r["pc_port"] for r in rows),
    arcade_remake=sum(r["arcade_remake"] for r in rows),
)
gta6 = [r for r in rows if r["work"]=="GTA VI" and r["net"] is not None]
summary["gta6_net_total"] = dict(mid=sum(r["net"] for r in gta6), low=sum(r["net_low"] for r in gta6), high=sum(r["net_high"] for r in gta6))
summary["dec01_plus_dec03"] = dict(mid=summary["dec01"]["net"]+summary["dec03"]["net"], low=summary["dec01"]["low"]+summary["dec03"]["low"], high=summary["dec01"]["high"]+summary["dec03"]["high"])
json.dump(dict(summary=summary, notices=rows), open(OUT, "w"), indent=1)
print(json.dumps(summary, indent=1))
