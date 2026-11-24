#!/bin/zsh
# serial-resume watcher v2 — SERVER-RESTART RECOVERY (2026-11-20
# ~16:08). The restart killed the queue (lambda73 replay 85983,
# exp-038b 75334) and watcher v1 (91210). This watcher serializes
# the restarted queue per the user's one-job-at-a-time policy:
#   1. the lambda73 REPLAY-RESUME driver (relaunched fresh; resumes
#      from certcheck-results.json — 25 nets verified, remaining:
#      net 4 + continuations 1, 25). NEVER a subagent relaunch.
#   2. exp-038b relaunched FRESH (its in-memory state died with
#      75334; the registered executor dumps results only at the
#      end, so it restarts cleanly from scratch; the stopped
#      epoch's partial transcript run-output-b.txt is preserved).
# Usage: nohup ./serial-resume-watcher2.sh <resume_pid> &
LOG=/Users/yannikheizmann/github/research/audits/serial-resume.log
L73=$1
if [ -z "$L73" ]; then echo "usage: $0 <lambda73_resume_pid>"; exit 2; fi
echo "$(date) watcher v2 start (post-restart): lambda73-resume $L73 running; queue = [exp-038b(fresh)]" >> $LOG
while kill -0 $L73 2>/dev/null; do sleep 30; done
echo "$(date) lambda73 resume done; LAUNCHING exp-038b fresh (nice 20)" >> $LOG
cd /Users/yannikheizmann/github/research/experiments/exp-038-dualpair-forms-census
nice -n 20 python3 run_exp038b.py >> run-output-b2.txt 2>&1 &
E38=$!
echo "$(date) exp-038b relaunched as $E38" >> $LOG
while kill -0 $E38 2>/dev/null; do sleep 30; done
echo "$(date) exp-038b done; queue drained" >> $LOG
