"use strict";
const CLASSES = ["VERIFIED_BOUNDED", "PARTIAL", "NEGATIVE", "MEASURED", "REPORTED", "UNCLASSIFIED", "BUNDLE_ONLY"];
const RAW = "https://raw.githubusercontent.com/cainstudio/cain-42-rsi-evidence/main/bundles/";
const TREE = "https://github.com/cainstudio/cain-42-rsi-evidence/tree/main/bundles/";
const $ = (s) => document.querySelector(s);
const css = (v) => getComputedStyle(document.documentElement).getPropertyValue("--" + v).trim();
const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
let D, rows = [], view = [], sortK = "seal_number", sortDir = -1, shown = 200;
const tip = document.createElement("div"); tip.className = "tip"; document.body.appendChild(tip);
function showTip(e, html) { tip.innerHTML = html; tip.style.display = "block"; tip.style.left = e.clientX + 12 + "px"; tip.style.top = e.clientY + 12 + "px"; }
function hideTip() { tip.style.display = "none"; }
const SVG = (w, h, inner) => `<svg viewBox="0 0 ${w} ${h}" width="100%" role="img">${inner}</svg>`;

fetch("data.json").then((r) => r.json()).then((d) => {
  D = d; rows = d.rows;
  $("#status").textContent = d.status_line;
  $("#foot").textContent = `Generated ${d.generated_at} from sealed records. ${d.status_line}. External review: ${d.external_review}.`;
  ticker(); repos(); latest(); tiles(); donut(); timeline(); seriesChart(); filters(); render(); rules(); toolbox(); verifyUI();
});

function tiles() {
  const c = (k) => rows.filter((r) => r.class === k).length;
  const t = [["Studies and bundles", rows.length], ["Bundles on GitHub", rows.filter((r) => r.on_github).length],
    ["With an OMEGA seal", rows.filter((r) => r.seal).length], ["VERIFIED_BOUNDED", c("VERIFIED_BOUNDED")],
    ["PARTIAL", c("PARTIAL")], ["NEGATIVE (kept)", c("NEGATIVE")], ["External reproductions (signed)", 1], ["Independent scientific replications", 0]];
  $("#tiles").innerHTML = t.map(([k, v], i) => `<div class="tile" style="animation-delay:${i * 90}ms"><b data-to="${v}">0</b><span>${k}</span></div>`).join("");
  const t0 = performance.now(), dur = 1400, reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const els = [...document.querySelectorAll("#tiles b")];
  const step = (now) => { const p = reduce ? 1 : Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - p, 3);
    els.forEach((b) => b.textContent = Math.round(+b.dataset.to * e)); if (p < 1) requestAnimationFrame(step); };
  requestAnimationFrame(step);
}

function donut() {
  const counts = CLASSES.map((k) => [k, rows.filter((r) => r.class === k).length]).filter((x) => x[1]);
  const tot = counts.reduce((a, b) => a + b[1], 0); let a0 = -Math.PI / 2, out = "";
  const R = 90, r0 = 52, cx = 110, cy = 110;
  for (const [k, n] of counts) {
    const a1 = a0 + (2 * Math.PI * n) / tot, lg = a1 - a0 > Math.PI ? 1 : 0;
    const p = (a, r) => `${cx + r * Math.cos(a)},${cy + r * Math.sin(a)}`;
    out += `<path style="animation-delay:${counts.findIndex((c) => c[0] === k) * 120}ms;cursor:pointer" data-k="${k}" data-n="${n}" fill="${css(k)}" d="M${p(a0, R)} A${R},${R} 0 ${lg} 1 ${p(a1, R)} L${p(a1, r0)} A${r0},${r0} 0 ${lg} 0 ${p(a0, r0)}Z"/>`;
    a0 = a1;
  }
  out += `<text x="${cx}" y="${cy}" text-anchor="middle" style="font-size:22px;fill:#e6e9f2">${tot}</text><text x="${cx}" y="${cy + 18}" text-anchor="middle">rows</text>`;
  $("#donut").innerHTML = SVG(220, 220, out);
  $("#donut").querySelectorAll("path").forEach((p) => {
    p.onmousemove = (e) => showTip(e, `${p.dataset.k}: ${p.dataset.n} (${((100 * p.dataset.n) / tot).toFixed(1)}%)`);
    p.onmouseleave = hideTip; p.onclick = () => { $("#fclass").value = p.dataset.k; render(); location.hash = "studies"; };
  });
  $("#donut-legend").innerHTML = counts.map(([k, n]) => `<span><span class="sw c-${k}"></span>${k} ${n}</span>`).join("");
}

