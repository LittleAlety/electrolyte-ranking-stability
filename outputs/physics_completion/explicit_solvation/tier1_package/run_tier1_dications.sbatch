#!/bin/bash
#-------------------------------------------------------------------------------
# WP6 Tier 1 (t11) — 4 molecules x 2 states, authorised 8 legs / 165.16 core-h.
# ORCA starts its own mpirun, so allocate 4 task slots rather than 1 task + 4 cpus.
# One array task = one leg, so sacct gives a per-leg Elapsed for the cost calibration.
# Never preempts or cancels anything: it only queues.
#-------------------------------------------------------------------------------
#SBATCH --job-name=wp6_t1
#SBATCH --partition=hpxg
#SBATCH --nodes=1
#SBATCH --ntasks=4
#SBATCH --cpus-per-task=1
#SBATCH --array=2,4,6,8
#SBATCH --time=12:00:00
#SBATCH --output=slurm-%A_%a.out

set -u
module load openmpi/5.0
source $HOME/project/soft/orca/env.sh

PKG_DIR="${SLURM_SUBMIT_DIR}"
IDX=${SLURM_ARRAY_TASK_ID}
JOB_DIR=$(sed -n "${IDX}p" "$PKG_DIR/tier1_joblist.txt")
[ -z "$JOB_DIR" ] && { echo "no job for idx $IDX"; exit 3; }
WORK_DIR="$PKG_DIR/$JOB_DIR"
cd "$WORK_DIR" || exit 4
echo "task=$IDX dir=$JOB_DIR start=$(date -u +%FT%TZ)"
$ORCA_DIR/orca job.inp > job.out 2>&1
RC=$?
OK=$(grep -c "ORCA TERMINATED NORMALLY" job.out || true)
echo "task=$IDX dir=$JOB_DIR exit=$RC normal_termination=$OK end=$(date -u +%FT%TZ)"
[ "$OK" -ge 1 ] || exit 5
