# Step 0 — GFN2-xTB motif 筛（t33 交付件）

**任务：** t33（WP6 前置；对应 t11 中 Lead 2026-11-26 批准的 Step 0）
**引擎：** GFN2-xTB **6.7.1pre**，单线程，本地运行，**无 HPC**
**成本：** 一次完整重跑 36 条腿 = **58.6 s 墙钟 × 1 线程 ≈ 0.016 core-h**（限额 0.5 core-h，用掉 3%）
**性质：** 只读筛。**未提交任何 HPC 作业、未改任何冻结判据、未产出任何 C2 结论**

> **这不是新做的实验。** 本目录是 t11 的 Step 0 在 t33 指定路径下的交付视图：
> 证据本体与生成器在
> [`../wp6_step0_1to1_motifs.csv`](../wp6_step0_1to1_motifs.csv)、
> [`../wp6_step0_dme_screen.csv`](../wp6_step0_dme_screen.csv)、
> [`../wp6_step0_report.md`](../wp6_step0_report.md)、
> [`../wp6_step0_status.json`](../wp6_step0_status.json)、
> 36 个收敛几何 [`../wp6_step0_structures/`](../wp6_step0_structures/)；
> 生成器 `scripts/production/validation/build_wp6_step0_motif_screen.py`（已登记 registry + docs/65 §3.1）。
> 本目录只放**汇总表 + 逐腿表 + 几何哈希清单 + 本报告 + 机器可读摘要**，
> **不复制 36 个几何**，避免同一份证据出现两个副本。
>
> 本目录文件：`step0_report.md`（本文件）、`motif_screen_summary.csv`（12 分子汇总）、
> `motif_list_12molecules.csv`（1:1 motif 明细）、`dme_displacement_screen.csv`（36 腿明细）、
> `structures_sha256.csv`（36 个几何的 sha256+字节）、`step0_summary.json`（机器可读）。

---

## 0. 先回答任务问的三件事

### ① DME 会不会出现 `Li(DME)₂ + 游离 M`？——**不会**

12 分子 × 3 腿 = **36 条腿**，全部 xTB 正常终止：

| 判定 | 分子数 | 分子 |
|---|---|---|
| **单一极小（M 保持结合，B 起点自己走回 A）** | **10** | DMC、EMC、DEC、EC、DME、DOL、GBL、SL、DMSO、AN |
| M 回来但落点更高（较差构象，非更低位点） | 1 | PC（+0.28 eV） |
| M 回来且落点更低（A 起点非最优构象） | 1 | TMP（−0.15 eV） |
| **游离态是更低极小（真位移）** | **0** | — |

QC：`n_displaced = 0`、`n_proton_transfer_legs = 0`、`n_invalid_proton_transfer = 0`。

### ② 12 分子的 1:1 motif 清单（取自**冻结生产几何**，非 xTB 近似）

见 [`motif_list_12molecules.csv`](motif_list_12molecules.csv)。汇总：

- **单齿 9 个**：DMC / EMC / DEC / EC / PC / GBL（羰基 **O=**）、DMSO（**S=O**）、TMP（**P=O**）、AN（**腈 N**）
- **双齿 3 个**：DME（醚 O⁻,O⁻）、DOL（醚 O⁻,O⁻）、SL（磺酰 O=,O=）

### ③ 若 DME 被挤出，Tier 1 的替代设计——**本轮不需要启用**

因为 0 条腿出现「游离态更低」。若将来真出现，预案是：把该分子从「探针」降级为 `motif_switch` 案例单列、Tier 1 用 Tier 2 的强给体分子补位、并把「配位竞争」升级为独立子问题——已写进 [`../wp6_step0_report.md`](../wp6_step0_report.md) 问题 3。

---

## 1. 方法（为什么这样筛）

1. **1:1 基线零计算**：取冻结生产方法下 [LiM]⁺ 的收敛几何，量 Li–(O/N) 距离（≤2.60 Å 计一个接触）并按键长判给体类别（C=O ≤1.30、S=O/P=O ≤1.60、其余醚 O⁻）。
2. **[Li·M·DME]⁺ 双向括号**：
   - **A**：生产几何 + DME 用 Stage-9 的 `place_second_ligand` 放在 Li⁺ 球面（取 clearance 最好的 2 个放置）→ 看 **M 会不会掉**；
   - **B**：Li 先占 DME、M 推到 3.6–6.0 Å 外 → 看 **M 会不会自己回来**。
3. **按能量判，不看接触**：ΔE(B−A) ≤ 0.10 eV 记为同一极小；B 停在 Li(DME)₂ 且**能量更高**时记为亚稳极小，不记为位移。
4. **质子迁移护栏**：这些分子没有可解离质子，检出 O–H/N–H 即意味着起点把原子塞太近；该腿自动换更远/反向起点重试（≤3 变体），仍不可用才标 `INVALID_PROTON_TRANSFER`。
   - 首轮曾有 2 条腿（DOL(B)、AN(B)）出过这个伪像，重试后归零——那次伪像曾一度被误读成「AN 会被挤掉 +0.56 eV」，**已作废**。

---

## 2. 成本

| 项 | 值 |
|---|---|
| 引擎 | GFN2-xTB 6.7.1pre，单线程 |
| 腿数 | 36（12 分子 × 3） |
| 一次完整重跑 | **58.6 s 墙钟** |
| 折算 | **≈0.016 core-h**（限额 0.5，用掉 **3%**） |
| HPC | **0**（全程本地） |

---

## 3. 可复现

```bash
cd 电解液溶剂HB-Code
export PYTHONPATH="E:/Claude Code/电解液溶剂-HB/.deps-wp2"
python scripts/production/validation/build_wp6_step0_motif_screen.py --check
# 期望：4 个产物全 [ OK ]，exit 0（2026-12-01 实测通过，58.6 s）
```

`--check` 会**真的重跑 36 条腿**再逐字节比对，所以「可复现」是实测而非声明。xTB scratch 落在**仓外** `_local/wp6_step0_scratch/`，仓库里只留 36 个收敛几何。

---

## 4. 范围限定（不得越过）

这是**局部极小筛**（每分子 A 两起点 + B 一起点，必要时重试），**不是全局/构象搜索**。
「DME 不把 M 挤掉」的强度是「从这些合理起点出发都没掉，且游离态能量更高」，**不等于**「任何构象下都不可能掉」。

**且它不影响任何 C2 结论的口径**：`S_LiR` 没有 method 轴，C2 的一切结论仍只能是 **provisional**，不得进入可认证翻转计数。
