# WP3 授权记录 v1（Lead 2026-11-26 裁决）

- schema：`wp3.authorization/v1`
- 记录生成（UTC）：`2026-11-26T11:07:57.208272+00:00`
- 裁决：**approved_with_conditions**（approver=lead，date=2026-11-26，task=t8）
- 额度上限：**1177.8 core-h** = Tier 1 981.5 + 救援预留 196.3
- 批准：Tier 1、rescue_reserve ；未批：Tier 2、Tier 3
- t8 状态：in_progress（验收标准尚未满足，不得提前 complete）

## 1. 强制分段：pilot 8 腿

- 分子：C01 DMC、C08 DME
- 腿（每分子 4 条，共 8 条，约 35 core-h）：
  - 气相 M opt_freq
  - SMD M_minus opt_freq
  - 气相 M+ 单点（在气相 M 几何上）
  - 气相 M− 单点（在气相 M 几何上）
- 继续门槛：pilot 实测单腿核时在模型 +25% 内才继续其余 Tier 1
- 超限处置：超出 +25% 则回报重估，不得自行续投
- 理由：气相 ×0.85 与单点 0.5 core-h 都是假设；144 条阴离子腿用的是 fallback 全局均值，必须先用 pilot 校准

## 2. 配额纪律

- `ordering`：排在 b742 之后；不抢占、不取消、不共享它的 slot
- `pre_submit_check`：提交前用 squeue / sacctmgr 核对实际占用
- `max_concurrent_legs`：4
- `cpu_top`：4 腿 × 4 核 = 16 CPU 正好顶格
- `submission_shape`：分批提交，不把 180 腿一次推进队列

## 3. 四项答复

### 1. CREST 缺失

裁决：批准 (b)：沿用已登记协议（RDKit ETKDG 多种子 + GFN2-xTB + 6 kcal/mol 窗 + RMSD 0.35 Å / 10° 去重），不装 CREST

要求：

- manifest 与 status audit 显式写 crest_available=false，并记为采样协议限制
- CREST 复算审计不属本批；将来若做须作为版本化协议变更，且只在小分子集上执行
- CREST 复算结果不得与本次数据混池

### 2. 配额

裁决：排在 b742 之后，不抢占/不取消/不共享其 slot

要求：

- 提交前用 squeue / sacctmgr 核对实际占用
- ≤4 并发腿（4×4 核 = 16 CPU 顶格）
- 分批投，不一次把 180 腿全推入队列

### 3. 气相阴离子

裁决：接受 P1a_red=None 作为**有界**结论：「在 wB97X-D4/def2-TZVPD、垂直/尝试绝热定义下未得到束缚阴离子」

要求：

- 必须留证据：E(M−)−E(M) 的符号与数值、<S**2>、阴离子轨道/几何来源
- 按 unbound_anion 逐分子登记，汇总为「0/12 eligible at this method/protocol」
- 禁止表述为「这些分子不能还原」或「没有还原化学」
- Tier 3 门控保持：任一分子复算显示束缚就跑

### 4. 既有 SMD 腿五项数值回填

裁决：批准，但另立 t13（只读、不改 acceptance 标签）

要求：

- 输出 strict_geometry_backfill_v1.csv（t13 交付物）
- 与 t3 协调：t3 负责三态 QC 逻辑，t13 只供数值
- WP3 不重复实现解析器

## 4. pin：规范内容哈希 vs 提交字节哈希

要求：manifest 同时记录规范内容哈希与提交 blob 的字节 sha256；builder 加 --verify；授权落成 wp3_authorization_v1.{json,md}

原因：工作树 CRLF 与 git blob LF 的差异会让下游对文件 sha256 与声明对不上（同 t2 陷阱）

- manifest 自报 manifest_hash = 规范内容哈希（排除自指字段，sort_keys，与换行无关）
- builder 以 newline='\n' 写盘 -> 工作树字节 = git blob 字节
- 字节 sha256 登记在本授权记录的 pins.manifest.file_sha256（自指无法写在 manifest 内）
- builder --verify 重建后比对规范哈希/腿哈希并打印字节 sha256 与 CRLF 计数

| 对象 | 规范内容哈希 | 文件字节 sha256 | bytes | CRLF 行 |
| --- | --- | --- | --- | --- |
| manifest v1（授权后） | `4634b9e67338823ca0e596612b28295408159556204935267ec56ba046ecfb54` | `15a4cf0f4d9774dde28a81fef795543ca07085efac019d3e1ad6c0eb4fd0fc7c` | 268480 | 0 |
| status audit v1 | （见 json，无自报哈希） | `e0f5291fef7434d0915991ee9efa745f4447a9f4b49255e144812d8f46a95f32` | 35729 | 0 |

授权前版本（Lead 重算核验）：`ebe881094173af51d92f6f6148c035aade9ea6ae8ea7a5fc8e87be690f6980d2`；腿清单哈希 `5ebdc9e60e17b6b95c57755aa6f05413406d14ec10c96896ee45ab5aa5c52cee`。

本次补写是 **metadata_only**：新增 crest_available=false、sampling_protocol 限制块、hash_policy 块、authorization 状态/分段条件；范围未变（腿清单规范哈希 5ebdc9e60e17b6b95c57755aa6f05413406d14ec10c96896ee45ab5aa5c52cee == 授权版本 5ebdc9e60e17b6b95c57755aa6f05413406d14ec10c96896ee45ab5aa5c52cee）。

## 5. 复算

- `verify_command`：python scripts/production/wp3/build_wp3_manifest_v1.py --verify
- `expected_canonical_hash`：4634b9e67338823ca0e596612b28295408159556204935267ec56ba046ecfb54
- `expected_legs_hash`：5ebdc9e60e17b6b95c57755aa6f05413406d14ec10c96896ee45ab5aa5c52cee
- `expected_file_sha256`：15a4cf0f4d9774dde28a81fef795543ca07085efac019d3e1ad6c0eb4fd0fc7c
- `pytest`：python -m pytest tests/test_wp3_production.py tests/test_wp3_production_builders.py -q

