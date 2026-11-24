# -*- coding: utf-8 -*-
"""R2: independently reproduce A13 full_source_hash (24/24 terminations, 23/24 freqs)."""
import csv, os, re

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
PARENT = os.path.abspath(os.path.join(REPO, ".."))
POS = os.path.join(REPO, "outputs", "physics_completion_v2", "a00_v1_3",
                   "A13_evidence_roots.csv")

rows = [r for r in csv.DictReader(open(POS, encoding="utf-8-sig"))
        if r["set"] == "extension6"]
print("extension rows:", len(rows))
term = 0
freq = 0
for r in rows:
    base = REPO if r["evidence_root"] == "repo_root" else PARENT
    p = os.path.join(base, r["resolved_rel_path"].replace("/", os.sep))
    data = open(p, "rb").read()
    # ORCA prints the block header inside the .out/.log; search all bytes
    has_term = b"ORCA TERMINATED NORMALLY" in data
    has_freq = b"VIBRATIONAL FREQUENCIES" in data
    nimag = None
    if has_freq:
        m = re.search(
            rb"\*\*\s*imaginary modes\s*:\s*(\d+)", data)
        if m:
            nimag = int(m.group(1))
    term += has_term
    freq += has_freq
    print("%-14s %-8s term=%-5s freq=%-5s imag_modes=%s bytes=%d" % (
        r["position_id"], r["state"], has_term, has_freq, nimag, len(data)))
print("terminated_normally=%d/%d  with_frequencies=%d/%d" % (
    term, len(rows), freq, len(rows)))