function timeline() {
  const pts = rows.filter((r) => r.sealed_at).map((r) => r.sealed_at.slice(0, 10)).sort();
  if (!pts.length) return;
  const days = [...new Set(pts)], cum = []; let c = 0;
  for (const d of days) { c += pts.filter((x) => x === d).length; cum.push([d, c]); }
  const W = 1100, H = 260, L = 44, B = 30, maxY = c;
  const x = (i) => L + (i * (W - L - 10)) / Math.max(1, days.length - 1), y = (v) => H - B - (v * (H - B - 10)) / maxY;
  let s = `<path class="draw" fill="none" stroke="${css("gold")}" stroke-width="2" d="${cum.map(([, v], i) => (i ? "L" : "M") + x(i) + "," + y(v)).join("")}"/>`;
  for (let k = 0; k <= 4; k++) { const v = Math.round((maxY * k) / 4); s += `<line x1="${L}" x2="${W}" y1="${y(v)}" y2="${y(v)}" stroke="#24305a"/><text x="${L - 6}" y="${y(v) + 4}" text-anchor="end">${v}</text>`; }
  const step = Math.ceil(days.length / 10);
  days.forEach((d, i) => { if (i % step === 0) s += `<text x="${x(i)}" y="${H - 10}" text-anchor="middle">${d.slice(5)}</text>`; });
  cum.forEach(([d, v], i) => { s += `<circle cx="${x(i)}" cy="${y(v)}" r="5" fill="transparent" data-t="${d}: ${v} cumulative, ${pts.filter((p) => p === d).length} that day"/>`; });
  $("#timeline-chart").innerHTML = SVG(W, H, s);
  const pth = $("#timeline-chart path.draw"); if (pth) pth.style.setProperty("--len", Math.ceil(pth.getTotalLength()));
  $("#timeline-chart").querySelectorAll("circle").forEach((c) => { c.onmousemove = (e) => showTip(e, c.dataset.t); c.onmouseleave = hideTip; });
}

function seriesChart() {
  const by = {};
  for (const r of rows) { by[r.series] ??= {}; by[r.series][r.class] = (by[r.series][r.class] || 0) + 1; }
  const keys = Object.keys(by).sort((a, b) => sum(by[b]) - sum(by[a])).slice(0, 28);
  function sum(o) { return Object.values(o).reduce((a, b) => a + b, 0); }
  const max = Math.max(...keys.map((k) => sum(by[k]))), W = 1100, rowH = 20, L = 120, H = keys.length * rowH + 10;
  let s = "";
  keys.forEach((k, i) => {
    let x0 = L; const yy = i * rowH + 4;
    s += `<text x="${L - 6}" y="${yy + 13}" text-anchor="end">${esc(k)}</text>`;
    for (const c of CLASSES) {
      const n = by[k][c] || 0; if (!n) continue;
      const w = (n * (W - L - 50)) / max;
      s += `<rect style="animation-delay:${i * 45}ms;cursor:pointer" x="${x0}" y="${yy}" width="${w}" height="${rowH - 5}" fill="${css(c)}" data-s="${esc(k)}" data-t="${esc(k)} · ${c}: ${n}"/>`;
      x0 += w;
    }
    s += `<text x="${x0 + 5}" y="${yy + 13}">${sum(by[k])}</text>`;
  });
  $("#series-chart").innerHTML = SVG(W, H, s);
  $("#series-chart").querySelectorAll("rect").forEach((r) => {
    r.onmousemove = (e) => showTip(e, r.dataset.t); r.onmouseleave = hideTip;
    r.onclick = () => { $("#fseries").value = r.dataset.s; render(); location.hash = "studies"; };
  });
}

function filters() {
  for (const c of CLASSES) $("#fclass").insertAdjacentHTML("beforeend", `<option>${c}</option>`);
  for (const s of [...new Set(rows.map((r) => r.series))].sort()) $("#fseries").insertAdjacentHTML("beforeend", `<option>${esc(s)}</option>`);
  ["#q", "#fclass", "#fseries", "#fgh"].forEach((s) => $(s).addEventListener("input", () => { shown = 200; render(); }));
  $("#reset").onclick = () => { $("#q").value = ""; $("#fclass").value = ""; $("#fseries").value = ""; $("#fgh").checked = false; render(); };
  document.querySelectorAll("th[data-k]").forEach((th) => th.onclick = () => {
    const k = th.dataset.k; sortDir = sortK === k ? -sortDir : 1; sortK = k; render();
  });
  $("#csv").onclick = () => {
    const cols = ["id", "class", "verdict", "seal", "sealed_at", "merkle", "bundle", "on_github", "files"];
    const csv = [cols.join(",")].concat(view.map((r) => cols.map((c) => `"${String(r[c] ?? "").replace(/"/g, '""')}"`).join(","))).join("\n");
    const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([csv], { type: "text/csv" })); a.download = "cain42-rsi-studies.csv"; a.click();
  };
  const dl = $("#bundles"); rows.filter((r) => r.on_github).forEach((r) => dl.insertAdjacentHTML("beforeend", `<option value="${esc(r.bundle)}">`));
}

