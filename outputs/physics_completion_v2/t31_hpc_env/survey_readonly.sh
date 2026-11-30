#!/bin/bash
# t31: WHU-HPC read-only environment survey (run on the login node via ssh "bash -s")
# No writes to the cluster, no scheduler submissions.
echo "##### identity"; date; hostname; whoami
echo "##### sinfo summary"; sinfo -s 2>&1 | head -20
echo "##### partitions"; sinfo -o "%20P %10a %12l %6D %6t" 2>&1 | head -20
echo "##### queue (mine)"; squeue -u pengqihang 2>&1 | head -20
echo "##### queue pressure"; echo "cluster: $(squeue -h | wc -l)  hpxg: $(squeue -h -p hpxg | wc -l)"
echo "##### account limits"; sacctmgr -n show assoc user=pengqihang format=Account,Partition,QOS,MaxJobs,MaxSubmit,GrpTRES,GrpTRESMins 2>&1 | head -4
echo "##### qos limits"; sacctmgr -n show qos free,normal format=Name,MaxJobsPU,MaxSubmitPU,MaxTRESPU%24,MaxWall 2>&1 | head -6
echo "##### partition hpxg"; scontrol show partition hpxg 2>&1 | grep -E "PartitionName|MaxTime|TotalCPUs|TotalNodes|DefMemPerCPU|QoS|TRES" | head -8
echo "##### node hardware"; scontrol show node n0334 2>&1 | grep -E "CPUTot|RealMemory" | head -3
echo "##### scheduler version"; sbatch --version 2>&1
echo "##### modules"; module list 2>&1 | head -6; module avail 2>&1 | grep -iE "orca|xtb|openmpi" | head -4
echo "##### openmpi/5.0"; (module load openmpi/5.0 >/dev/null 2>&1 && echo "openmpi/5.0 OK") || echo "openmpi/5.0 FAIL"
echo "##### software"; ls -1 ~/project/soft 2>&1 | head -8
echo "##### orca"; cd ~/project/soft/orca && ./orca -v 2>&1 | grep -m1 "Program Version"
echo "##### xtb"; ~/project/soft/xtb/bin/xtb --version 2>&1 | grep -m1 "xtb version"
echo "##### storage"; df -h ~ 2>&1 | head -3; ls -d ~/scratch 2>&1
echo "##### billing examples (CPUTimeRAW = AllocCPUS x Elapsed)"; sacct -u pengqihang -S now-3days --format=JobID%14,JobName%16,State%10,Elapsed,AllocCPUS,CPUTimeRAW -X 2>&1 | grep -E "COMPLETED|FAILED" | head -8
