#!/bin/bash
#-------------------------------------------------------------------------------
# WP6 Tier 1 -- AnFreq half, when the Opt half ran in ../opt/
# (lead 2026-11-28 split authorisation; legs whose Opt already reached HURRAY).
#
# qRRHO: the frozen production inputs carry NO qRRHO keyword -- ORCA 6 uses qRRHO
# as the default thermochemistry method and the aggregator verifies the flag.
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

SRC="../opt"
if [ ! -f "$SRC/job.xyz" ]; then
    echo "FATAL: $SRC/job.xyz missing -- the Opt half has not converged, refusing to run"
    exit 6
fi
HUR=$(grep -c HURRAY "$SRC/job.out" 2>/dev/null || true)
if [ "${HUR:-0}" -lt 1 ]; then
    echo "FATAL: the Opt log has no HURRAY (count=${HUR:-0}) -- not a converged geometry"
    exit 7
fi

cp -f "$SRC/job.xyz" geom.xyz
cp -f "$SRC/job.gbw" job.gbw 2>/dev/null || echo "note: no job.gbw to copy (fresh SCF)"

echo "start=$(date -u +%FT%TZ) host=$(hostname) natoms=$(head -1 geom.xyz) hurray_in_opt=$HUR"

$ORCA_DIR/orca job.inp > job.out 2>&1
RC=$?
OK=$(grep -c "ORCA TERMINATED NORMALLY" job.out || true)
VIB=$(grep -c "VIBRATIONAL FREQUENCIES" job.out || true)
IMAG=$(grep -c "imaginary" job.out || true)
echo "exit=$RC normal_termination=$OK vibrational_block=$VIB imaginary_lines=$IMAG end=$(date -u +%FT%TZ)"
[ "$OK" -ge 1 ] || exit 5
