/* CAIN-42 Frontier Research Portal — Shared Registry Hydration, 803-Repo Catalog & Live GitHub Dashboard */
(function () {
  "use strict";

  const CACHE_KEY = "cain42_gh_live_cache_v1";
  const CACHE_TTL_MS = 15 * 60 * 1000;

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function roleColor(role) {
    const map = {
      research_engine: "#22d3ee",
      optimization_system: "#34d399",
      governance_infrastructure: "#f59e0b",
      evidence_infrastructure: "#60a5fa",
      developer_tool: "#a78bfa",
      commercial_preview: "#f472b6",
      experimental_component: "#94a3b8"
    };
    return map[role] || "#94a3b8";
  }

  /* ========================= SECTION 02: SCOREBOARD ========================= */
  function renderScoreboard(eco) {
    const grid = document.getElementById("scoreboard-grid");
    const matBody = document.getElementById("maturity-tbody");
    if (!grid) return;

    if (matBody) {
      matBody.innerHTML = eco.evidence_maturity_taxonomy
        .map((m) => `<tr><td class="mono" style="color:var(--cyan);">${esc(m.level)}</td><td>${esc(m.definition)}</td></tr>`)
        .join("");
    }

    function draw(filterTag) {
      const items = filterTag === "all"
        ? eco.scoreboard
        : eco.scoreboard.filter((c) => c.outcome_tags.includes(filterTag));

      grid.innerHTML = items
        .map((c) => {
          const cardClass = c.outcome_tags.includes("negative") && !c.outcome_tags.includes("positive")
            ? "card-neg"
            : c.outcome_tags.includes("positive") && !c.outcome_tags.includes("negative")
              ? "card-pos"
              : "card-warn";
          const tagsHtml = c.outcome_tags
            .map((t) => {
              const cls = t === "negative" ? "badge-neg" : t === "positive" ? "badge-ok" : t === "reproduced" ? "badge-cyan" : "badge-info";
              return `<span class="badge ${cls}">${esc(t)}</span>`;
            })
            .join(" ");

          return `
            <article class="card ${cardClass}" id="${esc(c.id)}">
              <div class="card-meta">
                <span>${esc(c.slot)}</span>
                <span class="badge badge-violet">${esc(c.evidence_maturity)}</span>
              </div>
              <h3>${esc(c.title)}</h3>
              <div style="display:flex; flex-wrap:wrap; gap:0.35rem;">${tagsHtml}</div>
              <div class="kv-list">
                <div class="kv-row"><span class="kv-k">Research ID</span><span class="kv-v mono">${esc(c.research_id)}</span></div>
                <div class="kv-row"><span class="kv-k">Date</span><span class="kv-v mono">${esc(c.date)}</span></div>
                <div class="kv-row"><span class="kv-k">Conditions</span><span class="kv-v">${esc(c.conditions)}</span></div>
                <div class="kv-row"><span class="kv-k">Sample Size</span><span class="kv-v mono">${esc(c.sample_size)}</span></div>
                <div class="kv-row"><span class="kv-k">Result</span><span class="kv-v"><strong>${esc(c.result)}</strong></span></div>
                <div class="kv-row"><span class="kv-k">Statistics</span><span class="kv-v mono">${esc(c.statistical_result)}</span></div>
                <div class="kv-row"><span class="kv-k">Limitations</span><span class="kv-v" style="color:var(--text-2);">${esc(c.limitations)}</span></div>
              </div>
              <div class="card-footer">
                <a href="${esc(c.repository_url)}" target="_blank" rel="noopener noreferrer">Repository / Record ↗</a>
                <a href="${esc(c.reproduction_url)}" target="_blank" rel="noopener noreferrer">Reproduction Instructions ↗</a>
              </div>
            </article>`;
        })
        .join("");
    }

    const btns = document.querySelectorAll("#scoreboard-filters button");
    btns.forEach((b) => {
      b.addEventListener("click", () => {
        btns.forEach((x) => x.classList.remove("active"));
        b.classList.add("active");
        draw(b.dataset.sbFilter);
      });
    });
    draw("all");
  }

  /* ========================= SECTION 03: ECOSYSTEM MAP ========================= */
  function renderEcosystemMap(eco) {
    const svg = document.getElementById("ecosystem-svg");
    const insp = document.getElementById("eco-inspector");
    if (!svg || !insp) return;

    const byId = Object.fromEntries(eco.ecosystem_nodes.map((n) => [n.id, n]));

    const edgesSvg = eco.ecosystem_edges
      .map((e) => {
        const a = byId[e.from];
        const b = byId[e.to];
        if (!a || !b) return "";
        const dashed = e.integration_state === "proposed_unconnected" ? 'stroke-dasharray="6 5"' : e.integration_state === "documented_fixture" ? 'stroke-dasharray="2 3"' : "";
        const stroke = e.integration_state === "implemented_local" ? "rgba(34,211,238,0.55)" : "rgba(148,163,184,0.35)";
        return `<line x1="${a.x}" y1="${a.y}" x2="${b.x}" y2="${b.y}" stroke="${stroke}" stroke-width="1.6" ${dashed}></line>`;
      })
      .join("");

    const nodesSvg = eco.ecosystem_nodes
      .map((n) => {
        const col = roleColor(n.role);
        const w = 166;
        const h = 58;
        const rx = n.x - w / 2;
        const ry = n.y - h / 2;
        return `
          <g class="eco-node" data-node="${esc(n.id)}" tabindex="0" role="button" aria-label="${esc(n.name)}: ${esc(n.status)}">
            <rect x="${rx}" y="${ry}" width="${w}" height="${h}" rx="9" fill="#0d1320" stroke="${col}" stroke-width="1.4"></rect>
            <rect x="${rx}" y="${ry}" width="5" height="${h}" rx="2" fill="${col}"></rect>
            <text x="${rx + 14}" y="${ry + 23}" fill="#f1f5f9" font-size="12.5" font-weight="700" font-family="Inter, sans-serif">${esc(n.name)}</text>
            <text x="${rx + 14}" y="${ry + 42}" fill="${col}" font-size="9.5" font-family="monospace">${esc(n.status.slice(0, 24))}</text>
          </g>`;
      })
      .join("");

    svg.innerHTML = `<g>${edgesSvg}</g><g>${nodesSvg}</g>`;

    function inspectNode(id) {
      const n = byId[id];
      if (!n) return;
      const ghLink = n.github_url
        ? `<a href="${esc(n.github_url)}" target="_blank" rel="noopener noreferrer">Verified GitHub Repository ↗</a>`
        : `<span class="mono" style="color:var(--text-2);">Local research artifact (no standalone public repository)</span>`;
      insp.innerHTML = `
        <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:0.5rem; align-items:center;">
          <strong style="font-size:1.02rem;">${esc(n.name)}</strong>
          <span class="badge badge-cyan">${esc(n.status)}</span>
        </div>
        <p style="margin:0.45rem 0 0.6rem; color:var(--text-1); font-size:0.88rem;">${esc(n.summary)}</p>
        <div style="display:flex; flex-wrap:wrap; gap:1rem; font-size:0.84rem;">
          <a href="${esc(n.website_anchor)}">Jump to Website Section ↓</a>
          ${ghLink}
        </div>
      `;
    }

    svg.querySelectorAll(".eco-node").forEach((el) => {
      el.addEventListener("click", () => inspectNode(el.dataset.node));
      el.addEventListener("keydown", (ev) => {
        if (ev.key === "Enter" || ev.key === " ") {
          ev.preventDefault();
          inspectNode(el.dataset.node);
        }
      });
    });
    inspectNode("cain-42");
  }

  /* ========================= SECTION 04: 17 RESEARCH PROGRAMS ========================= */
  const PROG_GROUPS = {
    flagship: ["cain-evo", "vivi", "gvo", "rsi-x"],
    science: ["generational-research", "algorithm-invention", "meta-evolution", "compounding-and-inheritance", "cross-family-transfer", "superorganism-research"],
    governance: ["falsework", "mcpgate", "clawx", "proofloop", "governed-memory"],
    verification: ["evidence-verification", "level-e-replication"]
  };

  function renderPrograms(eco) {
    const grid = document.getElementById("programs-grid");
    if (!grid) return;

    function draw(group) {
      const list = group === "all"
        ? eco.programs
        : eco.programs.filter((p) => (PROG_GROUPS[group] || []).includes(p.slug));

      grid.innerHTML = list
        .map((p) => {
          const archHtml = p.architecture_steps
            .map((s) => `<span class="arch-step">${esc(s)}</span>`)
            .join('<span class="arch-arrow" aria-hidden="true">→</span>');
          const reposHtml = p.repositories
            .map((r) =>
              r.url
                ? `<li><a href="${esc(r.url)}" target="_blank" rel="noopener noreferrer" class="mono">${esc(r.name)} ↗</a> — <span style="color:var(--text-2);">${esc(r.note)}</span></li>`
                : `<li><span class="mono">${esc(r.name)}</span> — <span style="color:var(--text-2);">${esc(r.note)}</span></li>`
            )
            .join("");

          return `
            <article class="program-card" id="program-${esc(p.slug)}">
              <div class="card-meta">
                <span>${esc(p.category)}</span>
                <span class="badge badge-violet">${esc(p.evidence_maturity)}</span>
              </div>
              <div>
                <h3 style="margin:0 0 0.35rem; font-size:1.2rem;">${esc(p.name)}</h3>
                <span class="badge ${p.status.includes("NEGATIVE") || p.status.includes("NOT ESTABLISHED") ? "badge-neg" : p.status.includes("NON-EXECUTING") || p.status.includes("OPEN") ? "badge-warn" : "badge-cyan"}">${esc(p.status)}</span>
              </div>
              <p style="margin:0; font-size:0.9rem; color:var(--text-1);">${esc(p.summary)}</p>
              <div class="arch-strip" aria-label="Architecture flow">${archHtml}</div>
              <div style="font-size:0.84rem; color:var(--text-1);">
                <strong class="mono" style="color:var(--cyan);">Latest Verified Experiment:</strong> ${esc(p.latest_experiment)}
              </div>
              <div class="findings-cols">
                <div class="findings-box">
                  <h4 style="color:var(--ok);">Positive / Implemented</h4>
                  <ul>${p.positive_findings.map((x) => `<li>${esc(x)}</li>`).join("")}</ul>
                </div>
                <div class="findings-box">
                  <h4 style="color:var(--neg);">Negative / Blocked</h4>
                  <ul>${p.negative_findings.map((x) => `<li>${esc(x)}</li>`).join("")}</ul>
                </div>
              </div>
              <div style="font-size:0.82rem; color:var(--text-2);">
                <strong class="mono" style="color:var(--warn);">Known Limitations:</strong> ${p.known_limitations.map(esc).join(" ")}
              </div>
              <div style="font-size:0.82rem;">
                <strong class="mono" style="color:var(--text-2);">Verified Repositories:</strong>
                <ul style="margin:0.35rem 0 0; padding-left:1.1rem;">${reposHtml}</ul>
              </div>
              <pre style="font-size:0.76rem; margin:0.25rem 0 0;">${esc(p.reproduction)}</pre>
              <div class="card-footer">
                <a href="${esc(p.docs_url)}" target="_blank" rel="noopener noreferrer">Primary Documentation ↗</a>
                <a href="#directory" data-jump-cat="${esc(p.slug)}">Filter Directory</a>
                <a href="https://github.com/cainstudio/cainstudio" target="_blank" rel="noopener noreferrer">GitHub Profile README ↗</a>
              </div>
            </article>`;
        })
        .join("");
    }

    const btns = document.querySelectorAll("#program-filters button");
    btns.forEach((b) => {
      b.addEventListener("click", () => {
        btns.forEach((x) => x.classList.remove("active"));
        b.classList.add("active");
        draw(b.dataset.progFilter);
      });
    });
    draw("all");
  }

  /* ========================= SECTION 05: COMPLETE 803-REPO DIRECTORY ========================= */
  function renderDirectory(eco, repoData) {
    const repos = repoData.repositories || [];
    const totalSpan = document.getElementById("dir-total-count");
    if (totalSpan) totalSpan.textContent = String(repos.length);

    const catsEl = document.getElementById("dir-cats");
    const statusSel = document.getElementById("dir-status");
    const actSel = document.getElementById("dir-activity");
    const sortSel = document.getElementById("dir-sort");
    const searchEl = document.getElementById("dir-search");
    const grid = document.getElementById("repo-grid");
    const meta = document.getElementById("dir-results-meta");
    const loadBtn = document.getElementById("dir-load-more");
    const resetBtn = document.getElementById("dir-reset");
    if (!grid || !catsEl) return;

    const catLabels = Object.fromEntries(eco.repository_catalog_summary.categories.map((c) => [c.id, c.label]));
    const statuses = Array.from(new Set(repos.map((r) => r.status))).sort();
    statuses.forEach((st) => {
      const opt = document.createElement("option");
      opt.value = st;
      opt.textContent = st;
      statusSel.appendChild(opt);
    });

    let activeCategory = "all";
    let pageLimit = 36;
    let highlightedId = null;

    catsEl.innerHTML =
      `<button class="filter-btn active" type="button" data-cat="all">All (${repos.length})</button>` +
      eco.repository_catalog_summary.categories
        .map((c) => `<button class="filter-btn" type="button" data-cat="${esc(c.id)}">${esc(c.label)} (${c.count})</button>`)
        .join("");

    function getFiltered() {
      const q = (searchEl.value || "").trim().toLowerCase();
      const st = statusSel.value;
      const act = actSel.value;
      const nowMs = Date.parse("2027-01-02T13:00:00Z");

      let out = repos.filter((r) => {
        if (activeCategory !== "all" && r.category !== activeCategory) return false;
        if (st !== "all" && r.status !== st) return false;
        if (act !== "all") {
          const t = Date.parse(r.pushed_at || "");
          if (act === "2027" && !(r.pushed_at || "").startsWith("2027")) return false;
          if (act === "7d" && (isNaN(t) || nowMs - t > 7 * 86400000)) return false;
          if (act === "30d" && (isNaN(t) || nowMs - t > 30 * 86400000)) return false;
        }
        if (q) {
          const hay = `${r.name} ${r.description} ${catLabels[r.category] || r.category} ${r.program_slug} ${r.status} ${r.license_spdx}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });

      const sortMode = sortSel.value;
      if (sortMode === "az") out.sort((a, b) => a.name.localeCompare(b.name));
      else if (sortMode === "za") out.sort((a, b) => b.name.localeCompare(a.name));
      else out.sort((a, b) => (b.pushed_at || "").localeCompare(a.pushed_at || "") || a.name.localeCompare(b.name));

      return out;
    }

    function draw() {
      const filtered = getFiltered();
      const slice = filtered.slice(0, pageLimit);
      meta.textContent = `Showing ${slice.length} of ${filtered.length} matching public repositories (${repos.length} total public · 0 private exposed)`;

      grid.innerHTML = slice
        .map((r) => {
          const dateStr = (r.pushed_at || "").slice(0, 10) || "unknown";
          const licBadge = r.license_spdx === "NONE" || r.license_spdx === "NOASSERTION"
            ? `<span class="badge badge-warn">LIC: ${esc(r.license_spdx)}</span>`
            : `<span class="badge">${esc(r.license_spdx)}</span>`;
          const extraBadge = r.archived
            ? `<span class="badge badge-neg">ARCHIVED</span>`
            : r.fork
              ? `<span class="badge badge-info">EXTERNAL FORK</span>`
              : "";
          return `
            <article class="repo-card ${highlightedId === r.id ? "highlighted" : ""}" id="${esc(r.id)}">
              <div style="display:flex; justify-content:space-between; gap:0.4rem; align-items:flex-start;">
                <a class="repo-name" href="${esc(r.canonical_url)}" target="_blank" rel="noopener noreferrer">${esc(r.name)} ↗</a>
                <span class="mono" style="font-size:0.72rem; color:var(--text-2); white-space:nowrap;">${esc(dateStr)}</span>
              </div>
              <p class="repo-desc">${esc(r.description)}</p>
              <div style="display:flex; flex-wrap:wrap; gap:0.35rem;">
                <span class="badge badge-cyan">${esc(catLabels[r.category] || r.category)}</span>
                <span class="badge">${esc(r.status)}</span>
                ${licBadge}
                ${extraBadge}
              </div>
              <details class="repo-details">
                <summary style="cursor:pointer; color:var(--cyan); font-family:var(--font-mono); font-size:0.75rem;">Inspect Provenance, License &amp; Limits ▾</summary>
                <div style="margin-top:0.5rem; display:grid; gap:0.3rem;">
                  <div><strong>Branch:</strong> <span class="mono">${esc(r.default_branch)}</span> · <strong>Maturity:</strong> <span class="mono">${esc(r.evidence_maturity)}</span></div>
                  <div><strong>License note:</strong> ${esc(r.license_note)}</div>
                  <div><strong>Limitations:</strong> ${esc(r.limitations)}</div>
                  <div><strong>Canonical anchor:</strong> <a href="#${esc(r.id)}" class="mono">#${esc(r.id)}</a></div>
                </div>
              </details>
              <div class="card-footer" style="font-size:0.78rem; padding-top:0.5rem;">
                <a href="${esc(r.canonical_url)}" target="_blank" rel="noopener noreferrer">GitHub ↗</a>
                <a href="${esc(r.readme_url)}" target="_blank" rel="noopener noreferrer">README ↗</a>
                <a href="${esc(r.website_destination)}">Project Page</a>
                <a href="${esc(r.evidence_url)}" target="_blank" rel="noopener noreferrer">Evidence ↗</a>
              </div>
            </article>`;
        })
        .join("");

      if (filtered.length > slice.length) {
        loadBtn.hidden = false;
        loadBtn.textContent = `Load More (${filtered.length - slice.length} remaining)`;
      } else {
        loadBtn.hidden = true;
      }
    }

    catsEl.querySelectorAll("button").forEach((b) => {
      b.addEventListener("click", () => {
        catsEl.querySelectorAll("button").forEach((x) => x.classList.remove("active"));
        b.classList.add("active");
        activeCategory = b.dataset.cat;
        pageLimit = 36;
        draw();
      });
    });

    [searchEl, statusSel, actSel, sortSel].forEach((el) => {
      el.addEventListener("input", () => { pageLimit = 36; draw(); });
      el.addEventListener("change", () => { pageLimit = 36; draw(); });
    });

    loadBtn.addEventListener("click", () => {
      pageLimit += 60;
      draw();
    });

    resetBtn.addEventListener("click", () => {
      searchEl.value = "";
      statusSel.value = "all";
      actSel.value = "all";
      sortSel.value = "recent";
      activeCategory = "all";
      pageLimit = 36;
      highlightedId = null;
      catsEl.querySelectorAll("button").forEach((x) => x.classList.toggle("active", x.dataset.cat === "all"));
      draw();
    });

    // Support direct #repo-<name> deep-linking
    function handleHash() {
      const h = window.location.hash.replace(/^#/, "");
      if (h.startsWith("repo-")) {
        const target = repos.find((r) => r.id === h);
        if (target) {
          searchEl.value = target.name;
          activeCategory = "all";
          highlightedId = target.id;
          pageLimit = 36;
          draw();
          const el = document.getElementById(target.id);
          if (el) el.scrollIntoView({ behavior: "smooth", block: "center" });
        }
      }
    }

    window.addEventListener("hashchange", handleHash);
    document.addEventListener("click", (ev) => {
      const link = ev.target.closest("[data-jump-cat]");
      if (!link) return;
      const slug = link.getAttribute("data-jump-cat");
      if (!slug) return;
      searchEl.value = slug.replace(/-/g, " ");
      activeCategory = "all";
      pageLimit = 36;
      catsEl.querySelectorAll("button").forEach((x) => x.classList.toggle("active", x.dataset.cat === "all"));
      draw();
    });
    draw();
    handleHash();
  }

  /* ========================= SECTION 06: LIVE RESEARCH DASHBOARD ========================= */
  function renderDashboard(eco, repoData) {
    const srcLabel = document.getElementById("dash-source-label");
    const commitsEl = document.getElementById("dash-commits");
    const ciEl = document.getElementById("dash-ci");
    const blockersEl = document.getElementById("dash-blockers");
    const cBadge = document.getElementById("dash-commits-badge");
    const ciBadge = document.getElementById("dash-ci-badge");
    const refreshBtn = document.getElementById("dash-refresh");
    if (!commitsEl || !ciEl || !blockersEl) return;

    blockersEl.innerHTML = eco.blockers
      .map(
        (b) => `
      <li>
        <div style="display:flex; justify-content:space-between; gap:0.5rem;">
          <strong class="mono">${esc(b.id)} · ${esc(b.title)}</strong>
          <span class="badge badge-neg">${esc(b.status)}</span>
        </div>
        <div style="color:var(--text-2); margin-top:0.25rem;">${esc(b.detail)}</div>
      </li>`
      )
      .join("");

    function renderFallback(reason) {
      const topRepos = (repoData.repositories || []).slice(0, 6);
      srcLabel.innerHTML = `<strong>Data Source:</strong> Verified Static Snapshot (${esc(eco.generated_at)}) · <span class="badge badge-warn">STALE / CACHED FALLBACK</span> <span style="color:var(--text-2);">(${esc(reason)})</span>`;
      cBadge.textContent = "Snapshot Fallback";
      ciBadge.textContent = "Verified Record";

      commitsEl.innerHTML = topRepos
        .map(
          (r) => `
        <li>
          <a href="${esc(r.canonical_url)}" target="_blank" rel="noopener noreferrer" class="mono">${esc(r.name)} ↗</a>
          <div style="color:var(--text-2); font-size:0.78rem;">Last verified push: ${esc(r.pushed_at)} · Branch: ${esc(r.default_branch)}</div>
        </li>`
        )
        .join("");

      ciEl.innerHTML = `
        <li><strong class="mono">Scan 24 Public-Evidence CI Runs</strong><br><span style="color:var(--text-2);">Verified on locked commit: GitHub Actions runs #53156286906 &amp; #53156284035 (PASS on public-evidence scope).</span></li>
        <li><strong class="mono">GVO-002 CI Workflow</strong><br><span style="color:var(--text-2);">IMPLEMENTED locally (31/31 pytest), NOT CI_VERIFIED remotely (no remote run).</span></li>
        <li><strong class="mono">CAIN-EVOL D8-PRE-R1</strong><br><span style="color:var(--text-2);">LOCALLY_REPRODUCED offline verifier (33/33 acceptance rows, 22 tests). Candidate execution blocked.</span></li>
      `;
    }

    async function fetchLive(force) {
      try {
        if (!force) {
          const cached = localStorage.getItem(CACHE_KEY);
          if (cached) {
            const parsed = JSON.parse(cached);
            if (Date.now() - parsed.ts < CACHE_TTL_MS && parsed.repos) {
              applyLive(parsed.repos, parsed.runs, new Date(parsed.ts).toISOString(), true);
              return;
            }
          }
        }
        const [reposRes, runsRes] = await Promise.all([
          fetch("https://api.github.com/users/cainstudio/repos?sort=pushed&per_page=6", { headers: { Accept: "application/vnd.github+json" } }),
          fetch("https://api.github.com/repos/cainstudio/cain-42-public-evidence/actions/runs?per_page=4", { headers: { Accept: "application/vnd.github+json" } })
        ]);
        if (!reposRes.ok) throw new Error(`GitHub API HTTP ${reposRes.status}`);
        const liveRepos = await reposRes.json();
        const liveRuns = runsRes.ok ? (await runsRes.json()).workflow_runs || [] : [];
        const ts = Date.now();
        try {
          localStorage.setItem(CACHE_KEY, JSON.stringify({ ts, repos: liveRepos, runs: liveRuns }));
        } catch (_) {}
        applyLive(liveRepos, liveRuns, new Date(ts).toISOString(), false);
      } catch (err) {
        renderFallback(err && err.message ? err.message : "Live API unreachable");
      }
    }

    function applyLive(liveRepos, liveRuns, fetchedIso, fromCache) {
      srcLabel.innerHTML = `<strong>Data Source:</strong> GitHub REST API (${fromCache ? "Cached <15m" : "Live"}) · Last fetched: <span class="mono">${esc(fetchedIso)}</span>`;
      cBadge.textContent = fromCache ? "Cached API" : "Live API";
      ciBadge.textContent = liveRuns.length ? (fromCache ? "Cached CI" : "Live CI") : "Verified Record";

      commitsEl.innerHTML = liveRepos
        .filter((r) => !r.private)
        .slice(0, 6)
        .map(
          (r) => `
        <li>
          <a href="${esc(r.html_url)}" target="_blank" rel="noopener noreferrer" class="mono">${esc(r.name)} ↗</a>
          <div style="color:var(--text-2); font-size:0.78rem;">Pushed: ${esc(r.pushed_at)} · Branch: ${esc(r.default_branch)}</div>
        </li>`
        )
        .join("");

      if (liveRuns && liveRuns.length) {
        ciEl.innerHTML = liveRuns
          .slice(0, 4)
          .map((run) => {
            const st = run.conclusion || run.status || "unknown";
            const cls = st === "success" ? "badge-ok" : st === "failure" ? "badge-neg" : "badge-info";
            return `
              <li>
                <div style="display:flex; justify-content:space-between; gap:0.5rem;">
                  <a href="${esc(run.html_url)}" target="_blank" rel="noopener noreferrer" class="mono">${esc(run.name)} ↗</a>
                  <span class="badge ${cls}">${esc(st)}</span>
                </div>
                <div style="color:var(--text-2); font-size:0.78rem;">cain-42-public-evidence · ${esc(run.updated_at)}</div>
              </li>`;
          })
          .join("");
      } else {
        ciEl.innerHTML = `<li>GitHub Actions runs unavailable via unauthenticated API; see <a href="https://github.com/cainstudio/cain-42-public-evidence/actions" target="_blank" rel="noopener noreferrer">cain-42-public-evidence/actions ↗</a>.</li>`;
      }
    }

    if (refreshBtn) refreshBtn.addEventListener("click", () => fetchLive(true));
    renderFallback("loading live check...");
    fetchLive(false);
  }

  /* ========================= SECTIONS 08, 09, 10, 12 ========================= */
  function renderGovernanceTimelineQuestionsCompany(eco) {
    const govBody = document.getElementById("governance-tbody");
    if (govBody) {
      govBody.innerHTML = eco.governance_pipeline
        .map(
          (g) => `
        <tr>
          <td class="mono">0${g.step} · ${esc(g.name)}</td>
          <td class="mono">${esc(g.component)}</td>
          <td><span class="badge ${g.current_state.includes("BLOCKED") ? "badge-neg" : g.current_state.includes("FIXTURE") || g.current_state.includes("DEVELOPMENT") ? "badge-warn" : "badge-cyan"}">${esc(g.current_state)}</span></td>
          <td>${esc(g.target_state)}</td>
          <td style="color:var(--text-2);">${esc(g.limit)}</td>
        </tr>`
        )
        .join("");
    }

    const tlEl = document.getElementById("timeline-list");
    if (tlEl) {
      const drawTl = (kind) => {
        const items = (kind === "all" ? eco.timeline : eco.timeline.filter((x) => x.kind === kind)).slice().reverse();
        tlEl.innerHTML = items
          .map(
            (t) => `
          <article class="tl-item tl-${esc(t.kind)}">
            <div class="card-meta">
              <span class="mono">${esc(t.date)} · ${esc(t.program)}</span>
              <span class="badge ${t.kind === "negative" ? "badge-neg" : t.kind === "audit" ? "badge-ok" : t.kind === "correction" ? "badge-warn" : "badge-cyan"}">${esc(t.kind)}</span>
            </div>
            <h3 style="margin:0.35rem 0; font-size:1.02rem;">${esc(t.title)}</h3>
            <p style="margin:0 0 0.5rem; font-size:0.86rem; color:var(--text-1);">${esc(t.summary)}</p>
            <a href="${esc(t.url)}" target="_blank" rel="noopener noreferrer" style="font-size:0.82rem;">Primary Record ↗</a>
          </article>`
          )
          .join("");
      };

      const tlBtns = document.querySelectorAll("#timeline-filters button");
      tlBtns.forEach((b) => {
        b.addEventListener("click", () => {
          tlBtns.forEach((x) => x.classList.remove("active"));
          b.classList.add("active");
          drawTl(b.dataset.tlFilter);
        });
      });
      drawTl("all");
    }

    const oqGrid = document.getElementById("open-questions-grid");
    if (oqGrid) {
      oqGrid.innerHTML = eco.open_questions
        .map(
          (q, idx) => `
        <article class="card">
          <div class="card-meta">
            <span>Open Question 0${idx + 1}</span>
            <span class="badge badge-warn">${esc(q.state)}</span>
          </div>
          <h3>${esc(q.question)}</h3>
          <p style="margin:0; font-size:0.88rem; color:var(--text-1);">${esc(q.detail)}</p>
        </article>`
        )
        .join("");
    }

    const coGrid = document.getElementById("company-grid");
    if (coGrid) {
      coGrid.innerHTML = eco.company_entities
        .map(
          (c) => `
        <article class="card">
          <div class="card-meta"><span>${esc(c.kind)}</span></div>
          <h3>${esc(c.name)}</h3>
          <p style="margin:0; font-size:0.86rem; color:var(--text-1);">${esc(c.boundary)}</p>
          <div class="card-footer">
            <a href="${esc(c.url)}" target="_blank" rel="noopener noreferrer">Official Surface ↗</a>
          </div>
        </article>`
        )
        .join("");
    }
  }

  /* ========================= SECTION 01b: WHAT CAIN-42 IS WORKING ON NOW ========================= */
  function labelClass(label) {
    const l = String(label || "").toLowerCase();
    if (l.includes("blocked")) return "badge-neg";
    if (l.includes("planned")) return "badge-warn";
    if (l.includes("awaiting")) return "badge-warn";
    if (l.includes("experimental")) return "badge-info";
    if (l.includes("validated")) return "badge-ok";
    if (l.includes("active")) return "badge-cyan";
    return "badge";
  }

  function renderNow(eco) {
    const grid = document.getElementById("now-grid");
    if (!grid || !eco.now) return;
    grid.innerHTML = eco.now
      .map(
        (p) => `
      <article class="card">
        <div class="card-meta">
          <span class="mono">${esc(p.id)}</span>
          <span class="badge ${labelClass(p.label)}">${esc(p.label)}</span>
        </div>
        <h3>${esc(p.title)}</h3>
        <div class="kv-list">
          <div class="kv-row"><span class="kv-k">Objective</span><span class="kv-v">${esc(p.objective)}</span></div>
          <div class="kv-row"><span class="kv-k">Current maturity</span><span class="kv-v mono">${esc(p.maturity)}</span></div>
          <div class="kv-row"><span class="kv-k">Latest evidence</span><span class="kv-v" style="color:var(--text-1);">${esc(p.evidence)}</span></div>
          <div class="kv-row"><span class="kv-k">Remaining blocker</span><span class="kv-v" style="color:var(--warn);">${esc(p.blocker)}</span></div>
          <div class="kv-row"><span class="kv-k">Next experiment</span><span class="kv-v">${esc(p.next_experiment)}</span></div>
          <div class="kv-row"><span class="kv-k">Acceptance criteria</span><span class="kv-v" style="color:var(--text-2);">${esc(p.acceptance_criteria)}</span></div>
        </div>
      </article>`
      )
      .join("");
  }

  /* ========================= SECTION 02b: CURRENT RESEARCH AND EXPERIMENTAL RESULTS ========================= */
  function renderDirectiveResults(eco) {
    const root = document.getElementById("directive-results");
    if (!root || !eco.directive_results) return;
    const d = eco.directive_results;

    const directivesRows = d.directives
      .map(
        (x) => `
      <tr>
        <td class="mono">${esc(x.id)}</td>
        <td>${esc(x.title)}</td>
        <td><span class="badge ${x.status.includes("NOT ESTABLISHED") || x.status.includes("OPEN") ? "badge-neg" : x.status.includes("PLANNED") ? "badge-warn" : "badge-cyan"}">${esc(x.status)}</span></td>
        <td style="color:var(--text-2);">${esc(x.notes)}</td>
      </tr>`
      )
      .join("");

    const toy = d.toy_harness_d007;
    const meansRows = toy.means
      .map((m) => `<tr><td class="mono">${esc(m.label)}</td><td class="mono">${esc(String(m.mean))}</td></tr>`)
      .join("");

    const b0b4 = d.vertical_slice_b0_b4;
    const bRows = b0b4.variants
      .map((v) => `<tr><td>${esc(v.variant)}</td><td class="mono">${esc(v.result)}</td></tr>`)
      .join("");

    const gvoRows = d.gvo_lineage.entries
      .map((e) => `<tr><td class="mono">${esc(e.version)}</td><td><span class="badge ${e.status.includes("AWAITING") ? "badge-warn" : e.status.includes("LOCAL") ? "badge-warn" : "badge-cyan"}">${esc(e.status)}</span></td><td style="color:var(--text-2);">${esc(e.note)}</td></tr>`)
      .join("");

    const viviRows = d.vivi_versions.entries
      .map((e) => `<tr><td class="mono">${esc(e.version)}</td><td><span class="badge ${e.status.includes("NEGATIVE") ? "badge-neg" : e.status.includes("NO PUBLIC") ? "badge-warn" : "badge-cyan"}">${esc(e.status)}</span></td><td style="color:var(--text-2);">${esc(e.note)}</td></tr>`)
      .join("");

    root.innerHTML = `
      <div class="callout" role="note">${esc(d.note)}</div>

      <h3 style="margin:1.5rem 0 0.5rem;">Directive 007–014 Status</h3>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Directive</th><th>Topic</th><th>Status</th><th>Notes</th></tr></thead>
          <tbody>${directivesRows}</tbody>
        </table>
      </div>

      <div class="grid-2" style="margin-top:1.5rem;">
        <article class="card card-warn">
          <div class="card-meta"><span>Directive 007 · Five-Generation Toy Harness</span><span class="badge badge-violet">${esc(toy.evidence_maturity)}</span></div>
          <h3>Means &amp; Trajectory</h3>
          <div class="table-wrap" style="margin-top:0.5rem;">
            <table>
              <thead><tr><th>Metric</th><th>Mean</th></tr></thead>
              <tbody>${meansRows}</tbody>
            </table>
          </div>
          <p class="mono" style="font-size:0.82rem; margin:0.6rem 0;">G trajectory: ${esc(toy.g_trajectory.map((x) => x.toFixed ? x.toFixed(6) : x).join(", "))}</p>
          <p class="mono" style="font-size:0.82rem; margin:0 0 0.6rem;">Last-generation minus first-generation G: ${esc(String(toy.last_minus_first_G))}</p>
          <p style="margin:0; font-size:0.86rem; color:var(--neg);"><strong>${esc(toy.conclusion)}</strong></p>
          <p style="margin:0.4rem 0 0; font-size:0.8rem; color:var(--text-2);">${esc(toy.note)}</p>
        </article>

        <article class="card card-warn">
          <div class="card-meta"><span>CAIN Vertical Slice B0–B4</span><span class="badge badge-violet">${esc(b0b4.evidence_maturity)}</span></div>
          <h3>Synthetic JSSP / Assignment Makespan</h3>
          <div class="table-wrap" style="margin-top:0.5rem;">
            <table>
              <thead><tr><th>Variant</th><th>Measured result</th></tr></thead>
              <tbody>${bRows}</tbody>
            </table>
          </div>
          <p style="margin:0.6rem 0 0; font-size:0.84rem; color:var(--text-1);">${esc(b0b4.note)}</p>
        </article>
      </div>

      <h3 style="margin:1.5rem 0 0.5rem;">GVO Lineage (GVO-001 → GVO-004)</h3>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Version</th><th>Status</th><th>Note</th></tr></thead>
          <tbody>${gvoRows}</tbody>
        </table>
      </div>

      <h3 style="margin:1.5rem 0 0.5rem;">VIVI Version History</h3>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Version</th><th>Status</th><th>Note</th></tr></thead>
          <tbody>${viviRows}</tbody>
        </table>
      </div>

      <div class="callout callout-warn" style="margin-top:1.25rem;">
        <strong>Scan 24 (external audit):</strong> ${esc(d.scan24.result)} on a ${esc(d.scan24.scope)}. ${esc(d.scan24.caveats)} <a href="${esc(d.scan24.url)}" target="_blank" rel="noopener noreferrer">Public evidence record ↗</a>
      </div>
    `;
  }

  /* ========================= BOOTSTRAP ========================= */
  document.addEventListener("DOMContentLoaded", async () => {
    const toggle = document.getElementById("nav-toggle");
    const nav = document.getElementById("main-nav");
    if (toggle && nav) {
      toggle.addEventListener("click", () => {
        const open = nav.classList.toggle("open");
        toggle.setAttribute("aria-expanded", String(open));
      });
      nav.querySelectorAll("a").forEach((a) =>
        a.addEventListener("click", () => {
          nav.classList.remove("open");
          toggle.setAttribute("aria-expanded", "false");
        })
      );
    }

    try {
      const [ecoRes, repoRes] = await Promise.all([
        fetch("data/research-ecosystem.json"),
        fetch("data/repositories.json")
      ]);
      const eco = await ecoRes.json();
      const repoData = await repoRes.json();

      renderNow(eco);
      renderDirectiveResults(eco);
      renderScoreboard(eco);
      renderEcosystemMap(eco);
      renderPrograms(eco);
      renderDirectory(eco, repoData);
      renderDashboard(eco, repoData);
      renderGovernanceTimelineQuestionsCompany(eco);

      if (window.CAIN42_DEMOS) {
        window.CAIN42_DEMOS.initWithEcosystem(eco);
      }
    } catch (err) {
      const sb = document.getElementById("scoreboard-grid");
      if (sb) {
        sb.innerHTML = `<div class="callout callout-neg"><strong>Data Load Error:</strong> Could not load shared registry JSON (${esc(err.message)}). Serve over HTTP (e.g., <code>python3 -m http.server</code>) or inspect <a href="data/research-ecosystem.json">data/research-ecosystem.json</a> directly.</div>`;
      }
    }
  });
})();