function render() {
  const q = $("#q").value.toLowerCase(), fc = $("#fclass").value, fs = $("#fseries").value, gh = $("#fgh").checked;
  view = rows.filter((r) => (!fc || r.class === fc) && (!fs || r.series === fs) && (!gh || r.on_github) &&
    (!q || `${r.id} ${r.verdict} ${r.bundle} ${r.seal}`.toLowerCase().includes(q)));
  view.sort((a, b) => { const x = a[sortK] ?? "", y = b[sortK] ?? ""; return (x > y ? 1 : x < y ? -1 : 0) * sortDir; });
  $("#count").textContent = `${view.length} of ${rows.length}`;
  $("#t tbody").innerHTML = view.slice(0, shown).map((r) => `<tr>
    <td><b>${esc(r.id)}</b></td><td><span class="pill c-${r.class}">${r.class}</span></td>
    <td class="v">${esc(r.verdict) || "—"}</td><td>${r.seal ? esc(r.seal) : "<span class=note>unsealed</span>"}${r.seal_verdict && r.seal_verdict !== "ALLOWED" ? " " + esc(r.seal_verdict) : ""}</td>
    <td>${esc((r.sealed_at || "").slice(0, 10))}</td><td>${r.files ?? ""}</td>
    <td>${r.on_github ? `<a href="${TREE}${esc(r.bundle)}" target="_blank" rel="noopener">GitHub</a>` : ""}${r.live && /^https?:/.test(r.live) ? ` · <a href="${esc(r.live)}" target="_blank" rel="noopener">live</a>` : ""}</td>
    <td>${r.on_github ? `<button data-b="${esc(r.bundle)}">verify</button>` : ""}</td></tr>`).join("");
  $("#t tbody").querySelectorAll("button[data-b]").forEach((b) => b.onclick = () => { $("#vb").value = b.dataset.b; location.hash = "verify"; verify(); });
  $("#more").innerHTML = view.length > shown ? `<button id="mb">Show ${Math.min(200, view.length - shown)} more</button>` : "";
  if ($("#mb")) $("#mb").onclick = () => { shown += 200; render(); };
}

function rules() {
  $("#rules-list").innerHTML = D.reading_rules.map((x) => `<li>${esc(x)}</li>`).join("");
  const b = D.bottlenecks || [];
  $("#bottlenecks").innerHTML = (Array.isArray(b) ? b : Object.entries(b).map(([k, v]) => `${k}: ${typeof v === "string" ? v : JSON.stringify(v)}`))
    .map((x) => `<li>${esc(typeof x === "string" ? x : JSON.stringify(x))}</li>`).join("") || "<li>none recorded</li>";
}

