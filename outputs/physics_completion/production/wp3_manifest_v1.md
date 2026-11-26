# WP3 生产 manifest v1（待 Lead 授权）

- batch: `wp3_redox_production_v1`（task t8，申请者 wp3-redox-production）
- 授权状态：**approved_with_conditions**
- manifest hash：`4634b9e67338823ca0e596612b28295408159556204935267ec56ba046ecfb54`

## 1. 范围

- 分子：12 个（C01, C02, C03, C04, C05, C08, C09, C13, C14, C15, C16, C17）
- 电荷态：M / M_plus / M_minus（中性/阳离子/阴离子，各自独立采样与优化）
- 目标量：`P1v_ox`, `P1v_red`, `P1a_ox`, `P1a_red`, `P2_ox`, `P2_red`
- 协议：wB97X-D4/def2-TZVPD，P2 = SMD(acetonitrile)，P1 = gas，VeryTightOpt + AnFreq + TightSCF SlowConv，qRRHO(v1.3)
- 采样：`crest_available=false`（absent on cluster ($HOME/project/soft has orca + xtb only) and on the local machine）；采用registered GFN2-xTB multi-seed protocol (route b)
  - 限制：本条是**采样协议限制**：没有 CREST/GFN2 的 metadynamics 级搜索，不能声称全局构象极小已穷尽；该限制随标签一起登记，不得在论文里表述为完备采样。
  - 复算政策：CREST 复算审计不属本批；将来若做，必须作为版本化协议变更、且只在小分子子集上执行，不得与本次数据混池。

## 2. 结构数与核时

| 档 | 腿数（去重后） | 预估核时 | 16 CPU 满配额墙钟 |
| --- | --- | --- | --- |
| Tier 1（必需：P1v + 气相 M + P1a_ox + SMD 阴离子） | 180 | 981.5 core-h | 61.3 h |
| Tier 2（柔性分子 3→6 采样扩样） | 60 | 327.2 core-h | 20.4 h |
| Tier 3（条件：气相绝热 EA，阴离子束缚才跑） | 48 | 431.7 core-h | 27.0 h |
| 救援预留（Tier 1 × 20%） | - | 196.3 core-h | 12.3 h |

**建议批准范围：Tier 1 + 救援预留 = 1177.8 core-h**（约 3.1 天满配额墙钟）。

各态腿数：M:48, M_minus:144, M_plus:96

## 3. 成本模型（哪些是实测、哪些是假设）

- 实测：`wB97X-D4/def2-TZVPD/SMD Opt+AnFreq, 4 cores` 的 Opt+AnFreq 核时（core-hour）
- 按态实测中位数：M_plus=11.646(n=11), LiM_plus=9.775(n=11), LiM_2plus=11.375(n=12), M_tzvpd=6.805(n=12)
- 气相折算：×0.85（assumption: 移除 SMD 会增加 SCF 次数但去掉 CPCM 项；无气相实测）
- 单点：0.50 core-h/腿（assumption: 保守取 0.5 core-h/单点；method_audit 的实测单点均值是 0.068 core-h（更小分子/更小基组））

## 4. 集群与调度

- `login`：pengqihang@202.114.96.180
- `partition`：hpxg
- `orca`：$HOME/project/soft/orca (6.1.1, via env.sh)
- `xtb`：$HOME/project/soft/xtb (6.7.1)
- `crest`：absent
- `grp_tres_cpu`：16
- `cores_per_leg`：4
- `max_concurrent_legs`：4
- `sbatch_pattern`：--ntasks=4 --cpus-per-task=1 --time=12:00:00 (ORCA spawns its own mpirun)

## 5. 每腿 QC 合同

