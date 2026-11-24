import csv, collections, os, sys, pathlib

os.chdir(sys.argv[1])
lab = list(csv.DictReader(open(
    "outputs/physics_completion/ensembles/production_ensemble_labels.csv", encoding="utf-8-sig")))
print("labels rows:", len(lab))
print("cols:", list(lab[0].keys()))
print()
print("%-15s %-6s %-6s %-6s %-6s %-6s %-12s %-12s" % (
    "position", "reg", "uniq", "dedup", "qcP", "qcF", "sampling", "acceptance"))
bad = []
for r in lab:
    reg, uniq, dd = int(r["n_registered"]), int(r["n_unique"]), int(r["n_deduplicated"])
    qp, qf = r["n_qc_passed"], r["n_qc_failed"]
    bal = reg - dd - int(qp) - int(qf) - int(r["n_pending"])
    flag = "" if bal == 0 else "UNBALANCED(%+d)" % bal
    if uniq != int(qp):
        flag += " uniq!=qcP"
    print("%-15s %-6s %-6s %-6s %-6s %-6s %-12s %-12s %s" % (
        r["mol_id"]+"|"+r["state"], reg, uniq, dd, qp, qf, r["sampling_status"],
        r["acceptance_status"], flag))
    if flag:
        bad.append((r["mol_id"]+"|"+r["state"], flag))

print()
print("distribution n_registered:", collections.Counter(r["n_registered"] for r in lab))
print("distribution n_unique   :", collections.Counter(r["n_unique"] for r in lab))
print("acceptance:", collections.Counter(r["acceptance_status"] for r in lab))
print("sampling  :", collections.Counter(r["sampling_status"] for r in lab))
print()
# cross-check with A5_EVIDENCE
a5 = list(csv.DictReader(open(
    "work/evidence18_strict_closure_20261116_codex/A5_EVIDENCE.csv", encoding="utf-8-sig")))
a5m = {x["position"]: x for x in a5}
mism = 0
for r in lab:
    k = r["mol_id"]+"|"+r["state"].replace("|", "|")
    e = a5m.get(k)
    if not e:
        print("no A5 row for", k)
        continue
    if e["n_candidates_in_pool"] != r["n_registered"] or e["n_kept_after_dedup"] != r["n_unique"]:
        mism += 1
        print("MISMATCH %-15s A5(pool=%s kept=%s merged=%s) vs label(reg=%s uniq=%s dedup=%s)" % (
            k, e["n_candidates_in_pool"], e["n_kept_after_dedup"],
            e["n_merged_as_duplicate"], r["n_registered"], r["n_unique"],
            r["n_deduplicated"]))
print("A5 vs labels mismatching positions:", mism, "of", len(lab))
