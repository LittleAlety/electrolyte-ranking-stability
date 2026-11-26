# WP4 授权记录 v1（Lead 2026-11-26 裁决）

> 由 `scripts/wp4_li_coordination/build_wp4_authorization_v1.py` 生成；**零新增电子结构计算、未提交任何作业**。

## 1. 预算：批准，强制两段

| 项 | 值 |
|---|---|
| 总额上限（中位） | **194.8 core-h** |
| p90 | 360.1 core-h，**仅应急、需再次报批** |
| Stage A | 4 条 `[LiM]⁰`（DEC/SL/DME/DOL）+ xTB ESP_min；约 **43.3 core-h**（4 × 实测中位 10.824） |
| Stage B | 仅当 Stage A 实测在模型 +25% 内：余 8 条 `[LiM]⁰` + 5 腿 motif 核查 + C16 重筛（约 151.5 core-h）；超出则回报重估、不得自行续投 |

### Stage A 执行状态

| 子项 | 状态 | 说明 |
|---|---|---|
| xTB/ESP 位点 | **已执行** | 用 `orca_vpot` 读**既有生产波函数**（零新增 SCF）：6/12 分子有保留的 `.gbw`，另 6 个 fail-visible 记 `wavefunction_not_kept`。产物 `esp_site_basicity.{csv,json}` |
| 4 条 `[LiM]⁰` DFT 腿 | **已备包、未提交** | 输入/几何/清单在 `work/wp4_li_m0_v1/`，逐腿 sha256；等两个协议项签核（见下） |

**两个待签的协议项（fail-closed，不自行越过）：**

1. **P1 驱动**：冻结的生产驱动 `run_wp2_production.py` 的 `STATES` 只有四个态；新增 `LiM_0` 需改冻结驱动或另写 WP4 驱动 —— 改冻结驱动需要签核。
2. **P2 起点规则**：`[LiM]⁰` 的起点 = 该分子 pilot 的 `[LiM]⁰` 最优点（若有；SL/DME/DOL），否则用该分子**自己的生产 `[LiM]⁺` 几何**（DEC；还原态与 1+ 同连接性，且不链入其它态的系综）。

## 2. 配额纪律（同 WP3）

- **不抢占、不取消 b742**（16 CPU GrpTRES）；
- **≤4 并发腿（≤16 CPU）**；
- 提交前核对 `squeue` / `sacctmgr` 实测占用；
- 每作业一个不可变运行目录，保留输入 + 日志 + sha256。

## 3. 其余三项裁决

| 事项 | 裁决 | 归属 | 条件 |
|---|---|---|---|
| C17 元数据修正 | 批准，**零计算** | wp0 / t5 | 版本化修正（old/new、证据 SHA `0fa42c38…`、生效范围），保留旧字节，不得静默覆盖冻结账本；修正后从 HOLD 降为「已解释并修正」 |
| C04 | **维持 HOLD，禁止加算** | wp0 / t5 | 先做零计算对账判定哪条记录权威；未解前采保守读法（QC failed / 同盆地） |
| PC 补方法轴 | 批准，**单点级** | wp1 / t6 | PC 4 主态 × S2/S4（约 8–16 SP，约 0.068 core-h/SP），不重算几何、不做 Opt/Freq |

## 4. pin

| 对象 | canonical 内容哈希 | 文件字节 sha256 |
|---|---|---|
| `motif_budget_request.json` | `2f864c34d44510e8e2fce5f660627b6f9f4b2a03847650a1fcb6c157852e75dd` | `6982680b9b322b6067958a953bfbe9758135fc1bc029a050e8434c937afbf4ad` |
| `flip_certification_manifest.json` | `1c563090c67875cfa976551b379e201a4a28c419274bb9c1aab73f163b545dd9` | `1750f186ac1c5f90bc8862ec7c2c7358460ee0d67851fe152cfeea555b9d8ecf` |

## 5. Stage A 作业清单

| 分子 | 态 | q/m | 起点 | 起点类型 | 预计 core-h | 状态 |
|---|---|---|---|---|---|---|
| DEC | LiM_0 | 0/2 | `work/wp2prod/DEC/LiM_plus/DEC_LiM_plus_opt.xyz` | production_LiM_plus_optimum | 10.824 | prepared_awaiting_driver_decision |
| SL | LiM_0 | 0/2 | `outputs/week5/c1/SL/SL_m1_reduced_opt.xyz` | pilot_LiM0_optimum | 10.824 | prepared_awaiting_driver_decision |
| DME | LiM_0 | 0/2 | `outputs/week5/c1/DME/DME_m1_reduced_opt.xyz` | pilot_LiM0_optimum | 10.824 | prepared_awaiting_driver_decision |
| DOL | LiM_0 | 0/2 | `outputs/week5/c1/DOL/DOL_m1_reduced_opt.xyz` | pilot_LiM0_optimum | 10.824 | prepared_awaiting_driver_decision |

## 6. 等 PC method band 到位后的升级规则（预注册）

见 `WP4_addendum_flip_cases.md` §9 / 主报告 §6.2：当 t6 给出 PC 的 S2/S4 band 后，
Top-3/4 边界（EC 8.7520 vs PC 8.5583，间距 0.1937 eV）按以下规则升级：

* 若 `h_method(PC) + h_other(EC 的实测 band) < 0.1937 eV` → 边界**可判**（EC 在 Top-3）；
* 否则 → 边界**不可判**，Top-k 结论继续报 unresolved，并给出实测的 band 数值。

在该 band 到位之前，主报告的 Top-3/4 结论保持 **unresolved**。

