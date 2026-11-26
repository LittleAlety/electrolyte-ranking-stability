# -*- coding: utf-8 -*-
"""冻结 TEGDME|M c030 的 Opt 成果（C385）。

用户指示：「冻结已收敛几何、输入和可用检查点，不重算 Opt」。
本脚本只做清点 + 校验和 + 冻结核对，不做任何计算。
"""
import hashlib
import json
import os

WS = r"E:/Claude Code/电解液溶剂-HB"
OUT = os.path.join(WS, "电解液溶剂HB-Code/work/evidence18_strict_closure_20261116_codex")

# 已下载到本地的 Opt 产物
LOCAL = os.path.join(WS, "work/tegdme_c030_opt_20261123")

EXPECT = {
    "job.xyz": {"what": "Opt 收敛后的几何（37 原子）", "must_have": True},
    "job.out": {"what": "Opt 的完整输出（含 THE OPTIMIZATION HAS CONVERGED）", "must_have": True},
    "job.gbw": {"what": "收敛的 SCF 轨道（可供 AnFreq 复用，避免重做 SCF）", "must_have": False},
}

# 关键断言：这些必须在冻结件里成立，否则冻结无意义
ASSERTIONS = [
    ("converged_marker", "THE OPTIMIZATION HAS CONVERGED"),
    ("hurray", "HURRAY"),
]


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    result = {"local_dir": LOCAL, "files": {}, "assertions": {}, "missing": [], "frozen": False}

    for name, meta in EXPECT.items():
        p = os.path.join(LOCAL, name)
        if not os.path.exists(p):
            if meta["must_have"]:
                result["missing"].append(name)
            result["files"][name] = {"present": False, "what": meta["what"]}
            continue
        result["files"][name] = {
            "present": True,
            "what": meta["what"],
            "bytes": os.path.getsize(p),
            "sha256": sha(p),
        }

    # 断言：收敛标记与几何原子数
    jo = os.path.join(LOCAL, "job.out")
    if os.path.exists(jo):
        txt = open(jo, encoding="utf-8", errors="replace").read()
        for key, needle in ASSERTIONS:
            result["assertions"][key] = needle in txt
        # 取最后一次 FINAL SINGLE POINT ENERGY
        import re
        m = re.findall(r"FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)", txt)
        result["assertions"]["n_final_sp"] = len(m)
        result["assertions"]["last_final_sp_eh"] = float(m[-1]) if m else None
        result["assertions"]["has_anfreq"] = "VIBRATIONAL FREQUENCIES" in txt

    jx = os.path.join(LOCAL, "job.xyz")
    if os.path.exists(jx):
        lines = open(jx, encoding="utf-8", errors="replace").read().splitlines()
        n = int(lines[0].split()[0])
        els = [l.split()[0] for l in lines[2:2 + n] if l.strip()]
        from collections import Counter
        result["assertions"]["geom_atoms"] = n
        result["assertions"]["geom_composition"] = dict(sorted(Counter(els).items()))

    ok = (
        not result["missing"]
        and result["assertions"].get("converged_marker") is True
        and result["assertions"].get("geom_atoms") == 37
        and result["assertions"].get("last_final_sp_eh") is not None
    )
    result["frozen"] = ok
    result["frozen_meaning"] = (
        "Opt 结果已保全，可随时对 job.xyz 单独补 AnFreq；不需要重算 Opt（那要 19.3 小时）。"
        "注意：本冻结只证明 Opt 收敛，**不证明 c030 是已认证的极小**——那需要频率。"
    )
    out = os.path.join(OUT, "TEGDME_C030_OPT_FROZEN.json")
    json.dump(result, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("写入", out)
    print("frozen =", ok)
    for k, v in result["files"].items():
        print("  %-10s present=%s %s" % (k, v["present"],
                                         (str(v.get("bytes")) + "B " + v.get("sha256", "")[:16]) if v["present"] else ""))
    print("断言:")
    for k, v in result["assertions"].items():
        print("  %-22s %s" % (k, v))
    return 0 if ok else 3


if __name__ == "__main__":
    raise SystemExit(main())
