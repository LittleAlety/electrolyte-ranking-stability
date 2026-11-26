#!/bin/bash
#-------------------------------------------------------------------------------
# WP3 pilot wave A（授权分段：pilot 8 腿的前 4 条）
# ORCA 自己起 mpirun，所以给 4 个 task slot，而不是 1 task + 4 cpu。
# 每个 array task 只跑一条腿，便于用 sacct 逐腿取 Elapsed 做核时校准。
#-------------------------------------------------------------------------------
#SBATCH --job-name=wp3_pilot_a
#SBATCH -p hpxg
#SBATCH -N 1
#SBATCH --ntasks=4
#SBATCH --cpus-per-task=1
#SBATCH --time=12:00:00
#SBATCH --output=slurm-%A_%a.out

set -u
module load openmpi/5.0
source $HOME/project/soft/orca/env.sh

PKG_DIR="${SLURM_SUBMIT_DIR}"
IDX=${SLURM_ARRAY_TASK_ID}
JOB_DIR=$(sed -n "${IDX}p" "$PKG_DIR/wave_a_joblist.txt")
[ -z "$JOB_DIR" ] && { echo "no job for idx $IDX"; exit 3; }
WORK_DIR="$PKG_DIR/$JOB_DIR"
cd "$WORK_DIR" || exit 4
echo "task=$IDX dir=$JOB_DIR start=$(date -u +%FT%TZ)"
$ORCA_DIR/orca job.inp > job.out 2>&1
RC=$?
OK=$(grep -c "ORCA TERMINATED NORMALLY" job.out || true)
echo "task=$IDX dir=$JOB_DIR exit=$RC normal_termination=$OK end=$(date -u +%FT%TZ)"
[ "$OK" -ge 1 ] || exit 5
