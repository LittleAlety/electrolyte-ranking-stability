# -*- coding: utf-8 -*-
"""Check markdown table column consistency in review_R2.md (robust)."""
import collections

p = "docs/handoffs/a_v2_closeout_20261124/review_R2.md"
lines = open(p, encoding="utf-8").read().splitlines()

blocks, cur = [], []
for l in lines:
    if l.startswith("|"):
        cur.append(l)
    else:
        if cur:
            blocks.append(cur)
            cur = []
if cur:
    blocks.append(cur)


def cells(row):
    """split on unescaped pipes, ignoring leading/trailing empty."""
    out, buf, i = [], [], 0
    while i < len(row):
        ch = row[i]
        if ch == "\\" and i + 1 < len(row) and row[i + 1] == "|":
            buf.append("|")
            i += 2
            continue
        if ch == "|":
            out.append("".join(buf))
            buf = []
            i += 1
            continue
        buf.append(ch)
        i += 1
    out.append("".join(buf))
    return out[1:-1]


import collections as _c
_tally = _c.Counter()
for l in lines:
    if l.startswith("| S-"):
        f = cells(l)
        v = f[2].strip().strip("*")
        _tally[v] += 1
print("VERDICT TALLY:", dict(_tally), sum(_tally.values()))

for bi, b in enumerate(blocks):
    cnt = collections.Counter(len(cells(x)) for x in b)
    print("block%d rows=%d cols=%s" % (bi, len(b), dict(cnt)))
    if len(cnt) > 1:
        target = max(cnt, key=cnt.get)
        for x in b:
            n = len(cells(x))
            if n != target:
                print("   BAD(%d) %s" % (n, x[:120]))