// ---------- toolbox: paired-design power / MDE (normal approximation) ----------
function qnorm(p) { // Acklam
  const a = [-39.69683028665376, 220.9460984245205, -275.9285104469687, 138.357751867269, -30.66479806614716, 2.506628277459239],
    b = [-54.47609879822406, 161.5858368580409, -155.6989798598866, 66.80131188771972, -13.28068155288572],
    c = [-0.007784894002430293, -0.3223964580411365, -2.400758277161838, -2.549732539343734, 4.374664141464968, 2.938163982698783],
    d = [0.007784695709041462, 0.3224671290700398, 2.445134137142996, 3.754408661907416];
  const pl = 0.02425; let q, r;
  if (p < pl) { q = Math.sqrt(-2 * Math.log(p)); return (((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1); }
  if (p > 1 - pl) { q = Math.sqrt(-2 * Math.log(1 - p)); return -(((((c[0] * q + c[1]) * q + c[2]) * q + c[3]) * q + c[4]) * q + c[5]) / ((((d[0] * q + d[1]) * q + d[2]) * q + d[3]) * q + 1); }
  q = p - 0.5; r = q * q; return (((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5]) * q / (((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1);
}
function pnorm(z) { return 0.5 * (1 + erf(z / Math.SQRT2)); }
function erf(x) { const t = 1 / (1 + 0.3275911 * Math.abs(x)); const y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x); return x >= 0 ? y : -y; }
function toolbox() {
  const go = () => {
    const sd = +$("#psd").value, n = +$("#pn").value, ses = +$("#pses").value, al = +$("#palpha").value, pw = +$("#ppow").value;
    const za = qnorm(1 - al / 2), zb = qnorm(pw), se = sd / Math.sqrt(n);
    const mde = (za + zb) * se, need = Math.ceil(((za + zb) * sd / ses) ** 2), power = pnorm(ses / se - za);
    $("#pout").textContent = `standard error        ${se.toFixed(4)}\nMDE at ${Math.round(pw * 100)}% power      ${mde.toFixed(4)}\n` +
      `power at SESOI        ${(100 * power).toFixed(1)}%\nn needed for SESOI    ${need}\n` +
      `decidable?            ${mde <= ses ? "YES (MDE ≤ SESOI)" : "NO: an UNDERPOWERED tie is a design failure, not a result"}`;
  };
  ["#psd", "#pn", "#pses", "#palpha", "#ppow"].forEach((s) => $(s).addEventListener("input", go)); go();
}

// ---------- in-browser integrity check ----------
async function sha256(buf) { const h = await crypto.subtle.digest("SHA-256", buf); return [...new Uint8Array(h)].map((b) => b.toString(16).padStart(2, "0")).join(""); }
async function getText(u) { const r = await fetch(u); if (!r.ok) throw new Error(r.status); return r.text(); }
function verifyUI() { $("#vgo").onclick = verify; $("#vb").addEventListener("keydown", (e) => { if (e.key === "Enter") verify(); }); }
async function verify() {
  const b = $("#vb").value.trim(), out = $("#vout"), row = rows.find((r) => r.bundle === b);
  const log = (s) => { out.textContent += s + "\n"; };
  out.textContent = "";
  if (!b) return log("enter a bundle name");
  log(`bundle   ${b}`);
  if (row) log(`seal     ${row.seal || "none"} (${row.seal_verdict || "no seal"})  sealed ${row.sealed_at || "?"}`);
  let list = [];
  try {
    const t = await getText(RAW + b + "/SHA256SUMS");
    list = t.split("\n").filter((l) => l.trim()).map((l) => { const [h, ...p] = l.trim().split(/\s+/); return [p.join(" ").replace(/^\*|^\.\//, ""), h]; });
    log(`listing  SHA256SUMS, ${list.length} files`);
  } catch {
    for (const m of ["MANIFEST.json", "manifest.json"]) {
      try {
        const j = JSON.parse(await getText(RAW + b + "/" + m));
        const f = j.files || j.artifacts || j;
        list = Array.isArray(f) ? f.map((x) => [x.path || x.name || x.file, x.sha256 || x.hash]) : Object.entries(f).map(([k, v]) => [k, typeof v === "string" ? v : v.sha256]);
        list = list.filter(([p, h]) => p && /^[0-9a-f]{64}$/.test(h || ""));
        log(`listing  ${m}, ${list.length} files`); break;
      } catch { }
    }
  }
  if (!list.length) return log("no SHA256SUMS or parsable manifest found; run the bundle's own verifier instead");
  let withdrawn = {};
  try { (JSON.parse(await getText(RAW + b + "/SOURCE_WITHDRAWN.json")).files || []).forEach((f) => withdrawn[f.path] = f.sha256); log(`withdrawn ${Object.keys(withdrawn).length} engine-source files (hash-committed, not public)`); } catch { }
  let ok = 0, bad = 0, wd = 0, miss = 0; const cap = 400;
  for (const [p, h] of list.slice(0, cap)) {
    try {
      const r = await fetch(RAW + b + "/" + p.split("/").map(encodeURIComponent).join("/"));
      if (!r.ok) { if (withdrawn[p] === h) wd++; else { miss++; log(`MISSING  ${p}`); } continue; }
      const got = await sha256(await r.arrayBuffer());
      if (got === h) ok++; else { bad++; log(`MISMATCH ${p}`); }
    } catch (e) { miss++; log(`ERROR    ${p} ${e}`); }
    if ((ok + bad + wd + miss) % 25 === 0) log(`… ${ok + bad + wd + miss}/${Math.min(cap, list.length)}`);
  }
  if (list.length > cap) log(`(checked first ${cap} of ${list.length}; run verify_all.py for the rest)`);
  log(`\nfiles    ${ok} match, ${bad} mismatch, ${wd} withdrawn-and-committed, ${miss} missing`);
  try {
    const mr = (await getText(RAW + b + "/MERKLE_ROOT.txt")).trim().split(/\s+/)[0];
    log(`merkle   bundle ${mr}`);
    if (row && row.merkle) log(`         seal   ${row.merkle}  ${mr === row.merkle ? "MATCH" : "DIFFERENT (see the bundle notes / seal history)"}`);
  } catch { log("merkle   no MERKLE_ROOT.txt"); }
  log(bad || miss ? "\nRESULT   FAILED integrity check" : "\nRESULT   file integrity OK (this does not test whether the claim is true)");
  log(`full     python3 -I bundles/${b}/verify_offline.py bundles/${b}`);
}

function latest() {
  const s = rows.filter((r) => r.sealed_at && r.seal).sort((a, b) => (a.sealed_at < b.sealed_at ? 1 : -1)).slice(0, 24);
  const day = (t) => t.slice(0, 10);
  let last = "", html = "";
  for (const r of s) {
    if (day(r.sealed_at) !== last) { last = day(r.sealed_at); html += `<h3>${last}</h3>`; }
    html += `<div class="item" style="animation-delay:${(html.match(/class="item"/g) || []).length * 70}ms"><span class="pill c-${r.class}">${r.class}</span> <b>${esc(r.id)}</b>
      <span class="note">${esc(r.seal)} · ${esc(r.sealed_at.slice(11, 16))}Z</span>
      <div class="v">${esc(r.verdict) || "—"}</div>
      ${r.on_github ? `<a href="${TREE}${esc(r.bundle)}" target="_blank" rel="noopener">evidence</a> · <a href="#verify" data-b="${esc(r.bundle)}">verify in browser</a>` : `<span class="note">not yet mirrored to GitHub</span>`}</div>`;
  }
  $("#latest-list").innerHTML = html;
  $("#latest-list").querySelectorAll("a[data-b]").forEach((a) => a.onclick = () => { $("#vb").value = a.dataset.b; setTimeout(verify, 0); });
}

function ticker() {
  const s = rows.filter((r) => r.sealed_at && r.seal).sort((a, b) => (a.sealed_at < b.sealed_at ? 1 : -1)).slice(0, 30);
  const one = s.map((r) => `<span><b>${esc(r.seal)}</b> ${esc(r.id)} · ${esc(r.class)} · ${esc(r.sealed_at.slice(0, 16).replace("T", " "))}Z</span>`).join("");
  $("#ticker").innerHTML = one + one;
  const newest = s[0];
  const h = newest ? Math.round((Date.now() - Date.parse(newest.sealed_at)) / 36e5) : null;
  $("#pulse-text").textContent = newest ? `newest seal ${newest.seal} · ${newest.id} · ${h < 1 ? "under an hour" : h + " h"} ago · data built ${D.generated_at.slice(0, 16).replace("T", " ")}Z` : "no seals";
}

function repos() {
  fetch("repos.json").then((r) => r.ok ? r.json() : []).then((rs) => {
    const draw = () => {
      const q = ($("#rq").value || "").toLowerCase();
      const v = rs.filter((r) => !q || `${r.name} ${r.description || ""}`.toLowerCase().includes(q)).slice(0, 40);
      let last = "", html = "";
      v.forEach((r, i) => {
        const d = r.created_at.slice(0, 10);
        if (d !== last) { last = d; html += `<h3>${d}</h3>`; }
        html += `<div class="item" style="animation-delay:${i * 40}ms"><b><a href="${esc(r.html_url)}" target="_blank" rel="noopener">${esc(r.name)}</a></b>
          <span class="note">created ${esc(r.created_at.slice(0, 16).replace("T", " "))}Z · updated ${esc((r.pushed_at || "").slice(0, 10))}</span>
          <div class="v">${esc(r.description || "")}</div>${r.homepage ? `<a href="${esc(r.homepage)}" target="_blank" rel="noopener">site</a>` : ""}</div>`;
      });
      $("#repo-list").innerHTML = html || "<p class=note>repo feed unavailable</p>";
    };
    $("#rq").addEventListener("input", draw); draw();
    $("#pulse-text").textContent += ` · ${rs.length} public repos`;
  }).catch(() => { $("#repo-list").innerHTML = "<p class=note>repo feed unavailable</p>"; });
}
