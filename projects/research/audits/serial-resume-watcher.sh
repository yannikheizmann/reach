#!/bin/zsh
# serial-resume watcher — user policy 2026-11-20: "resume, keep them
# going, just not all at the same time". One compute process at a
# time, in queue order: K5 (78555) -> λ73 replay (85983) -> exp-038
# (75334). This watcher sleeps (negligible CPU) and SIGCONTs the next
# process only after the current one exits.
LOG=/Users/yannikheizmann/github/research/audits/serial-resume.log
echo "$(date) watcher start: K5 78555 running; queue = [85983, 75334]" >> $LOG
while kill -0 78555 2>/dev/null; do sleep 30; done
echo "$(date) K5 done; resuming lambda73 replay 85983" >> $LOG
kill -CONT 85983
while kill -0 85983 2>/dev/null; do sleep 30; done
echo "$(date) lambda73 replay done; resuming exp-038 75334" >> $LOG
kill -CONT 75334
while kill -0 75334 2>/dev/null; do sleep 30; done
echo "$(date) exp-038 done; queue drained" >> $LOG
