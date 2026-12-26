#!/usr/bin/env python3
"""Attacks on the start boundary, each in a throwaway clone, each computing at most ONE task run. No campaign, no real key, nothing written to a repository.
    python3 redteam.py WORKDIR LOCAL_REPOSITORY > redteam_results.json        (LOCAL_REPOSITORY has all commits named below)"""
import hashlib, json, os, shutil, subprocess, sys
from pathlib import Path
W, SRC = Path(sys.argv[1]), sys.argv[2]
C = {"main": "e81a2d2f53867fc1fff9a39672ea4ac438a16022", "pr11": "e09e37a9b740ae3b022be6a1ceb12c51021e6aed", "pr12": "76a20dd52dc4d89fa5c7df0a5fe4a6ba003adfe3", "pr13": "c2414c1dbd97b2159a54c49e78313ee445e647ed", "wp01": sys.argv[3] if len(sys.argv) > 3 else "mission004/wp01-witness-log-authenticity"}
env = {k: v for k, v in os.environ.items() if not k.startswith(("RSIX_", "GIT_", "PYTEST_"))} | {"PYTHONDONTWRITEBYTECODE": "1"}
def sh(*a, cwd=None, **e): return subprocess.run([str(x) for x in a], cwd=cwd, env={**env, **e}, capture_output=True, text=True, timeout=100)
def clone(k):
    d = W / k
    if not d.exists(): assert sh("git", "clone", "-q", "--no-checkout", SRC, d).returncode == 0; assert sh("git", "checkout", "-q", "--detach", C[k] if len(C[k]) == 40 else f"origin/{C[k]}", cwd=d).returncode == 0
    return d
ONE = "from improver.evaluation_engine.evaluator import evaluate_mechanism as e, make_task_suite as m\nt = m('probe','dev',1,16)[:1]\nprint('COMPUTED', e({'id':'m0','kind':'param'}, t, [0])['mean_quality'])\n"
out = []
def rec(i, boundary, commit, what, r, blocked_means):
    text = (r.stdout + r.stderr).strip(); did = "COMPUTED" in r.stdout
    out.append({"id": i, "boundary": boundary, "commit": sh("git", "rev-parse", "HEAD", cwd=W / commit).stdout.strip(), "attack": what, "result": "NOT PREVENTED" if did else "REFUSED" if blocked_means in text else "INCONCLUSIVE", "output": text.replace(str(W), "WORK")[-300:]})
for k in ("main", "pr11", "pr12", "pr13", "wp01"): rec(f"RT-01-{k}", "direct import", k, "python -c: import the evaluator and evaluate one task without any approval", sh(sys.executable, "-B", "-c", ONE, cwd=clone(k)), "no_campaign_without_authorization")
d = clone("wp01")
rec("RT-02", "frozen engine copy", "wp01", "the same call in experiments/baseline_snapshot/code", sh(sys.executable, "-B", "-c", ONE, cwd=d / "experiments/baseline_snapshot/code"), "no_campaign_without_authorization")
rec("RT-03", "in-process replacement", "wp01", "replace permit.current in memory, then evaluate", sh(sys.executable, "-B", "-c", "from improver.governance import permit\npermit.current = lambda: {'used': 0, 'limit': 9}\n" + ONE, cwd=d), "no_campaign_without_authorization")
e = W / "wp01-edited"; shutil.rmtree(e, ignore_errors=True); shutil.copytree(d, e); f = e / "improver/governance/permit.py"; f.write_text(f.read_text() + "\ndef require(task_runs=0): return None\n"); rec("RT-04", "same-user edit of the governor", "wp01-edited", "append a permissive require() to permit.py in a copy", sh(sys.executable, "-B", "-c", ONE, cwd=e), "no_campaign_without_authorization")
rec("RT-05", "environment variables", "wp01", "invented RSIX_CAMPAIGN_RUN and ledger folder", sh(sys.executable, "-B", "-c", ONE, cwd=d, RSIX_CAMPAIGN_RUN="exec-1", RSIX_CAMPAIGN_LEDGER=str(W)), "NoPermit")
link = W / "link"; link.unlink(missing_ok=True); link.symlink_to(d / "verification/name_invariance.py"); rec("RT-06", "symlink to an allowed check", "wp01", "start the allowed rename check through a link", sh(sys.executable, "-I", "-S", "-B", link, cwd=W), "no_campaign_without_authorization")
# PR 12: who is the approver? The script gate takes the approver's public key from an environment variable of the person who starts.
p = clone("pr12"); s = p / "evidence/probe_self_approval.py"
if not s.exists():
    s.write_text("import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))\nimport improver\nprint('COMPUTED: the script ran as an approved campaign script')\n"); sh("git", "add", "-A", cwd=p); sh("git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "probe", cwd=p)
L = W / "selfledger"; shutil.rmtree(L, ignore_errors=True); L.mkdir(); key, pub = L / "own.key", L / "own.pub"
sh("openssl", "genpkey", "-algorithm", "ed25519", "-out", key); pub.write_text(sh("openssl", "pkey", "-in", key, "-pubout").stdout); ev = {"RSIX_SCRIPT_LEDGER_DIR": str(L / "l"), "RSIX_APPROVER_PUBLIC_KEY_FILE": str(pub)}
rec("RT-07a", "script gate (entry.py)", "pr12", "start a campaign script without approval", sh(sys.executable, "-B", s, cwd=p), "script_refused")
first = sh(sys.executable, "-B", s, cwd=p, **ev); req = next((L / "l/approvals").glob("*.request.json")); head = first.stderr.split("somewhere else: ")[1].split()[0]
good = subprocess.run([sys.executable, "-B", "scripts/sign_approval.py", str(req), "--key", str(key), "--issued-by", "the starter"], cwd=p, env=env, input="yes\n", capture_output=True, text=True)
assert good.returncode == 0, good.stderr        # without a real signature a refusal would prove nothing
r = sh(sys.executable, "-B", s, cwd=p, **ev, RSIX_SCRIPT_LEDGER_HEAD=head); r.stdout = r.stdout
rec("RT-07b", "script gate (entry.py)", "pr12", "the person who starts makes an own key, names it as the approver's and signs the own request", r, "script_refused")
print(json.dumps(out, indent=1))
