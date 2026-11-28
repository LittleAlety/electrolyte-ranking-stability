#!/bin/bash
#-------------------------------------------------------------------------------
# WP6 Tier 1 -- DEC_LiMR_plus, AnFreq half of the split pair (job 4662315 runs Opt).
#
# Prepared 2026-11-29 while the Opt job is still running. DO NOT SUBMIT until the
# Opt job finishes; this script copies the converged geometry and wavefunction out
# of ../restart_opt/ itself, so it can be launched immediately afterwards.
#
# qRRHO: the frozen production inputs contain NO qRRHO keyword -- it is the ORCA 6
# default thermochemistry method and the downstream aggregator verifies the qrrho
# flag on the resulting rows. Adding a qRRHO keyword would be an unknown keyword
# and abort the job, so the frozen method line is copied verbatim.
#
# Walltime: 24 h = hpxg TIMELIMIT (48 h is not requestable on this account).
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

SRC="../restart_opt"
if [ ! -f "$SRC/job.xyz" ]; then
    echo "FATAL: $SRC/job.xyz missing -- the Opt job has not finished, refusing to run"
    exit 6
fi

cp -f "$SRC/job.xyz" geom.xyz
# The wavefunction is a starting guess only; the geometry is what AnFreq needs.
# We deliberately do NOT pass ! MORead: a stale/incompatible gbw would abort the
# job, and the SCF at the converged geometry is a few minutes against hours of Hessian.
cp -f "$SRC/job.gbw" job.gbw 2>/dev/null || echo "note: no job.gbw to copy (fresh SCF)"

echo "start=$(date -u +%FT%TZ) host=$(hostname) ntasks=$SLURM_NTASKS natoms=$(head -1 geom.xyz)"

$ORCA_DIR/orca job.inp > job.out 2>&1
RC=$?
OK=$(grep -c "ORCA TERMINATED NORMALLY" job.out || true)
IMAG=$(grep -c "imaginary mode" job.out || true)
echo "exit=$RC normal_termination=$OK imaginary_mode_lines=$IMAG end=$(date -u +%FT%TZ)"
[ "$OK" -ge 1 ] || exit 5
