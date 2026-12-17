# HYPOTHESIS REGISTER 2.3 — OPEN RESEARCH 2.3

- 日期：2026-12-18；基准 2.2 `802bb9a`。
- 历史 2.1/2.2 假设与预测保留（`HYPOTHESIS_REGISTER_2_1.md`/`_2_2.md`）。

| 编号 | 理论 | 假设 | 证据 | 状态 |
|---|---|---|---|---|
| H23-01 | TH23-01 | Li⁺/Na⁺/阳离子的 ΔHOMO 主要由深芯代理的共同势移解释，内部响应小 | 2.2：dCore~4.2, dInt −0.4; 2.3 高层级复现 | SUPPORTED_CONDITIONAL（参考依赖大） |
| H23-02 | TH23-01 | 共同势移的参考定义依赖大，不能给唯一真实 ΔV_common | 三种深芯参考中位差 69 eV | SUPPORTED（数值审计） |
| H23-03 | TH23-02 | 空腔大小不是 Li⁺ vs 点电荷差异主因 | ghost-only ≈ neutral；ghost_pc 仍低 | SUPPORTED_CONDITIONAL |
| H23-04 | TH23-02 | 静态点电荷不能代表真实 Li⁺（不参与 SMD 反应场） | ghost_pc/ B_pc 仍 ~4 eV 低 | SUPPORTED |
| H23-05 | TH23-02 | Li 特异性在当前方法下不可识别 | Na≈Li；空腔不解释；点电荷不匹配 | NOT_IDENTIFIABLE |
| H23-06 | TH23-01 | 共同势移主导在 wB97X-D4/def2-TZVPD 仍成立 | DMC/DME dCore 4.25/4.25, dInt −0.41/−0.50 | SUPPORTED_CONDITIONAL（2 分子） |
| H23-07 | TH23-03 | 均值移动不改变 Pearson；低相关由 Var/Cov 控制 | 2.2/2.3 复算 | SUPPORTED |
| H23-08 | TH23-04 | C1≈C2 Top-6 但细排序 3/66 翻转；C3 未做 | 2.1/2.2 复算 | SUPPORTED_CONDITIONAL |
| H23-09 | TH23-05 | gas EA<0 但 STAB stable；SMD 可使 DMC 转正 | 2.2 3 分子 | SUPPORTED_CONDITIONAL |
| H23-10 | TH23-05 | 还原轴仍 NOT_ESTABLISHED（adiabatic/explicit EA 未做） | 2.1/2.2/2.3 | INCONCLUSIVE/NOT_ESTABLISHED |
| H23-11 | TH23-06 | 多体非加和不可识别 | 无 A/B/AB；C2 PROVISIONAL；DEC 鞍点 | NOT_IDENTIFIABLE |
| H23-12 | TH23-06 | DEC LiMR+ 是鞍点（−61.36 cm⁻¹）非 timeout | 原始 VIBRATIONAL | SUPPORTED |
| H23-13 | TH23-02 | Na 与 Li 的 HOMO 位移几乎相同 | 2.2 Na/Li 差 ≤0.2 eV | SUPPORTED |
| H23-14 | TH23-02 | K⁺ 也应≈Li/Na（待做） | 未做 | PROPOSED |
| H23-15 | TH23-02 | 距离/方向扫描可区分静电/短程（待做） | 未做 | PROPOSED |
| H23-16 | TH23-03 | 事前用独立变量预测响应误差（待做） | 样本少 | PROPOSED |
| H23-17 | TH23-04 | C3 额外搜索会找到更低盆地（待做） | 未做 | PROPOSED |
