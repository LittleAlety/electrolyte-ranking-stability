# WP2-STRICT-48 收尾诊断（2026-12-10）

## 当前：**46/48**

| 状态 | acceptance | 依据 |
|---|---|---|
| **EC / LiM_2plus** | ✅ accepted | `multi_basin_coverage`，`n_unique=2` —— ec_v2_p7 是**真新盆地** |
| **DOL / LiM_2plus** | ✅ accepted | `single_basin_verified`（修复后恢复）|
| DMC / M_plus | provisional | 欠 2 件事（见下）|
| DMC / LiM_2plus | provisional | 同上 |

## 已完成的 6 条腿（全部 HURRAY + 正常终止）

| 腿 | 虚频 | Gibbs (Eh) | 导入后 QC |
|---|---|---|---|
| `ec_v2_p7` | 0 | −349.73727889 | **computed** → EC 转 accepted |
| `ec_v2_p4` | 1 | −349.73637879 | qc_failed（鞍点）|
| DMC/M⁺ `tors_1_2_4_5` | 0 | −343.48547260 | 差 `max_step 2.39e-4 > 2e-4` |
| DMC/M⁺ `tors_0_1_2_3` | 1 | −343.48505603 | 鞍点 |
| DMC/LiM²⁺ `toward_3` | 0 | −350.92104863 | 差 `max_step 2.53e-4 > 2e-4` |
| DMC/LiM²⁺ `tors_0_1_2_3` | 0 | −350.92089674 | 差 `tolE 4.5e-7 > 2e-7` |

## 仿真验证（`work/hpc_wp6_tier1/ens_tools/simulate_endgame.py`）

把两条 reopt 腿标成 `computed` 后重跑双趟：

```
DMC|M_plus|p4_02_torsion_tors_1_2_4_5        kept=false dup_of=DMC|M_plus|primary
DMC|LiM_2plus|p4_02_li_coordination_toward_3 kept=false dup_of=DMC|LiM_2plus|primary
reviews: DMC|M_plus = resolved / single_basin_verified
         DMC|LiM_2plus = resolved / single_basin_verified
```

**⇒ reopt 一旦落地，两态的复核会正确判为 `single_basin_verified`。这条路走得通。**

## 但仿真暴露了 2 个仍会挡住 48/48 的关卡

### 关卡 A：`n_unresolved = 1`（每态）

来源是 `p4_01_torsion_tors_0_1_2_3`（**1 个虚频**）：
- 它只跑了 **1 次**真实计算
- `member_next_action` 因此返回 `reopt_from_own_converged_geometry`（"还能救"）
- 聚合器把它计为 `n_rescue` → `unresolved=1` → 强制 `provisional`

**处理**：预算规则是 `MAX_REAL_ATTEMPTS = 2`。跑第 2 次 attempt 后，
lineage 达到**终态** `limited_rescue_budget_exhausted`，不再声称"救援在途"。
这是预算规则本来的设计，**不是放宽阈值**。

已提交：`5065374`（index 0）、`5065375`（index 2）。

### 关卡 B：反作弊要求 `kept_pool_evidence` 指向**复现成员**而非 primary

仿真显示 reviewer 现在写的是 `DMC|M_plus|primary`，而聚合器反作弊
（`acceptance_decision`）要求 claimed 成员 ∈ `kept_keys`。

- `kept_keys` = 去重后保留的成员（这里就是 primary）
- 所以 `kept_pool_evidence=primary` **本应通过**……

但早前 `test_strict48_wiring_end_to_end.py::test_naming_the_primary_is_rejected_by_the_anti_cheat`
记录的行为是"指向 primary 被拒"。两者矛盾，需要**实测确认**当前代码到底接受哪一种，
再决定 reviewer 该写什么。

**下一步**：等 reopt 落地后跑真账本，用真实结果判定（不猜）。

## 提交的作业（全部因 QOS 排队）

| Job | 内容 | 状态 |
|---|---|---|
| 5065326 | index 1：DMC/M⁺ `tors_1_2_4_5` reopt | PD |
| 5065327 | index 3：DMC/LiM²⁺ `toward_3` reopt | PD |
| 5065374 | index 0：DMC/M⁺ `tors_0_1_2_3` 第 2 次 | PD |
| 5065375 | index 2：DMC/LiM²⁺ `tors_0_1_2_3` 第 2 次 | PD |

**阻塞原因（外部）**：QOS `MaxTRESPU = cpu=16`，已被同账号 `b77_hist`
的 4 个作业占满（4×4=16）。不抢占他人作业。

## 本轮修的代码缺陷

1. **`released_by_review` 不在认可列表** → DOL 每次重推导都被撤销历史裁决
   （committed 行是 review v2，当前代码 v3，prior-reuse 守卫从不触发）。
   这也是基线 `--check drifted` 的根源。
2. **`_probe_starts` 把空 seed 当作已登记起点**。
3. **reviewer 硬编码 dedup 路径** → 无法在暂存账本上验证（新增 `DEDUP_CSV` 常量）。

## 不改的东西

- 冻结 QC 阈值（TolE 2e-7 / max_step 2e-4 …）
- DOL 不重算
- 历史失败不删除
- 不把 `limited`/`provisional` 清零来凑数
