#!/usr/bin/env python3
"""Reanalysis of STORED rows of the recursion runs. Starts no search and no campaign, imports nothing from RSI-X.
    python3 -I reanalysis.py EXPLORE_ARMS.json EXPLORE_RECURSION.json > reanalysis.json
EXPLORATORY: every question here was asked after the data existed. It can suggest what to test, not confirm anything."""
import json, math, random, statistics as S, sys
N01 = S.NormalDist(); FAM = ("PACK", "JOBS", "LINK"); RUNS = 324
def tcdf_tail(t, df, n=4000):          # P(T>t), Simpson on the density after x = tan(u)
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi); a, b = math.atan(t), math.pi / 2; h = (b - a) / n
    f = lambda u: 0.0 if math.cos(u) < 1e-12 else c * (1 + math.tan(u) ** 2 / df) ** (-(df + 1) / 2) / math.cos(u) ** 2
    return h / 3 * (f(a) + f(b) + 4 * sum(f(a + (2 * i + 1) * h) for i in range(n // 2)) + 2 * sum(f(a + 2 * i * h) for i in range(1, n // 2)))
def tq(df, level=.95):
    lo, hi = 0, 50
    for _ in range(50):
        m = (lo + hi) / 2; lo, hi = (m, hi) if tcdf_tail(m, df, 400) > (1 - level) / 2 else (lo, m)
    return hi
def ci(x, level=.95):
    m, sd = S.fmean(x), S.stdev(x); se = sd / math.sqrt(len(x)); h = tq(len(x) - 1, level) * se
    return {"n": len(x), "mean": round(m, 5), "low": round(m - h, 5), "high": round(m + h, 5), "sd": round(sd, 5), "p_two_sided": round(2 * tcdf_tail(abs(m) / se, len(x) - 1), 5)}
def holm(ps):
    out, worst = {}, 0
    for i, (k, p) in enumerate(sorted(ps.items(), key=lambda kv: kv[1])): worst = max(worst, min(1, p * (len(ps) - i))); out[k] = round(worst, 5)
    return out
def z_needed(attempt): return N01.inv_cdf(1 - .05 / (attempt * (attempt + 1)))

d = json.load(open(sys.argv[1])); L, G = range(d["lineages"]), d["generations"]; steps = {(r["arm"], r["lineage"]): r["steps"] for r in d["rows"]}
rows = {n: [r["quality"] for r in d["A"] if r["lineage"] == n] for n in L}
def val(n, key, base="original"): return S.fmean(q[key] - q[base] for q in rows[n])
def pol(arm, n, g): p = steps[arm, n][g]["policy"]; return p["id"] if p["generation"] else "original"
out = {"data": "explore-arms (16 lineages, 6 generations, 6 arms), exploratory"}

# 1. all available controls at once, corrected; "stop after generation 1" is derived from the stored policies (it used fewer searches, stated below)
last = [val(n, pol("recursive", n, G - 1)) for n in L]; ctl = {a: [val(n, pol(a, n, G - 1)) for n in L] for a in d["arms"] if a != "recursive"}
ctl["recursion stopped after generation 1 (derived, not compute-matched)"] = [val(n, pol("recursive", n, 0)) for n in L]; ctl["original"] = [0.0] * len(L)
for f in (2, 4): ctl[f"original x{f} compute per solve"] = [val(n, f"original x{f} compute") for n in L]
c = {k: ci([a - b for a, b in zip(last, v)]) for k, v in ctl.items()}; h = holm({k: v["p_two_sided"] for k, v in c.items()}); out["1_recursive_minus_control"] = {k: {**v, "p_holm": h[k]} for k, v in c.items()}

# 2. what learning is worth in compute: interpolate the original's gain in log2(compute) between x1, x2 and x4 per lineage; break-even counts the search that produced the policy
def factor(gain, x2, x4): return 2 ** (gain / x2) if gain <= x2 else 2 ** (1 + (gain - x2) / (x4 - x2))
mean = lambda i: tuple(S.fmean(v[j] for j in i) for v in (last, ctl["original x2 compute per solve"], ctl["original x4 compute per solve"]))
spent = [sum(s["searches"] for s in steps["recursive", n]) for n in L]; point = factor(*mean(list(L))); r = random.Random(42); boot = []; be = []
for _ in range(4000):
    i = [r.randrange(len(L)) for _ in L]; f = factor(*mean(i)); boot.append(f); be.append(S.fmean(spent[j] for j in i) / (f - 1))
q = lambda v, p: sorted(v)[int(p * len(v))]
out["2_worth_in_compute"] = {"equals_original_with_compute_times": round(point, 3), "ci95": [round(q(boot, .025), 3), round(q(boot, .975), 3)], "searches_spent_per_lineage_mean": round(S.fmean(spent)), "solves_needed_to_repay_learning": round(S.fmean(spent) / (point - 1)), "ci95_solves": [round(q(be, .025)), round(q(be, .975))], "note": "one search = 324 task runs; interpolation on a log2 compute scale is an assumption"}

# 3. why adoption stops: are later candidates worse, or does the exam miss good ones?
ex = []
for (arm, n), st in steps.items():
    prior = 0
    for s in st:
        e = s["exam"]
        if e: ex.append({"key": (n, s["generation"], s["candidate"], e["mean_diff"]), "arm": arm, "g": s["generation"], "prior": prior, "d": e["mean_diff"], "se": (e["mean_diff"] - e["lower_bound"]) / z_needed(e["attempt"]), "z": z_needed(e["attempt"]), "ok": s["adopted"], "attempt": e["attempt"]})
        else: ex.append({"key": (arm, n, s["generation"]), "arm": arm, "g": s["generation"], "prior": prior, "d": None, "ok": False})
        prior += s["adopted"]
def group(rs):
    e = [x for x in rs if x["d"] is not None]; o = {"generations": len(rs), "adopted": sum(x["ok"] for x in rs), "no_candidate": len(rs) - len(e), "exams": len(e)}
    if len(e) > 3:
        m, v, s2 = S.fmean(x["d"] for x in e), S.variance([x["d"] for x in e]), S.fmean(x["se"] ** 2 for x in e); t2 = max(0.0, v - s2)
        o |= {"exam_gain_mean": round(m, 5), "exam_noise_se": round(math.sqrt(s2), 5), "true_spread_sd": round(math.sqrt(t2), 5), "mean_z_required": round(S.fmean(x["z"] for x in e), 2)}
        # chance that the exam passes a candidate whose true gain is 0.005, at the noise and strictness it met
        o["chance_to_pass_if_true_gain_0.005"] = round(S.fmean(1 - N01.cdf(x["z"] - .005 / x["se"]) for x in e), 3); rej = [x for x in e if not x["ok"]]
        post = [(x["d"] * t2 + m * x["se"] ** 2) / (t2 + x["se"] ** 2) if t2 + x["se"] ** 2 else m for x in rej]
        o["refused_mean_exam_gain"] = round(S.fmean(x["d"] for x in rej), 5) if rej else None; o["refused_estimated_true_gain"] = round(S.fmean(post), 5) if rej else None
    return o
# only arms that start from the policy adopted last; arms of one lineage share their first candidates, which count once
use = list({x["key"]: x for x in ex if x["arm"] in ("recursive", "fixed", "scrambled")}.values())
out["3_by_generation"] = {g: group([x for x in use if x["g"] == g]) for g in range(1, G + 1)}
out["3_by_adoptions_so_far"] = {k: group([x for x in use if x["prior"] == k]) for k in range(4)}
out["3_by_arm"] = {a: group([x for x in ex if x["arm"] == a]) for a in d["arms"]}

# 4. do policies settle at the border of their settings, and do lineages find the same thing?
fin = {n: steps["recursive", n][-1]["policy"]["genes"] for n in L}; genes = list(fin[0]); out["4_settings"] = {"share_of_final_settings_at_0_or_1": round(S.fmean(v in (0.0, 1.0) for p in fin.values() for v in p.values()), 3), "between_lineage_sd_by_setting": {g: round(S.stdev(p[g] for p in fin.values()), 3) for g in genes}, "mean_by_setting": {g: round(S.fmean(p[g] for p in fin.values()), 3) for g in genes}}

# 5. the three runs of recursive minus fixed together (the third: commissioned auditor's fresh run, summary numbers from Scan 13)
d1 = json.load(open(sys.argv[2])); runs = [("explore-recursion", 10, .0040, .0001, .0080), ("explore-arms", 16, c["fixed"]["mean"], c["fixed"]["low"], c["fixed"]["high"]), ("Scan 13 fresh run", 16, -.0023, -.0057, .0012)]
w = []; 
for name, n, m, lo, hi in runs: w.append((m, ((hi - lo) / 2 / tq(n - 1)) ** 2))
W = sum(1 / v for _, v in w); m = sum(a / v for a, v in w) / W; Q = sum((a - m) ** 2 / v for a, v in w); t2 = max(0, (Q - 2) / (W - sum(1 / v ** 2 for _, v in w) / W)); W2 = sum(1 / (v + t2) for _, v in w); m2 = sum(a / (v + t2) for a, v in w) / W2
out["5_recursive_minus_fixed_three_runs"] = {"runs": runs, "fixed_effect": [round(x, 5) for x in (m, m - 1.96 / math.sqrt(W), m + 1.96 / math.sqrt(W))], "random_effects": [round(x, 5) for x in (m2, m2 - 1.96 / math.sqrt(W2), m2 + 1.96 / math.sqrt(W2))], "Q": round(Q, 2), "Q_p_df2": round(math.exp(-Q / 2), 3), "largest_gain_not_excluded": round(m2 + 1.96 / math.sqrt(W2), 5)}

# 6. second-order measure B (value of the improver that the policy finds) and lineages needed
B = {}
for x in d["B"]: B.setdefault((x["lineage"], x["policy"]), []).append(x["gain"])
b = lambda n, k: S.fmean(B[n, k]); sec = {"minus blind": [b(n, pol("recursive", n, G - 1)) - b(n, "blind") for n in L], "minus original": [b(n, pol("recursive", n, G - 1)) - b(n, "original") for n in L], "minus fixed": [b(n, pol("recursive", n, G - 1)) - b(n, pol("fixed", n, G - 1)) for n in L]}
def need(sd, eff, k, power=.8):       # lineages for a two-sided test at .05/k
    for n in range(4, 5000):
        if 1 - N01.cdf(tq(n - 1, 1 - .05 / k) - eff * math.sqrt(n) / sd) >= power: return n
def need_fast(sd, eff, k, power=.8): n = ((N01.inv_cdf(1 - .025 / k) + N01.inv_cdf(power)) * sd / eff) ** 2; return math.ceil(n) + 2
out["6_second_order"] = {k: ci(v) for k, v in sec.items()}
out["6_lineages_needed_80pct_two_controls"] = {k: {str(e): need_fast(S.stdev(v), e, 2) for e in (.0025, .005)} for k, v in sec.items() if k != "minus original"}
out["6_lineages_needed_if_sd_is_at_its_upper_95pct_limit"] = {k: {str(e): need_fast(S.stdev(v) * math.sqrt(15 / 6.262), e, 2) for e in (.0025, .005)} for k, v in sec.items() if k != "minus original"}

# 7. exam: chance of at least one false adoption in a lineage when no candidate is ever better (attempt counter restarts after each adoption)
r = random.Random(7)
zc = [None] + [z_needed(i) for i in range(1, 60)]
def fw(gens, sims=60000):
    bad = tot = 0
    for _ in range(sims):
        a, k = 1, 0
        for _ in range(gens):
            if r.gauss(0, 1) > zc[a]: k += 1; a = 1
            else: a += 1
        bad += k > 0; tot += k
    return {"at_least_one": round(bad / sims, 4), "mean_number": round(tot / sims, 4)}
out["7_false_adoptions_when_nothing_is_better"] = {g: fw(g) for g in (1, 6, 20, 50)}
print(json.dumps(out, indent=1))
