# MANY_BODY_RESPONSE_THEORY_2_4 — OPEN RESEARCH 2.4 (WP2433–2444)

- 日期：2026-12-18
- 状态：**MANY-BODY NONADDITIVITY = NOT_IDENTIFIABLE**（未改变）；本阶段只做了一次显式第一壳层
  cluster（WP2433），没有做 A/B/AB 的两体/三体分解。

## 1. 定义（写死，避免把不同量混在一起）

- 两体相互作用非加和：
  `ΔE_nl(AB) = E(AB, frozen monomer geometries) - E(A) - E(B)`；
  需要同一基组、同一几何、同一电荷/自旋，最好做 counterpoise。
- 响应非加和（对可观测 Y ∈ {ΔHOMO, Δcore, α_iso, μ}）：
  `ΔY_nl(AB) = Y(AB) - Y(A) - Y(B)`。
  注意 Y(AB) 的参考（同一 Hamiltonian/同一电荷态）必须一致；跨电荷态不能用绝对轨道能直接相减。
- 三体非加和：`ΔE_nl(ABC) = E(ABC) - E(AB) - E(AC) - E(BC) + E(A)+E(B)+E(C)`。
- 本阶段没有 A/B/AB 数据集，因此上述任一个量都**不可识别**。不把"显式 cluster 的位移"解释为
  两体/三体非加和：cluster `Li+·DMC·(H2O)2` 同时包含离子-溶剂、溶剂-溶剂和连续介质项，是混合量。

## 2. 2.4 已做的显式第一壳层（WP2433，不是多体识别）

- `Li+·DMC·(H2O)2`（19 原子）与 `Li+·DME·(H2O)2`（23 原子）：xTB GFN2 优化 + r2SCAN-3c
  gas / SMD(water) SP。
- gas→water：DMC cluster dHOMO **3.386** eV、dCore **4.095** eV；DME cluster dHOMO **3.757** eV、
  dCore **3.996** eV。
- 与隐式-only（2.2 E_li_frozen）：DMC dHOMO 3.838、DME 3.739；|Δ| 0.45 / 0.02 eV。
  → 显式第一壳层水**没有消除**大的 gas→water HOMO 位移（共同势移/连续介质仍主导）。
- 局限性：单一局部极小、仅 2 个水、xTB 几何；不是显式溶剂系综，也不是 A/B/AB 分解。

## 3. 识别条件（下一步最小可做实验）

1. 选 1–2 个中性 pair：`DMC·H2O`、`DME·H2O`（以及对照 `H2O·H2O`）。
2. 同一基组/几何下算 A、B、AB（以及可选 ABC），做 counterpoise。
3. 记录 `ΔE_nl`、`ΔHOMO_nl`、`Δcore_nl`、`Δα_nl`；报告数值与误差。
4. 若 `|ΔE_nl| < 1 kcal/mol` 且 `|ΔY_nl|` 小于方法不确定度，则多体非加和仍不可识别。
5. 在此之前：`M14 many-body = NOT_IDENTIFIABLE`；不宣称多体机制。

## 4. 与 2.3 的一致性

- 2.2/2.3 的 "nonadditivity NOT_IDENTIFIABLE" 保留。
- 2.4 新增的显式 cluster 只支持"连续介质共同势移 + 显式第一壳层不消除该位移"，
  不支持也不否定多体非加和。
