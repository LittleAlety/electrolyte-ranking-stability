# ORBITAL_RESPONSE_DECOMPOSITION — OPEN RESEARCH 2.3 (WP2307/2308/2314)

- 日期：2026-12-18
- 数据：2.2 100 个 ORCA 作业；2.3 ghost/高层级（进行中）
- 状态：WP2307 已做（参考定义）；WP2308/WP2314 设计 + 部分（轨道能、偶极）

## 1. WP2307 深芯参考可靠性

- 三个参考定义的数值差（water 行）：中位 69.2 eV、最大 210.2 eV（`wp2304_reference_audit.json`）。
  差异主要来自 Na 的深 1s/2s 与分子深轨道（核电荷不同 → 芯能级不同）。
- 因此：
  1. 对**同一种元素同一原子**（如 C1s/O1s）做参考可能更稳定；跨 Na/Li 时不能直接用深芯中位。
  2. 报告必须给“参考依赖范围”，不能给单一“真实 ΔV_common”。
  3. 对 Li/Na 体系，宜用**同原子芯能级**（如 O1s 或配位原子 1s）或**同 Hamiltonian
     总能量差**；而非跨金属混用。
- 深芯轨道局域性：需用轨道组成（莫利肯/洛温丁）确认；当前只按能量阈值取深芯，未做
  原子归属，属近似。后续 WP2308 需做轨道交叠/局域性归属。

## 2. WP2308 多轨道响应（设计）

- 目标：HOMO/SOMO/LUMO 及适当占据/未占据轨道，跨环境匹配用轨道重叠（交叠矩阵/SVD）
  而非编号。
- 需处理：近简并（LUMO 邻近）、轨道交换、σ/π 混合；采用子空间（如 HOMO-1..HOMO、
  LUMO..LUMO+2）的 canonical/overlap 对角化。
- 物理量：共同势移（各占据轨道平均）、轨道间距变化（HOMO−LUMO gap、semi-core gap）、
  轨道重排（交换/混合程度）。
- 设计输出：`outputs/physics_completion/open_research_2_3/wp2308_20261218/`
- 状态：本批未做；需从 .gbw 读出 MO 系数（可用 orca_2mkl / orca_2json 或 Python 解析）。

## 3. WP2314 电子密度/轨道重排（已可用）

- 2.2 的 `job.densities`/`job.gbw` 保留（不在 git 的 gbw/densities 被 .gitignore，磁盘上有）。
- 可提取：偶极矩（Magnitude Debye）、极化率（未在 2.2 默认输出）、电荷（Mulliken）、
  密度差分（需用 `orca_plot` 或 `orca_2mkl`/cube）。
- 2.2 数据已含每个对照的 dipole_D（`wp1_electrostatic_decomposition.csv`）。
- 设计：对 DMC/DME/AN 等 3 分子做密度差分（SMD water − gas）与偶极/电荷变化；
  作为“内部重排”的独立证据；本批未做，列入第二批。
- 注意：密度差分依赖基组/网格；只报告差分，不比较绝对密度。

## 4. 结论

- WP2307：核心参考数值依赖强（参考依赖范围已量化），共同势移分解应附带参考依赖；
  跨金属比较不能用同一深芯阈值。
- WP2308/2314：设计明确，尚未计算；列为第二批。
