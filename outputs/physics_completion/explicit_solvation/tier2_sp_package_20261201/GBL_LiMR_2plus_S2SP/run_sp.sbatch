#!/bin/bash
# GBL_LiMR_2plus_S2SP -- PREPARED, NOT SUBMITTED (awaiting Lead authorisation).
#SP
#SBATCH --job-name=wp6_GBL_LiMR_2plus_S2SP
#SBATCH --partition=hpxg
#SBATCH --nodes=1
#SBATCH --ntasks=4
#SBATCH --cpus-per-task=1
#SBATCH --time=04:00:00
#SBATCH --output=slurm-%j.out

set -u
module load openmpi/5.0
source $HOME/project/soft/orca/env.sh
cd "$SLURM_SUBMIT_DIR" || exit 4
$ORCA_DIR/orca job.inp > job.out 2>&1
RC=$?
OK=$(grep -c "ORCA TERMINATED NORMALLY" job.out || true)
E=$(grep "FINAL SINGLE POINT ENERGY" job.out | tail -1)
echo "exit=$RC normal_termination=$OK $E"
[ "$OK" -ge 1 ] || exit 5
