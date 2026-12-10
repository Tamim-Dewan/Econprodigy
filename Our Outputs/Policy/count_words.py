#!/usr/bin/env python3
"""Count the words a judge would count: everything from 'Summary' to 'References'
(headings, in-text citations, table and figure text, AI note). Upper bound:
axis numbers and hyphenated line breaks can add a few words."""
import re, subprocess, sys
pdf = sys.argv[1] if len(sys.argv) > 1 else "main.pdf"
txt = subprocess.run(["pdftotext", "-nopgbrk", pdf, "-"], capture_output=True, text=True).stdout
ref = list(re.finditer(r"^References\s*$", txt, re.M))
body = txt[:ref[-1].start()] if ref else txt
s = re.search(r"^Summary\s*$", body, re.M)
body = body[s.start():] if s else body
body = re.sub(r"(?<=[a-z])-\n(?=[a-z])", "", body)
n = len(body.split())
if "--sections" in sys.argv:
    heads = ["Summary", "1. Scenario", "2. Problem tree", "3. Policy solution", "R1:", "R2:", "R3:", "4. Feasibility", "5. Cost and financing"]
    pos = []
    for h in heads:
        m2 = re.search(r"^" + re.escape(h), body, re.M)
        if m2: pos.append((m2.start(), h))
    pos.sort()
    for i, (st, h) in enumerate(pos):
        en = pos[i + 1][0] if i + 1 < len(pos) else len(body)
        print(f"  {h:<22}{len(body[st:en].split()):>5}")
print(f"Words from Summary to References: {n} (limit 1,200)")
print("OVER THE LIMIT" if n > 1200 else ("within 20 words of the limit" if n > 1180 else "ok"))
