"""t27: reproducible, read-only audit of docs/资料分类导航/.

What it checks (all read-only; it never moves, renames or edits an original):
  1. every .lnk shortcut resolves to an existing target      (WScript.Shell via PowerShell)
  2. every Markdown link in the nav READMEs resolves          (relative to the README)
  3. duplicate coverage: same target path, same content hash, same classification source
  4. the CLASSIFICATION.json ledger: 151 entries present on disk, 372 protected hashes re-verified
  5. coverage of the methodology documents (docs/*.md, 核心文件/, production tables)
  6. durability: how many shortcuts point into git-ignored scratch (work/*)
  7. theme skew: which research threads the entries actually cover

Outputs (under outputs/physics_completion_v2/t27_navigation_audit/):
  t27_findings.json   machine-readable findings
  shortcuts.json      resolved shortcut table (category, link, target, exists)
"""
from __future__ import annotations

import collections
import hashlib
import json
import pathlib
import re
import subprocess
import sys

CODE = pathlib.Path(__file__).resolve().parents[3]
OUT = CODE / "outputs" / "physics_completion_v2" / "t27_navigation_audit"
NAV = CODE / "docs" / "资料分类导航"

PS_SCRIPT = r'''
$ErrorActionPreference = 'Stop'
$nav = Join-Path $PSScriptRoot '..' | Join-Path -Path {0} -ChildPath 'x'
'''.strip()  # replaced below

# ASCII-only resolver: the nav directory is passed in as the first argument.
PS_RESOLVER = r"""
param([string]$NavDir, [string]$OutFile)
$ErrorActionPreference = 'Stop'
$sh = New-Object -ComObject WScript.Shell
$rows = @()
Get-ChildItem -LiteralPath $NavDir -Filter *.lnk -Recurse | ForEach-Object {
    $t = $null
    try { $t = $sh.CreateShortcut($_.FullName).TargetPath } catch { $t = $null }
    $exists = $false
    if ($t -and (Test-Path -LiteralPath $t)) { $exists = $true }
    $rows += [pscustomobject]@{ category=$_.Directory.Name; link=$_.Name; target=$t; exists=$exists }
}
$rows | ConvertTo-Json -Depth 3 | Set-Content -LiteralPath $OutFile -Encoding UTF8
"""


def resolve_shortcuts() -> list[dict]:
    OUT.mkdir(parents=True, exist_ok=True)
    ps1 = OUT / "_resolve.ps1"
    ps1.write_text(PS_RESOLVER, encoding="utf-8", newline="\n")
    data = OUT / "shortcuts.json"
    cmd = ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ps1),
           str(NAV), str(data)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if not data.is_file():
        raise RuntimeError("shortcut resolution failed: %s %s" % (proc.stdout, proc.stderr))
    rows = json.loads(data.read_text(encoding="utf-8-sig"))
    return rows


