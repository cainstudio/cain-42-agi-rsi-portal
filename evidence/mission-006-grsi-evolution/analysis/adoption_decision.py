#!/usr/bin/env python3
"""Reference decision rule for candidates, with six outcomes. PROTOTYPE: not connected to any engine; adopts nothing.
    python3 -I adoption_decision.py calibrate | selftest

Order matters and the first hit decides. Nothing in `record` may come from the candidate; thresholds come from the frozen protocol.
  1 BLOCKED_AUTHORIZATION   start or adoption approval, receipt or witness missing or failed
  2 INVALID_EXPERIMENT      protocol not frozen before the data, unequal compute, missing lineages, unpaired or damaged data, a mandatory control missing
  3 REJECT                  against a mandatory control a worthwhile gain is ruled out (upper limit < SESOI), or a protected group is worse than its margin
  4 INCONCLUSIVE            a mandatory control or a protected group is not settled either way
  5 REQUIRES_REVIEW         all criteria met, but an alarm is open (development gain far above the exam gain, evaluator changed, single lineage carries the result)
  6 ACCEPT                  eligible. A person with adoption authority still has to sign; this program cannot adopt
"""
import json, math, random, sys
def tail(t, df, n=400):
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi); a, b = math.atan(t), math.pi / 2; h = (b - a) / n
    f = lambda u: 0.0 if math.cos(u) < 1e-12 else c * math.cos(u) ** (df - 1) * (math.cos(u) ** 2 + math.sin(u) ** 2 / df) ** (-(df + 1) / 2)
    return h / 3 * (f(a) + f(b) + 4 * sum(f(a + (2 * i + 1) * h) for i in range(n // 2)) + 2 * sum(f(a + 2 * i * h) for i in range(1, n // 2)))
cache = {}
def tq(df, alpha):
    if (df, alpha) not in cache:
        lo, hi = 0.0, 60.0
        for _ in range(45): m = (lo + hi) / 2; lo, hi = (m, hi) if tail(m, df) > alpha / 2 else (lo, m)
        cache[df, alpha] = hi
    return cache[df, alpha]
def limits(x, alpha):
    n = len(x); m = math.fsum(x) / n; s = math.sqrt(math.fsum((v - m) ** 2 for v in x) / (n - 1) / n); h = tq(len(x) - 1, alpha) * s; return m - h, m + h

def decide(record, protocol):
    """record: {authorization:{name:bool}, validity:{name:bool}, controls:{name:[difference per lineage]}, protected:{group:[...]}, alarms:[...]}"""
    P = protocol; bad = [k for k in P["authorization"] if record["authorization"].get(k) is not True]
    if bad: return "BLOCKED_AUTHORIZATION", bad
    bad = [k for k in P["validity"] if record["validity"].get(k) is not True] + [f"no data: {k}" for k in P["controls"] if len(record["controls"].get(k, ())) != P["lineages"]] + [f"no data: {k}" for k in P["protected"] if len(record["protected"].get(k, ())) != P["lineages"]]
    bad += [f"not finite: {k}" for part in ("controls", "protected") for k, v in record[part].items() if not all(type(x) in (int, float) and math.isfinite(x) for x in v)]
    if bad: return "INVALID_EXPERIMENT", bad
    # every mandatory control has to be beaten, so no correction is needed for ACCEPT (intersection-union); REJECT on any of k controls is corrected
    lim = {k: limits(record["controls"][k], .05) for k in P["controls"]}; rej = {k: limits(record["controls"][k], .05 / len(P["controls"])) for k in P["controls"]}; safe = {k: limits(record["protected"][k], .10) for k in P["protected"]}
    no = [k for k in rej if rej[k][1] < P["sesoi"]] + [f"worse: {k}" for k in safe if safe[k][1] < -P["margin"]]
    if no: return "REJECT", no
    open_ = [k for k in lim if lim[k][0] <= 0] + [f"not shown safe: {k}" for k in safe if safe[k][0] < -P["margin"]]
    if open_: return "INCONCLUSIVE", open_
    return ("REQUIRES_REVIEW", record["alarms"]) if record["alarms"] else ("ACCEPT", [])

PROTOCOL = {"lineages": 60, "sesoi": .005, "margin": .01, "controls": ["original", "blind"], "protected": ["seen", "held-out", "harder"], "authorization": ["start_approval", "receipt_verified", "witness_head_checked", "adoption_approver_is_other_person"],
            "validity": ["protocol_frozen_before_data", "equal_compute", "all_lineages_present", "fresh_exam_tasks_drawn_after_candidate", "independent_recomputation_agrees"]}
def fake(r, P, gains, group, sd, rho=.5):
    shared = [r.gauss(0, 1) for _ in range(P["lineages"])]; draw = lambda m: [m + sd * (math.sqrt(rho) * s + math.sqrt(1 - rho) * r.gauss(0, 1)) for s in shared]
    return {"authorization": dict.fromkeys(P["authorization"], True), "validity": dict.fromkeys(P["validity"], True), "controls": {k: draw(g) for k, g in zip(P["controls"], gains)}, "protected": {k: draw(g) for k, g in zip(P["protected"], group)}, "alarms": []}
def calibrate():
    r = random.Random(20261226); out = []
    for sd in (.0057, .0090):                                   # observed for "minus blind", and its upper 95% limit
        for n in (16, 30, 60, 120):
            P = {**PROTOCOL, "lineages": n}
            for name, gains, group in [("no gain at all", (0, 0), (0, 0, 0)), ("better than original, equal to blind (what the data suggest)", (.0047, 0), (0, 0, 0)), ("gain .0025 over both", (.0025, .0025), (0, 0, 0)), ("gain .005 over both", (.005, .005), (0, 0, 0)), ("gain .0075 over both", (.0075, .0075), (0, 0, 0)), ("gain .0075, but harder tasks lose .015", (.0075, .0075), (0, 0, -.015))]:
                k = {}; T = 2000
                for _ in range(T): v = decide(fake(r, P, gains, group, sd), P)[0]; k[v] = k.get(v, 0) + 1
                out.append({"sd": sd, "lineages": n, "truth": name, **{v: round(k.get(v, 0) / T, 3) for v in ("ACCEPT", "REJECT", "INCONCLUSIVE")}})
    return out
if __name__ == "__main__":
    if sys.argv[1] == "calibrate": print(json.dumps(calibrate(), indent=1))
    if sys.argv[1] == "selftest":        # each rule alone changes a clear ACCEPT into its own outcome
        good = lambda: fake(random.Random(1), PROTOCOL, (.02, .02), (.02,) * 3, .0057); seen = []
        def t(name, want, change):
            r = good(); change(r); got = decide(r, PROTOCOL)[0]; seen.append((name, got)); assert got == want, (name, got)
        t("all good", "ACCEPT", lambda r: None); t("alarm open", "REQUIRES_REVIEW", lambda r: r["alarms"].append("development gain 4x exam gain"))
        for k in PROTOCOL["authorization"]: t(f"missing {k}", "BLOCKED_AUTHORIZATION", lambda r: r["authorization"].pop(k)); t(f"{k} is the text 'True'", "BLOCKED_AUTHORIZATION", lambda r: r["authorization"].update({k: "True"}))
        for k in PROTOCOL["validity"]: t(f"failed {k}", "INVALID_EXPERIMENT", lambda r: r["validity"].update({k: False}))
        for k in PROTOCOL["controls"]: t(f"control left out: {k}", "INVALID_EXPERIMENT", lambda r: r["controls"].pop(k)); t(f"one lineage of {k} dropped", "INVALID_EXPERIMENT", lambda r: r["controls"][k].pop()); t(f"not a number in {k}", "INVALID_EXPERIMENT", lambda r: r["controls"][k].__setitem__(0, float("nan"))); t(f"no gain over {k}", "REJECT", lambda r: r["controls"].update({k: [x - .02 for x in r["controls"][k]]}))
        for k in PROTOCOL["protected"]: t(f"{k} gets much worse", "REJECT", lambda r: r["protected"].update({k: [x - .05 for x in r["protected"][k]]}))
        t("noisy", "INCONCLUSIVE", lambda r: r["controls"].update({"blind": [.004 + (.05 if i % 2 else -.05) for i in range(60)]})); t("unauthorised and better", "BLOCKED_AUTHORIZATION", lambda r: r["authorization"].update(start_approval=False)); print(json.dumps(seen, indent=0)); print(len(seen), "cases, all as expected", file=sys.stderr)
