# -*- coding: utf-8 -*-
"""构建 c030 AnFreq 的有界恢复包：唯一改动 = %pal nprocs 4 -> 2。

依据（用户指示：先诊断再改一个设置）：
  · 崩溃件 job.out 显示 process rank 1 段错误（signal 11），rank 0 未报；
  · 调用栈：orca_scfresp_mpi -> SHARK_Solve_CPSCF_Equations -> TLinEq_Solver::Solve
    -> SHARK_DIIS::BuildSigmaVectors -> SHARK_DRIVER_RPA_Sigma -> CISDoLRCPCM
    即崩溃在 LR-CPCM 的 CP-SCF 线性求解；ORCA 启动信息显示
    "Shared memory : Shared parallel matrices"，跨 rank 共享；
  · 减少 rank 不改变 SCF/CP-SCF 的数值结果（确定性），因此不是放宽阈值，
    也不是换方法；它只改并行方式。

不改的项（逐条核对，一个都不动）：
  · 泛函 wB97X-D4、基组 def2-TZVPD、溶剂 SMD(acetonitrile)、TightSCF、SlowConv
  · %freq Temp 298.15、%maxcore 2000
  · 几何：沿用已冻结的 job.xyz（37 原子 C10H22O5），**不重算 Opt**
"""
import hashlib
import io
import os
import shutil

WS = r"E:/Claude Code/电解液溶剂-HB"
OUT = os.path.join(WS, "电解液溶剂HB-Code/work/evidence18_strict_closure_20261116_codex")
FROZEN = os.path.join(WS, "work/tegdme_c030_opt_20261123")
PKG = os.path.join(WS, "_staging/tegdme_c030_freq_np2_20261123")

if os.path.isdir(PKG):
    shutil.rmtree(PKG)
os.makedirs(os.path.join(PKG, "TEGDME_M"), exist_ok=True)

# 1) 几何：直接取已冻结件
src = os.path.join(FROZEN, "job.xyz")
g = io.open(src, encoding="utf-8").read().replace("\r\n", "\n")
if not g.endswith("\n"):
    g += "\n"
io.open(os.path.join(PKG, "TEGDME_M/geom.xyz"), "w", encoding="utf-8", newline="").write(g)
n = int(g.splitlines()[0].split()[0])

# 2) 输入：唯一改动是把 nprocs 4 -> 2
inp = """! wB97X-D4 def2-TZVPD AnFreq SMD(acetonitrile) TightSCF SlowConv
%maxcore 2000
%pal nprocs 2 end
%scf MaxIter 300 end
%freq Temp 298.15 end
* xyzfile 0 1 geom.xyz
"""
io.open(os.path.join(PKG, "TEGDME_M/job.inp"), "w", encoding="utf-8", newline="").write(inp)

# 3) sbatch：ntasks 也相应为 2，其余退出契约照旧
batch = r"""#!/bin/bash
#SBATCH --job-name=tegdme_c030_f_np2
#SBATCH --time=24:00:00
#SBATCH --partition=hpxg
#SBATCH --nodes=1
#SBATCH --ntasks=2
#SBATCH --cpus-per-task=1
#SBATCH --no-requeue
#SBATCH --mem=10000M
#SBATCH --output=slurm-%j.out
#
# c030 AnFreq 有界恢复（第 2 次尝试，有新诊断依据）。
# 唯一改动：nprocs 4 -> 2（针对崩溃发生在 rank 1 + 跨 rank 共享矩阵）。
# 不重算 Opt；几何用已冻结的 job.xyz。协议其余部分逐字不变。
# 退出码：0=正常且有频率 / 6=数值或缺失 / 7=ORCA 异常
set -euo pipefail
cd "${SLURM_SUBMIT_DIR}"
sha256sum -c INPUTS.sha256
test "${SLURM_NTASKS}" = 2
module load openmpi/5.0
source "$HOME/project/soft/orca/env.sh"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
base="$PWD"
mkdir -p "$base/freq_np2_${SLURM_JOB_ID}/TEGDME_M"
cp "$base/TEGDME_M/geom.xyz" "$base/TEGDME_M/job.inp" "$base/freq_np2_${SLURM_JOB_ID}/TEGDME_M/"
cd "$base/freq_np2_${SLURM_JOB_ID}/TEGDME_M"
mkdir mpi_tmp
export TMPDIR="$PWD/mpi_tmp"
export PRTE_MCA_prte_tmpdir_base="$TMPDIR" PMIX_MCA_pmix_tmpdir_base="$TMPDIR"
ORCA_RC=""
set +e
"$ORCA_DIR/orca" job.inp > job.out 2>&1
ORCA_RC=$?
set -e
NEG=""
NFREQ=$(grep -cE '^[[:space:]]*[0-9]+:[[:space:]]+-?[0-9]+\.[0-9]+[[:space:]]+cm' job.out || true)
NSEG=$(grep -c 'ORCA TERMINATED NORMALLY' job.out || true)
{
  echo "stage=$([ "$ORCA_RC" -eq 0 ] && echo ran || echo orca_failed)"
  echo "state=TEGDME_M"; echo "conformer=c030"; echo "segment=anfreq_only"
  echo "attempt=2"; echo "change=nprocs 4->2"
  echo "job_id=${SLURM_JOB_ID:-NA}"; echo "orca_rc=$ORCA_RC"
  echo "n_freq_rows=$NFREQ"; echo "terminated_normally=$NSEG"
  echo "utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)"; echo "workdir=$PWD"
} > failure_ledger.txt || true
if [ "$ORCA_RC" -ne 0 ]; then exit 7; fi
[ "$NSEG" -ge 1 ] || exit 6
grep -q 'VIBRATIONAL FREQUENCIES' job.out || exit 6
echo "TEGDME_C030_NP2_OK freq_rows=$NFREQ"
exit 0
"""
io.open(os.path.join(PKG, "TEGDME_M/batch.sbatch"), "w", encoding="utf-8", newline="\n").write(batch)

files = ["TEGDME_M/geom.xyz", "TEGDME_M/job.inp", "TEGDME_M/batch.sbatch"]
lines = []
for f in files:
    h = hashlib.sha256(open(os.path.join(PKG, f), "rb").read()).hexdigest()
    lines.append("%s  %s" % (h, f))
io.open(os.path.join(PKG, "INPUTS.sha256"), "w", encoding="utf-8", newline="").write("\n".join(lines) + "\n")

print("pkg:", PKG)
print("geom atoms:", n, "(期望 37)")
print("唯一改动: %pal nprocs 4 -> 2 ; %SBATCH ntasks 4 -> 2")
for f in files:
    b = open(os.path.join(PKG, f), "rb").read()
    print("  %-24s %6d B  LF_end=%s" % (f, len(b), b.endswith(b"\n")))