def sha256_of(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    findings = []
    rows = resolve_shortcuts()

    # 1. shortcut integrity
    missing = [r for r in rows if not r["exists"]]
    findings.append({"id": "F0", "level": "INFO", "topic": "shortcut integrity",
                     "n_shortcuts": len(rows), "n_missing": len(missing),
                     "verdict": "OK" if not missing else "BROKEN"})

    # 2. markdown links in the nav READMEs
    links = broken = 0
    broken_list = []
    for md in sorted({NAV / "README.md", *NAV.rglob("README.md")}):
        if not md.is_file():
            continue
        txt = md.read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(r"\[([^\]]*)\]\(([^)]+)\)", txt):
            href = m.group(2).strip()
            if href.startswith(("http://", "https://", "mailto:")):
                continue
            href = href.strip("<>").split("#")[0].strip()
            if not href:
                continue
            links += 1
            if not (md.parent / href).exists() and not (NAV / href).exists() and not (CODE / href).exists():
                broken += 1
                broken_list.append([str(md.relative_to(NAV)), href])
    findings.append({"id": "F0b", "level": "INFO", "topic": "markdown links",
                     "n_links": links, "n_broken": broken, "broken": broken_list[:20]})

    # 3. duplicates
    tgt = collections.defaultdict(list)
    for r in rows:
        tgt[str(pathlib.Path(r["target"]).as_posix()).lower()].append(r["link"])
    dup_targets = {k: v for k, v in tgt.items() if len(v) > 1}
    by_hash = collections.defaultdict(list)
    for r in rows:
        p = pathlib.Path(r["target"])
        if p.is_file():
            try:
                by_hash[sha256_of(p)].append(str(p))
            except OSError:
                pass
    dup_content = {k: v for k, v in by_hash.items() if len(v) > 1}
    cls = json.loads((NAV / "CLASSIFICATION.json").read_text(encoding="utf-8"))
    srcs = collections.Counter(e["source"] for e in cls["entries"])
    dup_src = [k for k, v in srcs.items() if v > 1]
    findings.append({"id": "F1", "level": "INFO", "topic": "duplicates",
                     "same_target": len(dup_targets), "same_content": len(dup_content),
                     "same_classification_source": len(dup_src)})

    # 3b. ambiguous display names (same visible name, different targets, only hash differs)
    def base(name: str) -> str:
        return re.sub(r"__[0-9a-f]{6,}$", "", re.sub(r"\.lnk$", "", name))
    byname = collections.defaultdict(set)
    for r in rows:
        byname[base(r["link"])].add(r["target"])
    ambiguous = {k: sorted(v) for k, v in byname.items() if len(v) > 1}
    findings.append({"id": "F6", "level": "LOW", "topic": "ambiguous display names",
                     "n": len(ambiguous),
                     "names": {k: [pathlib.Path(x).name for x in v] for k, v in ambiguous.items()}})

    # 4. classification ledger
    entry_missing = [e["shortcut_relative"] for e in cls["entries"]
                     if not (NAV / e["shortcut_relative"]).exists()]
    protected = cls.get("protected_source_SHA256_before", {})
    protect_bad, protect_ok = [], 0
    for rel, want in protected.items():
        p = pathlib.Path(rel) if pathlib.Path(rel).is_absolute() else CODE / rel
        if not p.is_file():
            protect_bad.append([rel, "MISSING"])
        elif sha256_of(p) != want:
            protect_bad.append([rel, "MISMATCH"])
        else:
            protect_ok += 1
    findings.append({"id": "F5", "level": "MEDIUM", "topic": "static hash ledger drift",
                     "entries": len(cls["entries"]), "entries_missing_on_disk": len(entry_missing),
                     "protected_total": len(protected), "protected_ok": protect_ok,
                     "protected_problems": protect_bad[:10],
                     "verdict": "DRIFTED" if protect_bad else "OK"})

    # 5. methodology coverage
    docs = sorted(p.name for p in (CODE / "docs").glob("*.md"))
    linked_docs = set()
    for r in rows:
        t = (r["target"] or "").replace("\\", "/")
        if "/docs/" in t and t.endswith(".md"):
            linked_docs.add(t.split("/docs/")[-1])
    key_docs = ["08_stage2_production_protocol.md", "66_wp1_production_method_freeze.md",
                "67_wp1_method_audit_and_production_freeze_v2.md", "state_identity_protocol.md",
                "化学计算代码使用与原理.md", "physics_completion_final_report.md",
                "65_repo_layout.md"]
    ws = CODE.parent
    findings.append({"id": "F2", "level": "HIGH", "topic": "methodology coverage",
                     "docs_md_total": len(docs),
                     "docs_md_reachable": sum(1 for d in docs if d in linked_docs),
                     "key_docs": {d: d in linked_docs for d in key_docs},
                     "workspace_core_files_linked": sum(
                         1 for r in rows if "核心文件" in (r["target"] or "")),
                     "workspace_core_files_present": sorted(
                         p.name for p in (ws / "核心文件").glob("*.md")) if (ws / "核心文件").is_dir() else [],
                     "production_tables_linked": sorted(
                         (r["target"] or "").split("physics_completion/")[-1]
                         for r in rows if "physics_completion/" in (r["target"] or "").replace("\\", "/"))[:12]})

    # 6. durability: git-ignored scratch
    import subprocess as sp
    work_targets = []
    for r in rows:
        p = pathlib.Path(r["target"])
        try:
            rel = p.resolve().relative_to(CODE)
        except (ValueError, OSError):
            continue
        if rel.parts and rel.parts[0] == "work":
            work_targets.append(rel.as_posix())
    ignored = 0
    if work_targets:
        proc = sp.run(["git", "check-ignore", "--stdin"], cwd=CODE, input="\n".join(work_targets),
                      capture_output=True, text=True)
        ignored = len([l for l in proc.stdout.splitlines() if l.strip()])
    findings.append({"id": "F3", "level": "HIGH", "topic": "shortcut durability",
                     "n_shortcuts": len(rows), "n_into_work": len(work_targets),
                     "n_work_gitignored": ignored,
                     "work_subdirs": sorted({t.split("/")[1] for t in work_targets if len(t.split("/")) > 1}),
                     "pct": round(100.0 * len(work_targets) / max(1, len(rows)), 1)})

    # 7. theme skew
    threads = {
        "A00_v2": r"A00|a00",
        "c019/c030": r"c019|C019|c030|C030",
        "EA/SN": r"\bEA\b|ea_|_ea|SN|sn_",
        "WP0-WP6 methodology": r"wp0|wp1|wp2|wp3|wp4|wp5|wp6|WP0|WP1|WP2|WP3|WP4|WP5|WP6|protocol|freeze|state_identity",
        "env/cache": r"\.venv|\.mamba|\.toolchain|uv-cache|uv_cache|local_deps",
    }
    hits = collections.Counter()
    unmatched = 0
    for r in rows:
        label = (r["link"] + " " + (r["target"] or "")).replace("\\", "/")
        h = [k for k, pat in threads.items() if re.search(pat, label)]
        if h:
            for k in h:
                hits[k] += 1
        else:
            unmatched += 1
    findings.append({"id": "F4", "level": "MEDIUM", "topic": "theme skew",
                     "threads": dict(hits.most_common()), "unmatched": unmatched})

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "t27_findings.json").write_text(
        json.dumps({"audit": "t27", "nav": str(NAV.relative_to(CODE)),
                    "generated_by": "audit_navigation.py", "findings": findings},
                   ensure_ascii=False, indent=2), encoding="utf-8")
    for f in findings:
        print(json.dumps(f, ensure_ascii=False)[:400])
    return 0


if __name__ == "__main__":
    sys.exit(main())
