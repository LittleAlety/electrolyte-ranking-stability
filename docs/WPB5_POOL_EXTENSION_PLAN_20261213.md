# WPB5 扩池计划：核验既有 extension pool

- 日期：2026-12-13
- 前序：D8 完成 → `wp5_pool_extension = triggered`（仅由实验完整性触发）
- **本文件只是计划。本轮不启动任何新分子 ORCA 计算，新增化学计算预算 = 0 core-hours。**

---

## 一、为什么现在谈扩池

D7.3 把 `task B` 采集效率未建立的原因定位到**池规模与任务可辨识性**，而不是策略数量：

| 证据 | 值 |
|---|---|
| `D_coord` 标准差 | **0.2355**（S_f 0.7444 / S_Li 0.6487）|
| `D_coord` 成对分离中位数 | **0.207 eV**（S_f/S_Li 约 0.79 eV）|
| 信噪比 | **4.9×–26.4×**（S_f/S_Li 为 18.6×–100×）|
| task B 达标轴的剩余候选 | **全部 ≤2**（与池耗尽不可区分）|
| 池规模 | 12 分子，初始 4 标签，最多 8 次查询 |

**12 分子池对 `D_coord`（一个差值量）没有足够的分离度与查询余量。**
所以扩池的方向不是"多算几个分子"，而是**扩大池宽并补足家族覆盖**，
让 `D_coord` 的成对分离有机会超过方法不确定性。

---

## 二、既有 extension pool 核验结果

来源：`data/metadata/physics_completion_extension_pool.csv`
（batch = `physics_completion_v1_extension`，status 全部 `FROZEN_NOT_COMPUTED`）

**共 11 个候选，全部尚未计算。**

| mol_id | 名称 | 家族 | role | 与主集家族重复 |
|---|---|---|---|---|
| C06 | FEC | cyclic_carbonate | additive | 是 |
| C07 | VC | cyclic_carbonate | additive | 是 |
| C18 | SN | nitrile | additive | 是 |
| C11 | EA | ester | solvent | 是 |
| C12 | MA | ester | solvent | 是 |
| C10 | TEGDME | ether | co-solvent | 是 |
| B37 | ES | **sulfite** | additive | **否（新家族）** |
| B38 | PS | **sultone** | additive | **否（新家族）** |
| B39 | HMDSO | **siloxane** | co-solvent | **否（新家族）** |
| B24 | THTO | sulfoxide | co-solvent | 是 |
| B09 | DEE | ether | co-solvent | 是 |

### 关键核验结论

1. **与主集 12 分子零重名重叠**（`FEC/VC/SN/EA/MA/TEGDME/ES/PS/HMDSO/THTO/DEE` 均不在主集）。
2. **新增 3 个家族**：`sulfite`、`sultone`、`siloxane` —— 主集的 8 个家族里没有这三个。
3. **role 分布**：additive 5 / solvent 2 / co-solvent 4 —— 覆盖成膜添加剂、共溶剂两个主集缺失的角色。
4. 每个候选都预登记了特征计划：`X0+P1 (task A free); X0+X1 (task B Li shift)`。
5. `family_dup_with_main_set=true` 的 8 个候选与主集**同家族但不同分子**（例如主集有 EC/PC，这里补 FEC/VC）——
   这是**家族内扩展**，用于提高同家族内的分离度，不是重复。

---

## 三、预算核算（ESTIMATE，不是实测）

以 `production_cost_ledger.csv` 中 **58 条 complete 腿**的实测中位数为锚点：

| 态 | 中位数 core-h |
|---|---|
| M | 4.571 |
| M_plus | 11.646 |
| LiM_plus | 9.775 |
| LiM_2plus | 11.375 |
| **单分子四态合计** | **37.367** |

| 方案 | 分子数 | 中心估计 | 1.4–2.2 区间 |
|---|---|---|---|
| 全扩（11 个候选 × 4 态）| 11 | **411 core-h** | 575 – 904 core-h |

**三处必须声明的限制**：

1. 该数是**按同态中位数外推的 ESTIMATE**，不是实测，不得作为承诺值。
2. **DEC 两腿不完整会拉低中位数**（D3.1 = PARTIAL），真实成本**可能更高**，
   区间上限 904 core-h 更能反映风险。
3. 新增的 siloxane / sulfite / sultone 家族**没有同家族成本锚点**，
   这些分子的成本不确定性最大。

---

## 四、建议的分阶段方案

按"先小后大、先能回答问题再扩量"排序：

| 阶段 | 内容 | 分子 | 腿 | 中心估计 | 能回答什么 |
|---|---|---|---|---|---|
| **P0** | 3 个新家族锚点（ES / PS / HMDSO）**仅 task A 自由对** | 3 | 6 | **≈49 core-h** | 新家族的 `S_f` 分离度是否足够 |
| **P1** | 上述 3 个补 Li 两态（凑成四态）| 3 | +6 | **+≈63 core-h** | 新家族的 `D_coord` 是否比主集更可辨识 |
| **P2** | 8 个同家族扩展中的 4 个（FEC/VC/EA/TEGDME）四态 | 4 | 16 | **≈150 core-h** | 同家族内分离度能否提升 |
| **P3** | 其余 4 个（SN/MA/THTO/DEE）四态 | 4 | 16 | **≈150 core-h** | 补全 role 覆盖 |

**推荐先做 P0（≈49 core-h）**：成本最低，却直接检验"扩池能否提升 `D_coord` 可辨识性"
这一核心假设。若 P0 显示新家族的 `S_f` 分离度仍不足，则后续阶段需要重新设计，
先花 49 再决定是否花 400+ 是合理的。

---

## 五、必须同时满足的前置条件

1. **DEC 成本闭合优先**：G3 目前 `NOT_ASSESSABLE`，扩池会让成本缺口更大。
   建议先补 DEC 两腿（需另行授权重新测量），否则扩池后的成本效益门仍然不可判定。
2. **不改变冻结协议**：若扩池，必须沿用
   `wB97X-D4 / def2-TZVPD / SMD(MeCN) / VeryTightOpt / AnFreq / TightSCF / SlowConv`
   与 `protocol_version 1.3`，否则新旧分子不可比。
3. **停止预算需重新预注册**：12 分子池的 `16/20` 联合规则在更大池上的含义会变
   （剩余候选更多，近耗尽问题缓解），必须在跑之前写死新方案，**不能事后调**。
4. **不得与 WPB2 混算**：扩池是 WPB5 的新 cohort，WPB2 的 48/48 结果保持独立冻结。

---

## 六、本轮未做的事

- 未启动任何新分子 ORCA 计算
- 未修改 extension pool 文件
- 未修改停止预算或评估协议
- 未把 ESTIMATE 写成实测成本
- 未触碰 WPB2 冻结账本与 D5/D6 产物

---

## 七、需要用户裁决的问题

1. **是否授权 P0（ES/PS/HMDSO × task A 自由对，≈49 core-h）？**
2. **是否先补 DEC 两腿成本**（唯一让 G3 可判定的路径，需单独授权测量）？
3. 若扩池，**新 cohort 的停止预算规则**是否沿用 `16/20`，还是按更大池重新预注册？