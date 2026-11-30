#!/bin/bash
#SBATCH --job-name=t31_env_smoke
#SBATCH --partition=hpxg
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --time=00:02:00
#SBATCH --output=t31_env_smoke.out

# t31 feasibility smoke test: environment probe only (no chemistry, no production input).
# Cost ceiling: 1 CPU x 2 min = 0.033 core-h (expected ~0.02).
set -uo pipefail
echo "START_UTC $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "SLURM_JOB_ID=${SLURM_JOB_ID:-missing}"
echo "HOST $(hostname)"; echo "NPROC $(nproc)"
if module load openmpi/5.0 >/dev/null 2>&1; then echo "OPENMPI_MODULE=ok"; else echo "OPENMPI_MODULE=FAIL"; fi
source "$HOME/project/soft/orca/env.sh"
source "$HOME/project/soft/xtb/env.sh"
printf 'ORCA_BIN=%s\n' "$(command -v orca || echo missing)"
printf 'XTB_BIN=%s\n' "$(command -v xtb || echo missing)"
xtb --version 2>&1 | grep -m1 "xtb version"
( cd "$HOME/project/soft/orca" && ./orca -v 2>&1 | grep -m1 "Program Version" )
echo "SCRATCH=$SCRATCH"
echo "WORKDIR_OK=$(cd "$HOME/project/jobs" && pwd)"
echo "SMOKE_OK"
echo "END_UTC $(date -u +%Y-%m-%dT%H:%M:%SZ)"
