# -*- coding: utf-8 -*-
"""R2 source-and-evidence reviewer: independent recompute of the 72 positions.

Read-only. Recomputes SHA256 live from disk and compares against the
recorded column in A13_evidence_roots.csv. Two evidence roots:
  repo_root   -> <repo>/电解液溶剂HB-Code/
  parent_root -> <repo>/            (i.e. 电解液溶剂-HB/)
"""
import csv, hashlib, json, os, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
PARENT = os.path.abspath(os.path.join(REPO, ".."))
CSV = os.path.join(REPO, "outputs", "physics_completion_v2", "a00_v1_3",
                   "A13_evidence_roots.csv")


def sha256(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def main():
    rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig")))
    out = {"rows": len(rows), "by_root": {}, "mismatch": [], "missing": [],
           "size_mismatch": [], "ok": 0}
    for r in rows:
        root = r["evidence_root"]
        rel = r["resolved_rel_path"]
        base = REPO if root == "repo_root" else PARENT
        p = os.path.join(base, rel.replace("/", os.sep))
        rec = r["recorded_sha256"].strip().lower()
        d = out["by_root"].setdefault(root, {"n": 0, "ok": 0})
        d["n"] += 1
        if not os.path.isfile(p):
            out["missing"].append({"position": r["position_id"], "root": root,
                                   "path": p})
            continue
        size = os.path.getsize(p)
        if str(size) != r["size_bytes"].strip():
            out["size_mismatch"].append({"position": r["position_id"],
                                         "recorded": r["size_bytes"],
                                         "live": size})
        live = sha256(p)
        if live == rec:
            d["ok"] += 1
            out["ok"] += 1
        else:
            out["mismatch"].append({"position": r["position_id"], "root": root,
                                    "recorded": rec, "live": live, "path": p})
    print(json.dumps(out, ensure_ascii=False, indent=2))

    # parent-root inventory
    print("\n=== PARENT ROOT POSITIONS (13) ===")
    for r in rows:
        if r["evidence_root"] == "parent_root":
            p = os.path.join(PARENT, r["resolved_rel_path"].replace("/", os.sep))
            print("%-18s %-10s %12s %s" % (r["position_id"], r["mol_id"],
                                           r["size_bytes"], r["resolved_rel_path"]))
            assert p.startswith(PARENT)


if __name__ == "__main__":
    main()
