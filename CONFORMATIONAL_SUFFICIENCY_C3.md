# CONFORMATIONAL_SUFFICIENCY_C3 — OPEN RESEARCH 2.3 (WP2322/2323)

- 日期：2026-12-18
- 数据：2.1 WP4 STRICT-48 复算（C0/C1/C2）；C3 未执行（本批未跑构象搜索）
- 状态：**C3 NOT_EXECUTED**；C0–C2 结论保留。

## C0–C2 摘要（2.1/2.2 复算）

| 层级 | 定义 | 成本 legs | 数据 |
|---|---|---:|---|
| C0 | 历史 primary | 48 | 已有 |
| C1 | 池内最低自由能 G_min | 81 | 已有 |
| C2 | 历史注册池系综 | 81 | 已有 |
| C3 | 额外独立搜索系综 | 新搜索 | **未执行** |

- C0→C2 翻转 8/66，Top-6 Jaccard 0.714；C1→C2 翻转 3/66，Top-6 Jaccard 1.000；
  C0/C1 参考选择主导（TMP C_ref_D +0.253 vs C_stat −0.011 eV）。
- `pool_limited` 23/48；C3 未执行 → 不能宣称 C1 全局充分。

## C3 设计（4–6 体系）

- 建议：TMP（参考选择异常）、DME（高柔性/参考主导）、SL（统计较大）、DMC（刚性负对照）、
  AN（小分子）等 4–6 个。
- 搜索：RDKit 生成多构象 + xTB GFN2 优化（不同起点，避免只在历史构象附近）；
  去重（RMSD/torsion）；能量窗口 3–5 kcal/mol；再 ORCA 单点/热化学（与历史同协议）。
- 判据：是否出现比现有池低 >0.05 eV 的新盆地；对 C1→C3、C2→C3 的排序/Top-6 影响；
  成本（legs/core-h）。
- 结果出来后更新 `CONFORMATIONAL_SUFFICIENCY_REPORT.md`；若 C3 发现新低能构象，
  必须修正“C1 足够”的结论。
