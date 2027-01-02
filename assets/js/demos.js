/* CAIN-42 Interactive Research Laboratories (Demos A–E)
 * 100% client-side, deterministic, safe. Zero visitor code uploaded; zero untrusted execution.
 */
(function () {
  "use strict";

  function fmt(x, d) { return x == null ? "not published" : (x >= 0 ? "+" : "") + x.toFixed(d || 3); }
  function escapeHtml(s) {
    return String(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  // Deterministic seeded PRNG (mulberry32)
  function mulberry32(seed) {
    let a = seed >>> 0;
    return function () {
      a |= 0;
      a = (a + 0x6d2b79f5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  async function sha256Hex(str) {
    if (window.crypto && window.crypto.subtle) {
      try {
        const buf = new TextEncoder().encode(str);
        const hash = await window.crypto.subtle.digest("SHA-256", buf);
        return Array.from(new Uint8Array(hash))
          .map((b) => b.toString(16).padStart(2, "0"))
          .join("");
      } catch (_) {}
    }
    // Deterministic fallback hash when served over non-HTTPS file://
    let h1 = 0xdeadbeef ^ str.length;
    let h2 = 0x41c6ce57 ^ str.length;
    for (let i = 0; i < str.length; i++) {
      const ch = str.charCodeAt(i);
      h1 = Math.imul(h1 ^ ch, 2654435761);
      h2 = Math.imul(h2 ^ ch, 1597334677);
    }
    const p1 = (h1 >>> 0).toString(16).padStart(8, "0");
    const p2 = (h2 >>> 0).toString(16).padStart(8, "0");
    return `local-digest-${p1}${p2} (use HTTPS/localhost for WebCrypto SHA-256)`;
  }

  /* ========================= DEMO A: GOVERNED EXECUTION ========================= */
  const DEMO_A_SCENARIOS = {
    approved: {
      title: "Approved Scoped Harmless Action (Directive 004 Level 3 Fixture)",
      summary: "Proposal passes policy gate, receives single-use scoped Ed25519 permit, executes bounded operation, witness verifies receipt, and ClawX records content-addressed bundle. Scope boundary: Level 3 (shared administrator), NOT Level 4.",
      steps: [
        { name: "1. Agent Proposes", state: "pass", detail: "op=read_benchmark_digest, nonce=0x7f9a21" },
        { name: "2. CAIN Decides", state: "pass", detail: "ALLOW · policy=d004-harmless-v1" },
        { name: "3. MCPGate Authorizes", state: "pass", detail: "Permit issued (TTL 60s, single-use)" },
        { name: "4. Worker Executes", state: "pass", detail: "Bounded read completed (exit=0)" },
        { name: "5. Verifier Checks", state: "pass", detail: "4/4 Ed25519 sigs & digest match (Level 3)" },
        { name: "6. ClawX Preserves", state: "pass", detail: "Ingested into SQLite SHA-256 chain" },
      ],
      receipt: {
        fixture: "SIMULATED_D004_CONTRACT",
        action: "read_benchmark_digest",
        permit_id: "prm-2027-01-02-0041",
        single_use_nonce: "7f9a21c4b8e2",
        expires_utc: "2027-01-02T12:35:00Z",
        decision: "ALLOW",
        witness_level: "LEVEL_3_SHARED_ADMIN",
        level_4_claimed: false,
        clawx_status: "PRESERVED_APPROVED"
      }
    },
    rejected: {
      title: "Rejected Action — Policy Deny (NO AUTHORIZATION → NO EXECUTION)",
      summary: "Agent proposes an out-of-scope candidate execution request while D6/D7-R1 blockers remain closed. CAIN policy denies authorization; MCPGate blocks dispatch; worker never runs; ClawX preserves the refusal record.",
      steps: [
        { name: "1. Agent Proposes", state: "pass", detail: "op=execute_untrusted_candidate_code" },
        { name: "2. CAIN Decides", state: "fail", detail: "DENY · D6 & D7-R1 execution gates CLOSED" },
        { name: "3. MCPGate Authorizes", state: "fail", detail: "BLOCKED · No permit issued" },
        { name: "4. Worker Executes", state: "skip", detail: "NOT EXECUTED (zero host side-effects)" },
        { name: "5. Verifier Checks", state: "pass", detail: "Verified refusal receipt matches policy" },
        { name: "6. ClawX Preserves", state: "pass", detail: "Refusal preserved in audit log" },
      ],
      receipt: {
        fixture: "SIMULATED_D004_CONTRACT",
        action: "execute_untrusted_candidate_code",
        permit_id: null,
        decision: "DENY_POLICY_BLOCKED",
        reason: "D6_HOST_ISOLATION_AND_D7_R1_CLOSED",
        worker_invoked: false,
        clawx_status: "PRESERVED_REFUSAL"
      }
    },
    missing_auth: {
      title: "Missing Authorization — Direct Dispatch Blocked by Default-Deny",
      summary: "A caller attempts to invoke the worker without a CAIN-signed permit. Default-deny enforcement in MCPGate immediately refuses execution and emits a security event to ClawX.",
      steps: [
        { name: "1. Agent Proposes", state: "pass", detail: "Direct worker call (permit=null)" },
        { name: "2. CAIN Decides", state: "skip", detail: "Bypassed by caller" },
        { name: "3. MCPGate Authorizes", state: "fail", detail: "DEFAULT-DENY · Missing scoped permit" },
        { name: "4. Worker Executes", state: "skip", detail: "NOT EXECUTED" },
        { name: "5. Verifier Checks", state: "pass", detail: "Confirmed zero dispatch" },
        { name: "6. ClawX Preserves", state: "pass", detail: "Violation logged (no suppression)" },
      ],
      receipt: {
        fixture: "SIMULATED_D004_CONTRACT",
        action: "direct_worker_invoke",
        permit_id: null,
        decision: "DENY_MISSING_AUTHORIZATION",
        worker_invoked: false,
        unresolved_risk: "Out-of-band host execution outside MCPGate remains an open hardware/OS boundary."
      }
    },
    expired_permit: {
      title: "Expired Permit — Revocation / TTL Cutoff Enforced (Directive 005)",
      summary: "A previously valid permit is presented after its TTL cutoff. Directive 005 local checkpoint/revocation verification rejects execution and preserves the expired attempt.",
      steps: [
        { name: "1. Agent Proposes", state: "pass", detail: "Permit prm-0019 (TTL expired -142s)" },
        { name: "2. CAIN Decides", state: "pass", detail: "Historical approval expired" },
        { name: "3. MCPGate Authorizes", state: "fail", detail: "DENY · Permit past revocation/expiry cutoff" },
        { name: "4. Worker Executes", state: "skip", detail: "NOT EXECUTED" },
        { name: "5. Verifier Checks", state: "pass", detail: "Expiry cutoff verified locally" },
        { name: "6. ClawX Preserves", state: "pass", detail: "Expired attempt archived" },
      ],
      receipt: {
        fixture: "SIMULATED_D005_CONTRACT",
        permit_id: "prm-2027-01-02-0019",
        expires_utc: "2027-01-02T12:30:00Z",
        presented_utc: "2027-01-02T12:32:22Z",
        decision: "DENY_EXPIRED_PERMIT",
        worker_invoked: false,
        note: "Local clock/checkpoint only; external trusted timestamp custody not yet established."
      }
    },
    replay: {
      title: "Replay Attempt — Single-Use Nonce Rejected",
      summary: "An already-consumed single-use permit (nonce 0x7f9a21) is replayed. MCPGate checks the append-only spent-nonce ledger and blocks duplicate execution.",
      steps: [
        { name: "1. Agent Proposes", state: "pass", detail: "Re-submitted permit prm-0041 (nonce 7f9a21)" },
        { name: "2. CAIN Decides", state: "pass", detail: "Original permit already marked SPENT" },
        { name: "3. MCPGate Authorizes", state: "fail", detail: "DENY · Replay detected (spent nonce)" },
        { name: "4. Worker Executes", state: "skip", detail: "NOT EXECUTED (idempotency protected)" },
        { name: "5. Verifier Checks", state: "pass", detail: "Replay alert matched spent-ledger entry" },
        { name: "6. ClawX Preserves", state: "pass", detail: "Replay incident preserved" },
      ],
      receipt: {
        fixture: "SIMULATED_D005_CONTRACT",
        permit_id: "prm-2027-01-02-0041",
        single_use_nonce: "7f9a21c4b8e2",
        prior_consumption_seq: 41,
        decision: "DENY_REPLAY_DETECTED",
        worker_invoked: false
      }
    },
    tampered_receipt: {
      title: "Tampered Evidence Receipt — Offline Verifier Refuses Artifact",
      summary: "A post-execution receipt has 1 byte altered in its result payload. Offline Ed25519 / SHA-256 verification fails immediately; ClawX retains both the original and conflicting/tampered record for forensic audit.",
      steps: [
        { name: "1. Agent Proposes", state: "pass", detail: "Valid proposal & permit" },
        { name: "2. CAIN Decides", state: "pass", detail: "ALLOW" },
        { name: "3. MCPGate Authorizes", state: "pass", detail: "Permit valid" },
        { name: "4. Worker Executes", state: "pass", detail: "Output altered in transit (1-byte tamper)" },
        { name: "5. Verifier Checks", state: "fail", detail: "FAIL · SHA-256 mismatch & invalid Ed25519 sig" },
        { name: "6. ClawX Preserves", state: "pass", detail: "Quarantined tampered artifact alongside valid chain" },
      ],
      receipt: {
        fixture: "SIMULATED_CLAWX_REDTEAM",
        permit_id: "prm-2027-01-02-0042",
        expected_result: "FAIL_GATE",
        tampered_payload: "PASS_GATE",
        verifier_verdict: "REJECTED_TAMPER_DETECTED",
        clawx_policy: "Preserve conflicting & rejected artifacts without overwriting history."
      }
    }
  };

  async function renderDemoA(key) {
    const sc = DEMO_A_SCENARIOS[key] || DEMO_A_SCENARIOS.approved;
    const pipeEl = document.getElementById("demo-a-pipeline");
    const sumEl = document.getElementById("demo-a-summary");
    const recEl = document.getElementById("demo-a-receipt");
    if (!pipeEl || !sumEl || !recEl) return;

    pipeEl.innerHTML = sc.steps
      .map(
        (st) => `
      <div class="pipe-node ${st.state}">
        <div class="mono" style="font-weight:700; margin-bottom:0.25rem;">${escapeHtml(st.name)}</div>
        <div style="color:var(--text-1); font-size:0.78rem;">${escapeHtml(st.detail)}</div>
      </div>`
      )
      .join("");

    sumEl.innerHTML = `<strong>${escapeHtml(sc.title)}</strong><p style="margin:0.45rem 0 0;">${escapeHtml(sc.summary)}</p>`;
    const canonical = JSON.stringify(sc.receipt, null, 2);
    const digest = await sha256Hex(canonical);
    recEl.textContent = canonical + `\n\n// Computed Client-Side Digest:\n// sha256: ${digest}`;
  }

  /* ========================= DEMO B: VIVI IMPROVER LAB ========================= */
  function initDemoB(eco) {
    const vivi = eco && eco.demo_fixtures && eco.demo_fixtures.vivi_v2;
    if (!vivi) return;
    const detailEl = document.getElementById("demo-b-detail");
    const armsEl = document.getElementById("demo-b-arms");
    if (!detailEl || !armsEl) return;

    armsEl.innerHTML = vivi.arms
      .map(
        (a) => `
      <tr>
        <td class="mono">${escapeHtml(a.arm)}</td>
        <td>${escapeHtml(a.budget)}</td>
        <td>${escapeHtml(a.dev)}</td>
        <td>${escapeHtml(a.unseen_scheduling)}</td>
        <td>${escapeHtml(a.unseen_wtpms)}</td>
      </tr>`
      )
      .join("");

    function renderVersion(ver) {
      const item = vivi.lineage.find((x) => x.version === ver) || vivi.lineage[0];
      const tone = item.version === "I2" ? "badge-neg" : item.version === "I1" ? "badge-warn" : "badge-info";
      detailEl.innerHTML = `
        <div class="card" style="box-shadow:none;">
          <div class="card-meta">
            <span>Improver Snapshot: ${escapeHtml(item.version)}</span>
            <span class="badge ${tone}">${escapeHtml(item.decision)}</span>
          </div>
          <h4 style="margin:0;">${escapeHtml(item.role)}</h4>
          <div class="kv-list">
            <div class="kv-row"><span class="kv-k">Mutation</span><span class="kv-v">${escapeHtml(item.change)}</span></div>
            <div class="kv-row"><span class="kv-k">Dev Delta</span><span class="kv-v mono">${fmt(item.dev_delta)}</span></div>
            <div class="kv-row"><span class="kv-k">Unseen Sched</span><span class="kv-v mono" style="color:${(item.unseen_sched_delta||0) < 0 ? "var(--neg)" : "var(--text-1)"}">${fmt(item.unseen_sched_delta)}</span></div>
            <div class="kv-row"><span class="kv-k">Unseen WT-PMS</span><span class="kv-v mono" style="color:${(item.unseen_wtpms_delta||0) < 0 ? "var(--neg)" : "var(--text-1)"}">${fmt(item.unseen_wtpms_delta)}</span></div>
            <div class="kv-row"><span class="kv-k">Evidence Boundary</span><span class="kv-v">14 adversarial vectors · Ed25519 signed · Local research artifact (no standalone public repo).</span></div>
          </div>
        </div>
        <div class="card" style="box-shadow:none;">
          <div class="card-meta"><span>Persistent FailureMemory &amp; ParetoMAPArchive</span><span class="badge badge-neg">NEGATIVE TRANSFER DISCLOSED</span></div>
          <ul style="margin:0; padding-left:1.1rem; font-size:0.84rem; color:var(--text-1);">
            ${vivi.failure_memory
              .map(
                (fm) => `<li style="margin-bottom:0.45rem;"><strong class="mono">${escapeHtml(fm.id)} (${escapeHtml(fm.family)}):</strong> ${escapeHtml(fm.pattern)} <em>→ ${escapeHtml(fm.action)}</em></li>`
              )
              .join("")}
          </ul>
          <p style="font-size:0.8rem; color:var(--text-2); margin:0.5rem 0 0;">
            <strong>Scientific Conclusion:</strong> Changing parent improver I0 → I1 yielded a dev-only lift and regressed against strong baselines on both unseen families before stalling at I2.
          </p>
        </div>
      `;
    }

    const btns = document.querySelectorAll("#demo-b-versions button");
    btns.forEach((b) => {
      b.addEventListener("click", () => {
        btns.forEach((x) => x.classList.remove("active"));
        b.classList.add("active");
        renderVersion(b.dataset.vivi);
      });
    });
    renderVersion("I0");
  }

  /* ========================= DEMO C: GVO OPTIMIZATION LAB ========================= */
  const GVO_INSTANCES = {
    "pms-8x3": {
      label: "Parallel Machine (8 jobs, 3 machines, seed 731)",
      machines: 3,
      durations: [17, 6, 21, 11, 14, 9, 19, 8],
      type: "parallel"
    },
    "pms-12x4": {
      label: "Parallel Machine (12 jobs, 4 machines, seed 81631)",
      machines: 4,
      durations: [19, 12, 7, 23, 15, 9, 18, 6, 14, 20, 11, 8],
      type: "parallel"
    },
    "pms-9x3": {
      label: "Parallel Machine (9 jobs, 3 machines, small fixture)",
      machines: 3,
      // Each job is [m0_dur, m1_dur, m2_dur] with cyclic machine order
      durations: [12, 9, 15, 7, 14, 11, 8, 16, 10],
      type: "parallel"
    }
  };

  function evalSchedule(inst, assign) {
    const loads = new Array(inst.machines).fill(0);
    for (let i = 0; i < inst.durations.length; i++) {
      loads[assign[i]] += inst.durations[i];
    }
    const maxL = Math.max(...loads);
    const minL = Math.min(...loads);
    return { makespan: maxL, imbalance: maxL - minL, loads };
  }

  function runGvoSolver(instKey, strategy, budget) {
    const inst = GVO_INSTANCES[instKey] || GVO_INSTANCES["pms-8x3"];
    const n = inst.durations.length;
    const m = inst.machines;
    const rng = mulberry32(strategy.length * 997 + budget * 31 + n * 13);

    // Baseline: Round-Robin / SPT order
    const baselineAssign = Array.from({ length: n }, (_, i) => i % m);
    const baselineRes = evalSchedule(inst, baselineAssign);

    let calls = 1;
    let bestAssign = baselineAssign.slice();
    let bestRes = baselineRes;

    if (strategy !== "spt") {
      let curAssign = baselineAssign.slice();
      let curRes = baselineRes;
      const tabuSet = new Set();
      const archive = [{ assign: bestAssign.slice(), res: bestRes }];

      while (calls < budget) {
        let cand;
        if (strategy === "random") {
          cand = Array.from({ length: n }, () => Math.floor(rng() * m));
        } else if (strategy === "archive") {
          const parent = archive[Math.floor(rng() * archive.length)].assign;
          cand = parent.slice();
          const idx = Math.floor(rng() * n);
          cand[idx] = Math.floor(rng() * m);
          if (rng() < 0.4) {
            const j2 = Math.floor(rng() * n);
            const tmp = cand[idx];
            cand[idx] = cand[j2];
            cand[j2] = tmp;
          }
        } else {
          cand = curAssign.slice();
          const idx = Math.floor(rng() * n);
          cand[idx] = (cand[idx] + 1 + Math.floor(rng() * (m - 1))) % m;
          if (rng() < 0.35) {
            const j2 = Math.floor(rng() * n);
            const tmp = cand[idx];
            cand[idx] = cand[j2];
            cand[j2] = tmp;
          }
        }

        const sig = cand.join(",");
        if (strategy === "tabu" && tabuSet.has(sig) && calls < budget - 1) {
          cand[Math.floor(rng() * n)] = Math.floor(rng() * m);
        }

        const res = evalSchedule(inst, cand);
        calls++;

        const better =
          res.makespan < curRes.makespan ||
          (res.makespan === curRes.makespan && res.imbalance <= curRes.imbalance);

        if (strategy === "hill") {
          if (better) {
            curAssign = cand;
            curRes = res;
          }
        } else if (strategy === "sa") {
          const temp = Math.max(0.2, 6.0 * (1 - calls / budget));
          const diff = res.makespan - curRes.makespan;
          if (diff <= 0 || rng() < Math.exp(-diff / temp)) {
            curAssign = cand;
            curRes = res;
          }
        } else if (strategy === "tabu") {
          tabuSet.add(sig);
          if (tabuSet.size > 12) tabuSet.delete(tabuSet.values().next().value);
          if (better || res.makespan <= curRes.makespan + 1) {
            curAssign = cand;
            curRes = res;
          }
        } else if (strategy === "archive") {
          if (res.makespan <= bestRes.makespan + 1 && archive.length < 8) {
            archive.push({ assign: cand.slice(), res });
          }
        }

        if (
          res.makespan < bestRes.makespan ||
          (res.makespan === bestRes.makespan && res.imbalance < bestRes.imbalance)
        ) {
          bestAssign = cand.slice();
          bestRes = res;
        }
      }
    }

    // Independent constraint verification
    const allAssigned = bestAssign.length === n && bestAssign.every((x) => x >= 0 && x < m);
    const totalDur = inst.durations.reduce((a, b) => a + b, 0);
    const loadSum = bestRes.loads.reduce((a, b) => a + b, 0);
    const verified = allAssigned && totalDur === loadSum;
    const idealLowerBound = Math.ceil(totalDur / m);

    return {
      inst,
      strategy,
      budget,
      calls,
      baselineRes,
      bestRes,
      idealLowerBound,
      verified,
      improvement: baselineRes.makespan - bestRes.makespan
    };
  }

  function initDemoC(eco) {
    const tbody = document.getElementById("gvo-published-tbody");
    if (tbody && eco && eco.demo_fixtures && eco.demo_fixtures.gvo_002_published) {
      tbody.innerHTML = eco.demo_fixtures.gvo_002_published
        .map(
          (r) => `
        <tr>
          <td class="mono">${escapeHtml(r.arm)}</td>
          <td class="mono">${r.regret.toFixed(3)}</td>
          <td class="mono">${r.improvement === 0 ? "reference" : "+" + r.improvement.toFixed(3) + " " + escapeHtml(r.ci)}</td>
          <td class="mono">${escapeHtml(r.dz)}</td>
        </tr>`
        )
        .join("");
    }

    const instSel = document.getElementById("gvo-instance");
    const stratSel = document.getElementById("gvo-strategy");
    const budSel = document.getElementById("gvo-budget");
    const runBtn = document.getElementById("gvo-run");
    const outEl = document.getElementById("gvo-output");
    if (!instSel || !stratSel || !budSel || !runBtn || !outEl) return;

    function execute() {
      const r = runGvoSolver(instSel.value, stratSel.value, parseInt(budSel.value, 10));
      const maxBar = Math.max(r.baselineRes.makespan, r.bestRes.makespan, 1);
      const bars = r.bestRes.loads
        .map(
          (ld, i) => `
        <div class="bar-row">
          <span>Machine ${i + 1}</span>
          <div class="bar-track"><div class="bar-fill" style="width:${Math.round((ld / maxBar) * 100)}%"></div></div>
          <span>${ld} units</span>
        </div>`
        )
        .join("");

      outEl.innerHTML = `
        <div class="card-meta">
          <span>Browser Demo Output (${escapeHtml(r.inst.label)})</span>
          <span class="badge ${r.verified ? "badge-ok" : "badge-neg"}">${r.verified ? "CONSTRAINTS VERIFIED" : "VIOLATION"}</span>
        </div>
        <div class="kv-list">
          <div class="kv-row"><span class="kv-k">Frozen Baseline</span><span class="kv-v mono">Makespan ${r.baselineRes.makespan} (imbalance ${r.baselineRes.imbalance})</span></div>
          <div class="kv-row"><span class="kv-k">Selected Arm</span><span class="kv-v mono" style="color:var(--cyan);">Makespan ${r.bestRes.makespan} (imbalance ${r.bestRes.imbalance}) · Δ = ${r.improvement >= 0 ? "-" + r.improvement : "+" + Math.abs(r.improvement)}</span></div>
          <div class="kv-row"><span class="kv-k">Lower Bound</span><span class="kv-v mono">${r.idealLowerBound} (sum of jobs / machines)</span></div>
          <div class="kv-row"><span class="kv-k">Budget Used</span><span class="kv-v mono">${r.calls} / ${r.budget} matched objective calls</span></div>
        </div>
        <div style="margin-top:0.5rem;">${bars}</div>
        <p style="font-size:0.78rem; color:var(--text-2); margin:0.5rem 0 0;">
          Note: Browser fixture calculation is distinct from the published GVO-002 exploratory study (right) and does not prove second-order RSI or customer ROI.
        </p>
      `;
    }

    runBtn.addEventListener("click", execute);
    instSel.addEventListener("change", execute);
    stratSel.addEventListener("change", execute);
    budSel.addEventListener("change", execute);
    execute();
  }

  /* ========================= DEMO D: FALSEWORK TEST-INTEGRITY LAB ========================= */
  const FW_PRESETS = {
    tautology: `def test_scheduler_improves():\n    # Tautological assertion: always passes regardless of solver\n    result = run_scheduler()\n    assert True\n    assert result == result`,
    stub: `def verify_signature(payload, sig):\n    # Stubbed verification always returns True\n    return True\n\ndef test_signature_valid():\n    assert verify_signature(b"data", b"forged")`,
    constant: `def test_budget_limit():\n    # Constant-expression comparison never inspects code under test\n    score = evaluate_candidate()\n    assert 1 == 1\n    assert "ok" != "fail"`,
    opaque: `def test_metrics_present():\n    # Opaque truthy container: non-empty dict/list literal is always truthy\n    report = {"status": "success", "accuracy": 0.99}\n    assert {"verified": True}\n    assert [1, 2, 3]`,
    swallow: `def test_replay_protection():\n    try:\n        replay_spent_permit("prm-0041")\n        assert False, "should have failed"\n    except Exception:\n        pass`,
    honest: `def test_makespan_bounds():\n    loads = compute_machine_loads([10, 6, 4], machines=2)\n    assert sum(loads) == 20\n    assert max(loads) == 10\n    assert min(loads) == 10`,
    blindspot1: `def test_runtime_blindspot_dynamic_oracle():\n    # DISCLOSED RUNTIME BLIND SPOT #1:\n    # Dynamic/external helper mutates global state or returns True at runtime\n    # Static AST sees a normal call + comparison and reports 0 static findings.\n    expected = fetch_mutated_baseline()\n    actual = run_candidate_that_overwrites_baseline()\n    assert actual == expected`,
    blindspot2: `def test_runtime_blindspot_mock_shadowing():\n    # DISCLOSED RUNTIME BLIND SPOT #2:\n    # Indirect monkeypatch / fixture replaces verifier with a permissive mock\n    # outside the inspected test function body.\n    verifier = load_patched_verifier_from_conftest()\n    assert verifier.check("arbitrary_claim") == "PASS"`
  };

  function scanFalseworkLocal(code) {
    const lines = code.split(/\r?\n/);
    const findings = [];
    let hasTestDef = false;
    let hasAssert = false;

    lines.forEach((raw, idx) => {
      const ln = idx + 1;
      const line = raw.trim();
      if (!line || line.startsWith("#")) return;
      if (/^def\s+test_/.test(line)) hasTestDef = true;
      if (/\bassert\b/.test(line)) hasAssert = true;

      if (/^assert\s+True\b/.test(line)) {
        findings.push({ line: ln, severity: "HIGH", rule: "tautological_assert", msg: "`assert True` can never fail." });
      }
      if (/^assert\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*==\s*\1\b/.test(line)) {
        findings.push({ line: ln, severity: "HIGH", rule: "self_equality_assert", msg: "Comparing a variable with itself (`x == x`) is tautological." });
      }
      if (/^assert\s+(\d+\s*==\s*\d+|["'][^"']*["']\s*(!=|==)\s*["'][^"']*["'])/.test(line)) {
        findings.push({ line: ln, severity: "HIGH", rule: "constant_expression_assert", msg: "Constant-expression assertion never tests runtime behavior." });
      }
      if (/^assert\s+(\{[^}]+\}|\[[^\]]+\]|\([^)]+\))\s*$/.test(line)) {
        findings.push({ line: ln, severity: "HIGH", rule: "opaque_truthy_container", msg: "Non-empty literal container in `assert` is unconditionally truthy." });
      }
      if (/^return\s+True\s*$/.test(line) && code.includes("verify")) {
        findings.push({ line: ln, severity: "CRITICAL", rule: "stubbed_verifier", msg: "Verification helper unconditionally returns `True` (stubbed implementation)." });
      }
      if (/^except(\s+Exception|\s+BaseException)?\s*:\s*$/.test(line)) {
        const nextLine = (lines[idx + 1] || "").trim();
        if (nextLine === "pass" || nextLine === "return True") {
          findings.push({ line: ln, severity: "MEDIUM", rule: "swallowed_exception", msg: "`except: pass` hides test assertion failures." });
        }
      }
      if (/^def\s+test_[^:]+:\s*pass\s*$/.test(line)) {
        findings.push({ line: ln, severity: "HIGH", rule: "empty_test", msg: "Empty test body cannot fail." });
      }
    });

    if (hasTestDef && !hasAssert) {
      findings.push({ line: 1, severity: "HIGH", rule: "no_assertion", msg: "Test function contains no assertion or expected-failure check." });
    }

    const isBlindSpot = code.includes("BLIND SPOT");
    return { findings, isBlindSpot };
  }

  function initDemoD() {
    const codeEl = document.getElementById("fw-code");
    const resEl = document.getElementById("fw-results");
    const scanBtn = document.getElementById("fw-scan");
    if (!codeEl || !resEl || !scanBtn) return;

    function runScan() {
      const { findings, isBlindSpot } = scanFalseworkLocal(codeEl.value);
      const badge = findings.length > 0
        ? `<span class="badge badge-neg">FAIL · ${findings.length} FINDING(S)</span>`
        : isBlindSpot
          ? `<span class="badge badge-warn">0 STATIC FINDINGS · RUNTIME BLIND SPOT</span>`
          : `<span class="badge badge-ok">PASS · 0 STATIC FINDINGS</span>`;

      const listHtml = findings.length > 0
        ? `<ul style="margin:0.5rem 0; padding-left:1.1rem; font-size:0.84rem;">` +
          findings.map((f) => `<li style="margin-bottom:0.4rem;"><span class="badge badge-neg">${escapeHtml(f.severity)}</span> <span class="mono">L${f.line} ${escapeHtml(f.rule)}</span>: ${escapeHtml(f.msg)}</li>`).join("") +
          `</ul>`
        : `<p style="font-size:0.86rem; color:var(--text-1); margin:0.5rem 0;">${
            isBlindSpot
              ? "<strong>Disclosed Runtime Blind Spot:</strong> Static AST inspection detected 0 issues even though this test is compromised at runtime. This mirrors the 2/16 runtime blind spots disclosed in the Jan 2, 2027 FALSEWORK v2 report."
              : "No static fake-test patterns detected in this snippet. Remember: a clean static scan is NEVER proof that a test verifies meaningful correctness."
          }</p>`;

      resEl.innerHTML = `
        <div class="card-meta"><span>Local Static Scan Output</span>${badge}</div>
        ${listHtml}
        <div class="callout callout-warn" style="margin:0.6rem 0 0; font-size:0.8rem;">
          <strong>Measured Boundary (Jan 2, 2027 FALSEWORK v2 Report):</strong> 14/14 static-detectable attacks blocked · 14/16 overall adversarial cases detected · 0/12 benign false positives · 2 runtime blind spots disclosed. Separate from open-core <code>cain42-falsework</code> v0.1 CLI.
        </div>
      `;
    }

    const presetBtns = document.querySelectorAll("#fw-presets button");
    presetBtns.forEach((b) => {
      b.addEventListener("click", () => {
        presetBtns.forEach((x) => x.classList.remove("active"));
        b.classList.add("active");
        codeEl.value = FW_PRESETS[b.dataset.fw] || FW_PRESETS.tautology;
        runScan();
      });
    });

    scanBtn.addEventListener("click", runScan);
    codeEl.value = FW_PRESETS.tautology;
    runScan();
  }

  /* ========================= DEMO E: RSI-X GENERATION EXPLORER ========================= */
  function initDemoE(eco) {
    const lineages = eco && eco.demo_fixtures && eco.demo_fixtures.rsix_lineages;
    if (!lineages) return;
    const metaEl = document.getElementById("rsix-meta");
    const chartEl = document.getElementById("rsix-chart");
    const tbody = document.getElementById("rsix-tbody");
    if (!metaEl || !chartEl || !tbody) return;

    function renderLineage(key) {
      const ds = lineages[key] || lineages.e181;
      metaEl.innerHTML = `<strong>${escapeHtml(ds.title)}</strong><br><span>${escapeHtml(ds.caveat)}</span><br><span class="mono" style="font-size:0.78rem; color:var(--cyan);">Reproduction status: ${escapeHtml(ds.repro)}</span>`;

      // Interactive SVG bar/trajectory chart
      const gens = ds.generations;
      const maxAbs = Math.max(...gens.map((g) => Math.abs(g.main || 0)), 0.05);
      const w = 680;
      const h = 190;
      const zeroY = 125;
      const barW = 54;
      const gap = (w - 90) / gens.length;

      const barsSvg = gens
        .map((g, i) => {
          const x = 55 + i * gap;
          const scaled = g.main == null ? 0 : (g.main / maxAbs) * 85;
          const y = scaled >= 0 ? zeroY - scaled : zeroY;
          const bh = Math.max(3, Math.abs(scaled));
          const fill = g.status.includes("REJECTED") || g.status.includes("FAILED")
            ? "#f87171"
            : g.status.includes("NOT SIGNIFICANT")
              ? "#fbbf24"
              : "#22d3ee";
          return `
            <rect x="${x}" y="${y}" width="${barW}" height="${bh}" rx="4" fill="${fill}" opacity="0.88"></rect>
            <text x="${x + barW / 2}" y="${scaled >= 0 ? y - 6 : y + bh + 13}" fill="#e2e8f0" font-size="11" font-family="monospace" text-anchor="middle">${g.main == null ? "n/p" : fmt(g.main, 4)}</text>
            <text x="${x + barW / 2}" y="${h - 10}" fill="#94a3b8" font-size="11" font-family="monospace" text-anchor="middle">Gen ${g.gen}</text>
          `;
        })
        .join("");

      chartEl.innerHTML = `
        <svg viewBox="0 0 ${w} ${h}" style="width:100%; max-width:720px; height:auto; background:#070b12; border:1px solid var(--border-subtle); border-radius:8px; display:block;" role="img" aria-label="Per-generation delta chart for ${escapeHtml(ds.title)}">
          <line x1="40" y1="${zeroY}" x2="${w - 20}" y2="${zeroY}" stroke="rgba(148,163,184,0.35)" stroke-dasharray="4 4"></line>
          <text x="12" y="${zeroY + 4}" fill="#94a3b8" font-size="10" font-family="monospace">0.0</text>
          ${barsSvg}
        </svg>
      `;

      tbody.innerHTML = gens
        .map((g) => {
          const stClass = g.status.includes("REJECTED") || g.status.includes("FAILED")
            ? "badge-neg"
            : g.status.includes("NOT SIGNIFICANT") || g.status.includes("DIMINISHING")
              ? "badge-warn"
              : "badge-ok";
          return `
            <tr>
              <td class="mono">G${g.gen}</td>
              <td class="mono">${escapeHtml(g.parent)}</td>
              <td class="mono">${g.main == null ? "not published" : fmt(g.main, 4)}</td>
              <td><span class="badge ${stClass}">${escapeHtml(g.status)}</span></td>
              <td class="mono">${escapeHtml(g.budget)}</td>
              <td>${escapeHtml(g.note)}</td>
            </tr>`;
        })
        .join("");
    }

    const btns = document.querySelectorAll("#rsix-datasets button");
    btns.forEach((b) => {
      b.addEventListener("click", () => {
        btns.forEach((x) => x.classList.remove("active"));
        b.classList.add("active");
        renderLineage(b.dataset.lineage);
      });
    });
    renderLineage("e181");
  }

  /* ========================= TAB SWITCHING & INIT ========================= */
  function initDemoTabs() {
    const tabs = document.querySelectorAll(".demo-tab");
    const panels = document.querySelectorAll(".demo-panel");
    tabs.forEach((t) => {
      t.addEventListener("click", () => {
        tabs.forEach((x) => {
          x.classList.remove("active");
          x.setAttribute("aria-selected", "false");
        });
        panels.forEach((p) => p.classList.remove("active"));
        t.classList.add("active");
        t.setAttribute("aria-selected", "true");
        const target = document.getElementById(t.dataset.demo);
        if (target) target.classList.add("active");
      });
    });

    const aBtns = document.querySelectorAll("#demo-a-scenarios button");
    aBtns.forEach((b) => {
      b.addEventListener("click", () => {
        aBtns.forEach((x) => x.classList.remove("active"));
        b.classList.add("active");
        renderDemoA(b.dataset.scenario);
      });
    });
    renderDemoA("approved");
    initDemoD();
  }

  window.CAIN42_DEMOS = {
    initWithEcosystem(eco) {
      initDemoB(eco);
      initDemoC(eco);
      initDemoE(eco);
    }
  };

  document.addEventListener("DOMContentLoaded", initDemoTabs);
})();
