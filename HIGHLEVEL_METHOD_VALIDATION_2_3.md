# HIGH-LEVEL METHOD VALIDATION — OPEN RESEARCH 2.3 (WP2309)

- 日期：2026-12-18
- 方法：wB97X-D4/def2-TZVPD TightSCF，gas 与 SMD(water)，冻结几何（2.2 的 neutral/Li_frozen 几何）
- 分子：DMC、DME（2 个；8 个新 ORCA 作业，全部正常结束、SCF 收敛）
- 脚本：`wp2309_highlevel_audit.py`（已加入 registry 的 `build_open_research_2_3_highlevel.py` 对应逻辑）
- 输出：`outputs/physics_completion/open_research_2_3/wp2309_20261218/`
- 原始：`work/or_2_3/wp2309/`

## 结果（gas→water）

| 分子 | 对照 | ΔHOMO (eV) | ΔCore_median | ΔInternal |
|---|---|---:|---:|---:|
| DMC | neutral | −0.291 | −0.319 | +0.028 |
| DMC | Li⁺ frozen | **+3.842** | **+4.250** | **−0.409** |
| DME | neutral | −0.117 | +0.135 | −0.251 |
| DME | Li⁺ frozen | **+3.749** | **+4.247** | **−0.499** |

## 与 r2SCAN-3c 对比（Li⁺ frozen）

| 分子 | r2SCAN dHOMO | wB97X dHOMO | r2SCAN dCore | wB97X dCore | r2SCAN dInt | wB97X dInt |
|---|---:|---:|---:|---:|---:|---:|
| DMC | 3.838 | 3.842 | 4.222 | 4.250 | −0.384 | −0.409 |
| DME | 3.739 | 3.749 | 4.236 | 4.247 | −0.497 | −0.499 |

- **结论**：共同势移主导（dCore~4.2–4.25 eV；dInternal −0.4…−0.5 eV）在 r2SCAN-3c 与
  wB97X-D4/def2-TZVPD 两种方法下都成立，量级几乎相同（差 <0.03 eV）。
  → 2.2 的“共同势移主导”不是 r2SCAN-3c 的方法伪影（至少对 DMC/DME、冻结几何、gas/water）。
- 局限：2 分子；仅冻结几何；仅 gas/water；未做 wB97X 的 Na/点电荷/阴离子；未做 opt 几何；
  绝对轨道能两方法不同（不比较绝对值，只比较差）。
