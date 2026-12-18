# HYPOTHESIS REGISTER 2.4 — OPEN RESEARCH 2.4

- 日期：2026-12-18；基准 2.3 最终 `e245f91`；机器可读版：`HYPOTHESIS_REGISTER_2_4.csv`。
- 历史 2.1/2.2/2.3 假设与预测全部保留（`HYPOTHESIS_REGISTER_2_1.md`/`_2_2.md`/`_2_3.md`）。

| ID | 假设 | 状态 | 关键证据 |
|---|---|---|---|
| H2.4-1 | 69–210 eV 深芯异常是代码/解析 bug | **REJECTED** | 参考定义混用（TMP P 1s、Na 1s）；同元素 C1s 离子行差中位 0.10 / 最大 0.33 eV |
| H2.4-2 | Li/Na/K 同几何同位置 dHOMO 差 ≤0.2 eV | **SUPPORTED** | DMC 极差 0.114 eV；DME 极差 0.167 eV |
| H2.4-3 | Li⁺ gas→water HOMO 位移由电荷态/连续介质共同势移主导，而非 Li 特异内部电子结构 | **SUPPORTED (conditional)** | dCore/dHOMO ~1.1；中性位移小；静态点电荷 ~0；Li 特异仍 NOT_IDENTIFIABLE |
| H2.4-4 | 显式第一壳层水消除大的 gas→water HOMO 位移 | **REJECTED** | Li⁺·DMC·(H₂O)₂ dHOMO 3.386 eV；DME 3.757 eV |
| H2.4-5 | 匹配 SMD 空腔内的 +1 点电荷在 1.0 eV 内复现 Li⁺ 水相 HOMO（P2.2-1） | **REJECTED** | ghost_pc 低于 Li⁺ 2.96–5.63 eV（6/6）；P2.2-1 FAIL |
| H2.4-6 | 响应描述符可迁移并比静态描述符增加信息 | **PARTIAL（同总体）** | 静态 |ρ| 0.9806 vs 响应 |ρ| 0.3702；消融显示 c 翻号；非独立分子/方法 |
| H2.4-7 | SMD(water) 让所有测试溶剂 α_iso 增大 | **SUPPORTED** | 6/6，+32–39%；DMC 46.80→62.59 a.u. |
| H2.4-8 | 三维有限场 α_iso 与解析 Polar 1 在 1% 内一致 | **SUPPORTED** | 46.82 vs 46.80 a.u.（0.04%） |
| H2.4-9 | DEC LiMR⁺ 鞍点沿虚频模存在更低极小点 | **PARTIAL / 方法依赖** | r2SCAN-3c 两侧收敛同一局部极小（0 虚频），但 wB97X-D4/def2-TZVPD SP 比鞍点高 +0.0186 eV；无合法 wB97X 极小 |
| H2.4-10 | 同元素 C1s 中位是比 all-deep 中位更稳定的离子行芯移估计量 | **SUPPORTED** | 离子行差中位 0.10 / 最大 0.33 eV |
| H2.4-11 | 当前数据可识别多体非加和 | **REJECTED** | 无 A/B/AB 对或三体；NOT_IDENTIFIABLE |
| H2.4-12 | 正确 SMD(water)+STAB 下 AN/DME 水相阴离子成为合法束缚态 | **REJECTED** | AN/DME SCF 收敛但 STAB 5/5 不稳定；仅 DMC 稳定（EA +0.741 eV）；还原轴 NOT_ESTABLISHED |

## 解释边界

- "SUPPORTED" 只对当前小样本/方法/环境成立；不主张普适。
- Li 特异性仍 **NOT_IDENTIFIABLE**；还原轴仍 **NOT_ESTABLISHED**；多体仍 **NOT_IDENTIFIABLE**。
- C3、OR-P5 未执行；DEC 仍无合法 wB97X 极小；C2 仍 PROVISIONAL。
