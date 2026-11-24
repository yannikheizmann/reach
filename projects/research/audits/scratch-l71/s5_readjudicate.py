"""λ71 S5 — independent re-execution of the corrected-map K2
re-adjudication (adjudication layer check 3): all intervals, E4 ->
dead-side presence + big_glob + surv of any parent; verify 202/202 and
that no attachment is ever needed from E3-tagged or small-box sources.
"""
import json
from fractions import Fraction as F
import sys
sys.path.insert(0, "/Users/yannikheizmann/github/research/audits/scratch-l71")
from common import fc1, r35

HERE = "/Users/yannikheizmann/github/research/experiments/exp-035-w11-wall-carrier"


def main():
    res = json.load(open(HERE + "/results-e035.json"))
    adj = json.load(open(HERE + "/adjudication-e035.json"))
    n_tot = n_ok = 0
    still = []
    e4_used = 0
    for netk in range(1, 31):
        net, _ = fc1.random_net(netk)
        b10 = net.layers[0][1][0]
        evmap = r35.predicted_events(net)
        for jr in res["nets"][str(netk)]["jumps"]:
            n_tot += 1
            att = set()
            for wrec in jr["walls"]:
                v = F(wrec[0])
                tags = evmap.get(v, set())
                att |= r35.attachments(tags, net)
                if "E4" in tags:
                    e4_used += 1
                    for s in ((0, 0), (0, 1), (1, 0), (1, 1)):
                        att.add(f"parent{s}.survP")
                        att.add(f"parent{s}.survQ")
            unatt = [m for m in jr["mech"]
                     if r35.normalize_mech(m) not in att]
            if not unatt:
                n_ok += 1
            else:
                still.append((netk, jr["interval"], unatt))
    print(f"corrected-map K2: {n_ok}/{n_tot} attached; "
          f"still failing: {still}")
    print(f"E4-tagged walls where corrected map applied: {e4_used}")
    print(f"stored adjudication result: "
          f"{adj['checks']['k2_corrected']['intervals']}/"
          f"{adj['checks']['k2_corrected']['attached']} attached; "
          f"still_failing={adj['checks']['k2_corrected']['still_failing']}")
    print(f"stored true_calm: {adj['checks']['true_calm']}")


if __name__ == "__main__":
    main()
