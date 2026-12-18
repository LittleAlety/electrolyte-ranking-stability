# ION_SPECIFICITY_THEORY_2_4 — OPEN RESEARCH 2.4 (WP2409–2420)

- 日期：2026-12-18
- 数据：2.2/2.3 Li/Na；2.4 K⁺（DMC/DME gas/water，4 SP）；2.3 距离扫描；ghost 匹配
- 软件能力：见 `EMBEDDING_CAPABILITY_MATRIX.csv`（ORCA point-charge-in-cavity 不可用；SAPT 不可用；PySCF/Psi4 未装）

## 1. Li/Na/K 同几何同位置（DMC/DME，r=1.9 Å）

| 分子 | Li dHOMO | Na dHOMO | K dHOMO | Li dCore | K dCore |
|---|---:|---:|---:|---:|---:|
| DMC | 3.838 | 3.755 (2.2) | 3.724 | 4.222 | 4.427 |
| DME | 3.739 | 3.653 (2.2) | 3.572 | 4.236 | 4.333 |

- Li≈Na≈K（DMC 极差 0.114 eV、DME 极差 0.167 eV）→ 不是 Li 特异性；
  是电荷态 + 连续介质溶剂化（共同势移）。
- K 的深芯参考含 K 1s/2s/2p（更重）→ core median 跨金属不可比（见 CORE_REFERENCE_ANOMALY_REPORT）；
  K dCore 偏大是参考混合的伪影，不应解读为 K 特异。
- 显式第一壳层（WP2433）：`Li⁺·DMC·(H₂O)₂` dHOMO 3.386、`Li⁺·DME·(H₂O)₂` 3.757 eV；
  与隐式 Li⁺ 差 0.45/0.02 eV → 显式壳层没有消除共同势移的大位移。

## 2. 距离扫描（2.3 WP2311，DMC/DME 1.6–2.5 Å）

- gas HOMO 随距离减小而降低；water 屏蔽；1.9 Å = 2.2 E_li_frozen。

## 3. 竞争机制

见 `ION_SPECIFICITY_COMPETING_MECHANISMS.csv`：H-A 静电/反应场主导（支持）、H-B 局域电场（部分）、
H-C 诱导极化（弱）、H-D 短程电子作用（不可识别）、H-E 几何（次）、H-F 多机制耦合（当前最稳）。

## 4. 结论

Li/Na/K 几乎相同；空腔匹配不解释 2.2 差异；静态点电荷不参与反应场；Li 特异性 NOT_IDENTIFIABLE。
冻结预测 P2.2-1（匹配空腔点电荷在 1.0 eV 内复现 Li⁺ HOMO）**FAIL**（2.3 ghost_pc 仍低
2.96–5.63 eV）。显式第一壳层（WP2433）与 K⁺（WP2412）都不支持 Li 特异叙事。