- **scf**：SCF 收敛（TightSCF SlowConv）；不收敛重试而非降级
- **geometry**：{'TolE_Eh': 2e-07, 'TolMaxG_Eh_per_Bohr': 3e-05, 'TolRMSG_Eh_per_Bohr': 8e-06, 'TolMaxD_Bohr': 0.0002, 'TolRMSD_Bohr': 0.0001}
- **geometry_rule**：五项数值全部满足才 PASS；缺项记 UNKNOWN，不接受 CONVERGED 关键字自证
- **frequency**：AnFreq 解析 Hessian，模式数 = 3N，虚频 0；否则按 §10 路由救援
- **thermochemistry**：qRRHO 统一实现+版本+哈希；每腿记录 E_SP / ZPE / 热修正 / G_single
- **spin**：记录 <S**2> 与多重度；自旋污染超阈值记 spin_contamination_flag
- **connectivity**：原子映射后的连接与 fragment 组成；断裂记 motif_switch/断裂产物
- **fragment_charge**：fragment 电荷/自旋分区；不合格记 not_evaluated，不拿它的能量算 EA
- **state_chain**：生成→筛选→提交→SCF→几何→频率→身份→成员QC，逐段统计，Slurm COMPLETED / ORCA 正常终止都不等于 accepted

## 6. 风险与需要 Lead 决定的事项

- **CREST 缺失**：集群 $HOME/project/soft 只有 orca 与 xtb，没有 crest；本地也没有
  - 需要决定：批准 (a) 在集群安装 CREST 3.x，或 (b) 沿用已登记的 RDKit ETKDG 多种子 + GFN2-xTB 优化采样协议（现有 48 个 accepted slot 就是这个协议产出的）
- **配额饱和**：提交时 hpxg 上已有 b742_opt 数组作业占用 pengqihang 的 16 CPU GrpTRES（pending 原因是 QOSMaxCpuPerUserLimit）
  - 需要决定：WP3 批次要么排在 b742 之后，要么与 b742 协调并发
- **阴离子在气相不束缚**：Week-4 的 r2SCAN-3c 审计给出 12/12 气相阴离子不束缚；生产级 P1v 必须先复算这个符号，P1a_red 默认不跑（Tier 3 门控）
  - 需要决定：接受「气相 adiabatic EA 记 None」作为结论
- **既有 SMD 腿的五项数值未入账本**：P2_ox 复用现有 M/M_plus 腿，但账本只有文字判定，没有 MaxG/RMSG/MaxD/RMSD 数值；WP0-B(t3) 修好三态 QC 前，严格数值验收仍是 UNKNOWN
  - 需要决定：是否在 WP3 批次里顺带把既有 48 腿的五项数值回填

## 7. 证据

- `status_audit`：outputs/physics_completion/production/wp3_status_audit_v1.json
- `contract_module`：src/electrolyte_ranking/wp3_production.py
- `tests`：tests/test_wp3_production.py
- `freeze_config`：config/production_method_freeze_v1.json

源文件 SHA256：

- `config/production_method_freeze_v1.json`：`b19488e4c4f4a4616ab12996e8a70b901c79a13f6e6b0c73ae0fa42e8000050d`
- `config/physics_completion_v1.yaml`：`778a18f378bc9574c21bb385c6800264fce538778dc55a0b08d015529ef77142`
- `data/metadata/core_set.csv`：`630b0ee8c09dc4141124e335181572bf27a63f297a8df95f9c774683a10cf91b`
- `outputs/physics_completion/cost/production_cost_ledger.csv`：`94cf07a19b1b411f0692509a72157296f2bd15e25f747126bdc4f04ce394c03f`

## 8. 哈希与复算

- 规范内容哈希（本文件里声明的 `manifest_hash`）：`4634b9e67338823ca0e596612b28295408159556204935267ec56ba046ecfb54`
- 规范哈希口径：sha256 over json.dumps(payload_without_manifest_hash, ensure_ascii=False, sort_keys=True) —— 与换行风格无关，可跨机器复算
- 字节哈希：文件字节 sha256；工作树换行与 git blob 换行可能不同（.gitattributes:* text=auto eol=lf）
- 字节哈希登记处：本文件内不能记录自身字节哈希（自指），因此字节哈希登记在 outputs/physics_completion/production/wp3_authorization_v1.json
- 写盘换行：builder 以 LF 写盘，令工作树字节 = git blob 字节，byte hash 可逐位核对
- 复算：`python scripts/production/wp3/build_wp3_manifest_v1.py --verify 重建后比对规范哈希，干净克隆可复算`

