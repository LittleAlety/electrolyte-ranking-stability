# ELECTRON_BINDING_DIAGNOSTICS — OPEN RESEARCH 2.3 (WP2324/2325)

- 日期：2026-12-18
- 状态：**还原轴仍 NOT_ESTABLISHED**；2.2 小诊断 + 2.3 审计/设计。

## 1. 已有 2.2 小诊断（3 分子，wB97X-D4/ma-def2-TZVPP，STAB）

| 分子 | 介质 | EA (eV) | ΔEA | STAB |
|---|---|---:|---|---|
| DMC | gas | −0.507 | | stable |
| DMC | water | **+0.741** | 环境稳定化 | stable |
| AN | gas | −0.302 | | stable |
| AN | water | — | SCF 失败 | — |
| DME | gas | −0.761 | | stable |
| DME | water | — | SCF 失败 | — |

- gas EA<0 表示垂直电子附着不利（非束缚）；STAB stable 表示该阴离子波函数稳定
  （不是热力学稳定）；SMD water 使 DMC EA 转正（环境稳定化），但 AN/DME 的 water 失败。
- 这说明：**弥散基组 + STAB 不改变 gas 非束缚**；环境可稳定阴离子。
- 2.2 的 WP2C 结论（弥散/STAB 缺失）现在部分补上（3 分子）；但**绝热 EA、显式溶剂 EA、
  自旋/电荷局域化、解离**仍未做。还原轴仍 NOT established。

## 2. 2.3 计划（WP2325 - AN/DME 重试）

- AN/DME water 失败；有限重试：
  1. SlowConv + MaxIter 300（已试，仍失败）；
  2. 从更稳定的初猜（如 neutral 收敛轨道）/不同 SCF 算法/PBE0 预收敛；
  3. 不同弥散基组/CPCM 参数；
  4. 显式第一壳层水。
- 每个失败体系最多 2–3 条诊断性重试；不再无限重复。
- 即使正常结束也要验证电子态合法性（STAB/自旋/密度/是否解离）。

## 3. 方法局限

- 普通有限基组 DFT 对非束缚态/共振态有限；必要时需适当电子附着/共振态方法（未做）。
- 弥散基组是必要条件但非充分；EA 对基组/泛函敏感。
- 结论只在 3 分子 + wB97X-D4/ma-def2-TZVPP + gas/SMD water。不外推。
