# OPEN RESEARCH 2.4 NEGATIVE RESULTS

- 日期：2026-12-18；基准 `e245f91`。
- 原则：负结果、未执行与限制全部保留；不删除、不改写历史门槛与冻结预测文本。

## 1. 历史负结果（全部保留）

- H701–H703 **FAIL**；OR-P6 **FAIL**；Gate1 **NOT_PASSED**；T6 **NOT_STARTED**；
  还原轴 **NOT_ESTABLISHED**；C2 **PROVISIONAL**；多体非加和 **NOT_IDENTIFIABLE**；
  OR-P5 **未确认**；`pool_limited`；2.1/2.2/2.3 冻结预测原样保留；
  Repo B design04/05 负结果保留。

## 2. 2.4 新增负结果/限制

1. **P2.2-1 FAIL**：匹配 SMD 空腔 + 静态点电荷的 HOMO 仍比真实 Li⁺ 低 2.96–5.63 eV
   （6/6 分子；2.3 WP2305）。空腔不是原因；点电荷不参与 SMD 反应场。
2. **Li 特异性 NOT_IDENTIFIABLE**：Li/Na/K 同几何同位置 dHOMO 极差仅 0.114/0.167 eV
   （DMC/DME）；显式第一壳层（WP2433）仍保留 3.386/3.757 eV 的共同势移。
   可极化嵌入/参与反应场的点电荷在 ORCA 6.1.1 中不可用（SAPT 不可用；PySCF/Psi4/OpenMM/ASE/CREST 未装）。
3. **AN/DME 水相阴离子**：2.2 的 "water" 输入缺 SMD(water)（审计发现）；2.4 用正确
   SMD(water)+STAB 重试后，AN/DME 的 SCF 收敛但 STAB 5/5 不稳定 → 无合法阴离子态；
   仅 DMC 稳定（EA +0.741 eV，复现 2.2）。还原轴仍 **NOT_ESTABLISHED**。
4. **DEC 合法极小点未建立**：r2SCAN-3c 从 −61.36 cm⁻¹ 鞍点两侧位移收敛到同一局部极小
   （0 虚频），但该结构在 wB97X-D4/def2-TZVPD SP 上比鞍点 **高 +0.0186 eV**；
   方法依赖的 PES；C2 仍 PROVISIONAL；DEC 仍 MISSING_STATE。
5. **C3 未执行**（WP2448）；**OR-P5 诊断未执行**（WP2454）；多体 A/B/AB 未做
   （WP2437/2438；NOT_IDENTIFIABLE）。
6. **跨基组 AO 重叠不可用**（job.gbw 未入库）；轨道匹配只做同基组能量+占据。
7. **26/239 GFN2 极化率缺失**（CORE239；ORCA SP/Opt 无缺失）；B3LYP 4/239 缺失。
8. **ORCA 点电荷/EField 限制**：`%scf EField` 可用；`%efield` 块无效；
   点电荷不进入 SMD 反应场；无 SAPT 可执行。
9. **P2.2-2 PASS 的边界**：DMC/DME 的 wB97X core/HOMO 比 1.11/1.13，但深芯参考仍是
   参考定义混合的代理；不是唯一物理势。
10. **冻结预测其余 12 条 NOT_TESTED**（P2.1A/B、P3.4、P4.1/2、P5.1、P6.1、P7.1、
    P2.2-3/4/5/6）；P2.4-1..6 为未来验证冻结，未在本轮检验。
11. **2.4 的 2 个失败 ORCA 作业**（AN/DME water anion）：保留在台账，不填数。
12. **不宣称**：统一 T5 理论、Li 特异机制、还原轴可信标签、多体非加和、C2 合法极小、
    OR-P5 确认、实验验证。
