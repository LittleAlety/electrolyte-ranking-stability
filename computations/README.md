# computations

所有计算结果的分类根目录。每次计算一个批次文件夹。旧位置：outputs/physics_completion/。详见 ../00_START_HERE.md

## 约定
- 每次计算 / 每个进行中的部分 = 一个**批次子文件夹**。
- 每个批次写 `BATCH.md`：方法、基组、溶剂、腿清单与状态、HPC 包名与 job id、结论。
- 原始 ORCA 文件（job.log / job.xyz）在 `work/<包名>/`，不复制到此处，只记路径。
