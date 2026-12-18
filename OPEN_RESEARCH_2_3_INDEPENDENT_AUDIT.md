# OPEN RESEARCH 2.3 独立复审（OPEN RESEARCH 2.4 / WP2401）

- 日期：2026-12-18；基准 `e245f91`；零新计算复算
- 脚本：`build_open_research_2_4_wp2401_2402_audit.py`
- 输出：`outputs/physics_completion/open_research_2_4/wp2401_20261218/`

## 复算结果（全部一致）

| 量 | 值 |
|---|---:|
| Pair A 静态 Pearson | −0.9806 |
| Pair A 响应 Pearson | −0.3702 |
| 公式 ρ | −0.3702 |
| TMP C_ref_D | +0.2529 |
| 台账行 | 143（ok 141，failed 2）|
| 2.2 作业 | 100（98 ok）|
| 2.3 作业 | 43（全部 ok：ghost 12 + highlevel 8 + distance 16 + field 7）|

## 独立审计要点

1. 2.3 的 43 个新作业全部 `ORCA TERMINATED NORMALLY`；2.2 的 100 个中 98 ok、2 failed
   （AN/DME anion water）——失败保留不填数。
2. 2.3 的"69–210 eV 核心参考差"经审计不是代码 bug，而是**参考定义混用**（Na 1s、TMP P 1s）
   导致 median 与 mean 的差；不是唯一物理势。见 `CORE_REFERENCE_ANOMALY_REPORT.md`。
3. P3.1 仍保留历史 PASS（新计算验证），但**不是独立分子/方法验证**（2.3 ghost 只证明点电荷
   模型 ≠ 真实离子）。2.3 的 ghost/距离/外场都是新计算验证，不升级为独立验证。
4. 历史负结果全部保留。
