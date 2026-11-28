#!/bin/bash
#-------------------------------------------------------------------------------
# WP6 Tier 1 single-leg Opt validation -- DEC_LiMR_plus, restarted from the last
# geometry of the 12 h TIMEOUT leg (4646363_1).
#
# Lead authorisation 2026-11-28: Opt/AnFreq split, no core-hour cap, single-leg
# validation before releasing the remaining legs.
#
# DEVIATION on record: the authorisation asked for 48 h walltime, but hpxg has
# TIMELIMIT=1-00:00:00 (24 h) and this account holds an association for hpxg
# only, so 24 h is the platform maximum that can be requested here.
#-------------------------------------------------------------------------------
#SBATCH --job-name=wp6_optval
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
echo "start=$(date -u +%FT%TZ) host=$(hostname) ntasks=$SLURM_NTASKS"

$ORCA_DIR/orca job.inp > job.out 2>&1
RC=$?
OK=$(grep -c "ORCA TERMINATED NORMALLY" job.out || true)
HUR=$(grep -c HURRAY job.out || true)
WRITTEN=$(grep -c "job.opt" job.out || true)
echo "exit=$RC normal_termination=$OK hurray=$HUR opt_file_mentioned=$WRITTEN end=$(date -u +%FT%TZ)"
[ "$OK" -ge 1 ] || exit 5
