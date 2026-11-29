#!/bin/bash
#-------------------------------------------------------------------------------
# WP6 Tier 1 -- AnFreq half of the split pair, DME_LiMR_plus (lead 2026-11-30).
# The Opt half already converged in the first attempt (job 4646363_3: HURRAY at
# 71 cycles, ~45 core-h, killed while building the Hessian). This job only needs
# the frequency at that converged geometry, so it copies ../job.xyz itself.
#
# qRRHO: the frozen production inputs contain NO qRRHO keyword -- it is the ORCA 6
# default thermochemistry method. Adding one would be an unknown keyword.
#-------------------------------------------------------------------------------
#SBATCH --job-name=wp6_anfreq
#SBATCH --partition=hpxg
#SBATCH --nodes=1
#SBATCH --ntasks=4
#SBATCH --cpus-per-task=1
#SBATCH --time=24:00:00
#SBATCH --output=slurm-%j.out

set -u
module load openmpi/5.0
source $HOME/project/soft/orca/env.sh

cd "$SLURM_SUBMIT_DIR" || exit 4

SRC=".."
if [ ! -f "$SRC/job.xyz" ]; then
    echo "FATAL: $SRC/job.xyz missing -- the Opt half has not converged, refusing to run"
    exit 6
fi

cp -f "$SRC/job.xyz" geom.xyz
cp -f "$SRC/job.gbw" job.gbw 2>/dev/null || echo "note: no job.gbw to copy (fresh SCF)"

echo "start=$(date -u +%FT%TZ) host=$(hostname) natoms=$(head -1 geom.xyz) ntasks=$SLURM_NTASKS"

$ORCA_DIR/orca job.inp > job.out 2>&1
RC=$?
OK=$(grep -c "ORCA TERMINATED NORMALLY" job.out || true)
VIB=$(grep -c "VIBRATIONAL FREQUENCIES" job.out || true)
echo "exit=$RC normal_termination=$OK vibrational_block=$VIB end=$(date -u +%FT%TZ)"
[ "$OK" -ge 1 ] || exit 5
