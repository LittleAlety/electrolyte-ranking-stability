#!/bin/bash
#-------------------------------------------------------------------------------
# WP6 Tier 1 -- Opt-only half of the split pair (lead authorised 2026-11-30).
# Runs whatever job.inp/geom.xyz sit in the submission directory; one leg per dir.
# Walltime 24 h = hpxg TIMELIMIT. 4 tasks because ORCA starts its own mpirun.
#-------------------------------------------------------------------------------
#SBATCH --job-name=wp6_opt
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
[ -f geom.xyz ] || { echo "FATAL: geom.xyz missing"; exit 6; }

echo "start=$(date -u +%FT%TZ) host=$(hostname) natoms=$(head -1 geom.xyz) ntasks=$SLURM_NTASKS"

$ORCA_DIR/orca job.inp > job.out 2>&1
RC=$?
OK=$(grep -c "ORCA TERMINATED NORMALLY" job.out || true)
HUR=$(grep -c HURRAY job.out || true)
CYC=$(grep -c "GEOMETRY OPTIMIZATION CYCLE" job.out || true)
echo "exit=$RC normal_termination=$OK hurray=$HUR cycles=$CYC end=$(date -u +%FT%TZ)"
[ "$OK" -ge 1 ] || exit 5
