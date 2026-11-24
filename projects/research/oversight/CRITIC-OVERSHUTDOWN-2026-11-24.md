# OVERSIGHT SHUTDOWN — 2026-11-24 (user-ordered, executed)

All machinery installed by the critic is now REMOVED:
- launchd agent `com.yannikheizmann.oversight-due`: unloaded + plist deleted (no more 2h alarms, no more session kicks, no more dashboard refreshes, no more self-healing caffeinate).
- caffeinate keep-awake: killed (verify: pmset assertions show no prevention held).
- Oversight goal: closed after this entry.

STILL RUNNING (user-ordered to let finish): the research agent's two
detached compute jobs (pid 92819, 22.5h and pid 54230, ~2.2h). NOTE:
the machine's AC power profile already has system sleep = 0
(pmset -c sleep 0), so on the charger with the lid open the Mac will
not auto-sleep even without caffeinate — his jobs continue safely.
Closing the laptop lid WILL sleep it (revert if needed).

The research agent's session is INDEPENDENT of the removed machinery;
the finalization notice stands (finish current rungs, compile the
final snapshot delta over knowledge/CHECKPOINT-2026-11-24.md, then
stop). The user reviews via knowledge/CHECKPOINT-2026-11-24.md (§9 =
open decisions).

## How to restore everything (if ever wanted)
- Alarm/keeper: recreate ~/Library/oversight-due.sh + plist
  (launchctl load ~/Library/LaunchAgents/com.yannikheizmann.oversight-due.plist),
  or simply `caffeinate -i -s` in a terminal while work runs.
- pmset: sleep-on-AC is already 0; revert at will with sudo pmset -c sleep <min>.
- Oversight docs remain in research/oversight/ (CRITIC-LOG, DASHBOARD,
  orders, user-idea memos) plus the lean worktree branch.
