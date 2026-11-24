/* BusinessSimplifier Lead CRM — front-end */
"use strict";

let CSRF = "";
let CURRENT_STATUS = "";
let CURRENT_SEARCH = "";
let CURRENT_VIEW = "dashboard";
let CURRENT_LEADS = [];
let DRAWER = null;
let POLL = null;

const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

function esc(s) {
  return String(s ?? "").replace(/[&<>"']/g, c =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

function toast(msg, ms = 2600) {
  const t = $("#toast");
  t.textContent = msg;
  t.hidden = false;
  clearTimeout(t._t);
  t._t = setTimeout(() => { t.hidden = true; }, ms);
}

async function api(path, opts = {}) {
  const o = { method: opts.method || "GET", headers: { ...(opts.headers || {}) } };
  if (opts.body !== undefined) {
    o.body = JSON.stringify(opts.body);
    o.headers["Content-Type"] = "application/json";
  }
  if (o.method !== "GET") o.headers["X-CSRF-Token"] = CSRF;
  const r = await fetch(path, o);
  if (r.status === 401) { showLogin(); throw new Error("Session expired"); }
  if (!r.ok) {
    let d = null;
    try { d = await r.json(); } catch (_) {}
    throw new Error((d && d.detail) || `Request failed (${r.status})`);
  }
  const ct = r.headers.get("content-type") || "";
  return ct.includes("json") ? r.json() : r.text();
}

/* ---------------- auth ---------------- */
function showLogin() {
  if (POLL) { clearInterval(POLL); POLL = null; }
  $("#app").hidden = true;
  $("#login").hidden = false;
  $("#pw").value = "";
  setTimeout(() => $("#pw").focus(), 50);
}

function enterApp() {
  $("#login").hidden = true;
  $("#app").hidden = false;
  loadCategories();
  loadStats();
  loadLeads();
  switchView("dashboard");
}

$("#loginForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const btn = $("#loginBtn");
  const err = $("#loginErr");
  err.hidden = true;
  btn.disabled = true;
  btn.textContent = "Checking…";
  try {
    const r = await fetch("/api/login", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ password: $("#pw").value })
    });
    const d = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(d.detail || "Login failed");
    CSRF = d.csrf;
    enterApp();
  } catch (ex) {
    err.textContent = ex.message;
    err.hidden = false;
  } finally {
    btn.disabled = false;
    btn.textContent = "Log in";
  }
});

$("#logoutBtn").addEventListener("click", async () => {
  try { await api("/api/logout", { method: "POST" }); } catch (_) {}
  showLogin();
});

/* ---------------- views ---------------- */
function switchView(v) {
  CURRENT_VIEW = v;
  $$(".nav-item").forEach(b => b.classList.toggle("active", b.dataset.view === v));
  $$(".view").forEach(s => { s.hidden = s.id !== `view-${v}`; });
  if (v === "dashboard") loadStats();
  if (v === "pipeline") loadLeads();
}
$$(".nav-item").forEach(b => b.addEventListener("click", () => switchView(b.dataset.view)));

/* ---------------- categories ---------------- */
async function loadCategories() {
  try {
    const cats = await api("/api/categories");
    const sel = $("#category");
    if (sel.options.length) return;
    sel.innerHTML = '<option value="">Choose a category…</option>' +
      cats.map(c => `<option value="${esc(c.key)}">${esc(c.label)}</option>`).join("");
  } catch (_) {}
}

/* ---------------- stats ---------------- */
async function loadStats() {
  try {
    const s = await api("/api/stats");
    const cards = [
      { n: s.total, l: "Total leads", cls: "accent" },
      { n: s.by_status.new || 0, l: "New" },
      { n: s.by_status.contacted || 0, l: "Contacted" },
      { n: s.by_status.booked || 0, l: "Booked" },
      { n: s.by_status.won || 0, l: "Won" },
    ];
    $("#stats").innerHTML = cards.map(c =>
      `<div class="stat ${c.cls || ""}"><div class="n">${c.n}</div><div class="l">${c.l}</div></div>`
    ).join("");
    $("#recent").innerHTML = s.recent.length
      ? s.recent.map(r => `<div class="recent-row"><div><span class="biz">${esc(r.name)}</span>
           <span class="m"> · ${esc(r.area || "")}</span></div>
           <span class="badge ${esc(r.status)}">${esc(r.status)}</span></div>`).join("")
      : `<p class="empty">No leads yet — try <b>Find Leads</b>.</p>`;
  } catch (_) {}
}

/* ---------------- find leads ---------------- */
$("#scrapeForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const btn = $("#runBtn");
  const area = $("#area").value.trim();
  const category = $("#category").value;
  if (!area || !category) { toast("Pick an area and a category"); return; }
  btn.disabled = true;
  btn.textContent = "Starting…";
  $("#jobPanel").hidden = false;
  $("#jobResult").innerHTML = "";
  $("#jobTitle").textContent = "Working…";
  $("#jobStage").textContent = "";
  $("#progressBar").style.width = "2%";
  try {
    const { job_id } = await api("/api/scrape", {
      method: "POST",
      body: {
        area, category,
        limit: parseInt($("#limit").value || "50", 10),
        enrich: $("#enrich").checked,
        deep: $("#deep").checked,
      },
    });
    pollJob(job_id);
  } catch (ex) {
    toast(ex.message, 4000);
    $("#jobStage").textContent = ex.message;
    btn.disabled = false;
    btn.textContent = "Run search";
  }
});

function pollJob(id) {
  if (POLL) clearInterval(POLL);
  POLL = setInterval(async () => {
    let j;
    try { j = await api(`/api/jobs/${id}`); } catch (ex) { clearInterval(POLL); POLL = null; return; }
    $("#progressBar").style.width = Math.max(2, j.progress || 0) + "%";
    $("#jobStage").textContent = j.stage || "";
    if (j.status === "done") {
      clearInterval(POLL); POLL = null;
      $("#jobTitle").textContent = "Done";
      $("#progressBar").style.width = "100%";
      $("#jobCount").textContent = `${j.count} found · ${j.saved} new`;
      $("#jobResult").innerHTML = `<div class="summary">
        <div><b>${j.count}</b>found</div>
        <div><b>${j.saved}</b>added to CRM</div>
        <div><b>${j.with_phone}</b>with phone</div>
        <div><b>${j.with_email}</b>with email</div></div>`;
      const btn = $("#runBtn"); btn.disabled = false; btn.textContent = "Run search";
      toast(`Saved ${j.saved} new lead${j.saved === 1 ? "" : "s"}`);
      loadStats();
      loadLeads();
    } else if (j.status === "error") {
      clearInterval(POLL); POLL = null;
      $("#jobTitle").textContent = "Couldn't finish";
      $("#jobStage").textContent = j.error || "Unknown error";
      $("#progressBar").style.width = "100%";
      const btn = $("#runBtn"); btn.disabled = false; btn.textContent = "Run search";
      toast("Search failed — see the message", 4000);
    }
  }, 1500);
}

/* ---------------- pipeline ---------------- */
const STATUS_LIST = ["", "new", "contacted", "replied", "booked", "won", "lost"];

function renderChips() {
  $("#statusChips").innerHTML = STATUS_LIST.map(s =>
    `<button class="chip ${CURRENT_STATUS === s ? "active" : ""}" data-s="${s}">${s === "" ? "All" : s}</button>`
  ).join("");
  $$("#statusChips .chip").forEach(c => c.addEventListener("click", () => {
    CURRENT_STATUS = c.dataset.s;
    renderChips();
    loadLeads();
  }));
}

let SEARCH_T = null;
$("#search").addEventListener("input", (e) => {
  clearTimeout(SEARCH_T);
  SEARCH_T = setTimeout(() => { CURRENT_SEARCH = e.target.value.trim(); loadLeads(); }, 300);
});

async function loadLeads() {
  if (CURRENT_VIEW !== "pipeline" && CURRENT_VIEW !== "dashboard") return;
  renderChips();
  try {
    const qs = new URLSearchParams();
    if (CURRENT_SEARCH) qs.set("search", CURRENT_SEARCH);
    if (CURRENT_STATUS) qs.set("status", CURRENT_STATUS);
    const leads = await api("/api/leads?" + qs.toString());
    CURRENT_LEADS = leads;
    const body = $("#leadsBody");
    body.innerHTML = leads.map(l => `
      <tr data-id="${l.id}">
        <td><span class="score ${l.lead_score >= 80 ? "hi" : ""}">${l.lead_score}</span></td>
        <td class="biz">${esc(l.name)}</td>
        <td>${esc(l.category || "")}</td>
        <td>${esc(l.area || "")}</td>
        <td>${esc(l.phone || "—")}</td>
        <td>${esc(l.email || "—")}</td>
        <td><span class="badge ${esc(l.status)}">${esc(l.status)}</span></td>
        <td>›</td>
      </tr>`).join("");
    $("#emptyMsg").hidden = leads.length > 0;
    $$("#leadsBody tr").forEach(tr => tr.addEventListener("click", () => openDrawer(tr.dataset.id)));
  } catch (_) {}
}

/* ---------------- drawer ---------------- */
async function openDrawer(id) {
  const lead = CURRENT_LEADS.find(l => String(l.id) === String(id));
  if (!lead) { toast("Lead not found"); return; }
  DRAWER = lead;
  $("#dName").textContent = lead.name;
  $("#dMeta").textContent = [lead.category, lead.area].filter(Boolean).join(" · ");
  const acts = [];
  if (lead.phone) acts.push(`<a href="https://wa.me/${esc(lead.phone.replace(/[^0-9]/g, ""))}" target="_blank" rel="noopener">WhatsApp</a>`);
  if (lead.email) acts.push(`<a href="mailto:${esc(lead.email)}">Email</a>`);
  if (lead.website) acts.push(`<a href="${esc(lead.website)}" target="_blank" rel="noopener">Website</a>`);
  if (lead.osm_url) acts.push(`<a href="${esc(lead.osm_url)}" target="_blank" rel="noopener">Map listing</a>`);
  if (lead.phone) acts.push(`<a href="tel:${esc(lead.phone)}">Call</a>`);
  $("#dActions").innerHTML = acts.join("");
  $("#dStatus").innerHTML = STATUS_LIST.slice(1).map(s =>
    `<button class="chip ${lead.status === s ? "active" : ""}" data-s="${s}">${s}</button>`).join("");
  $$("#dStatus .chip").forEach(c => c.addEventListener("click", () => {
    DRAWER.status = c.dataset.s;
    $$("#dStatus .chip").forEach(x => x.classList.toggle("active", x.dataset.s === c.dataset.s));
  }));
  $("#dNotes").value = lead.notes || "";
  $("#drawer").hidden = false;
}

function closeDrawer() { $("#drawer").hidden = true; DRAWER = null; }
$("#drawerClose").addEventListener("click", closeDrawer);
$("#drawerBack").addEventListener("click", closeDrawer);

$("#dSave").addEventListener("click", async () => {
  if (!DRAWER) return;
  try {
    await api(`/api/leads/${DRAWER.id}`, {
      method: "PATCH",
      body: { status: DRAWER.status, notes: $("#dNotes").value },
    });
    toast("Saved");
    closeDrawer();
    loadLeads();
    loadStats();
  } catch (ex) { toast(ex.message, 3500); }
});

$("#dDelete").addEventListener("click", async () => {
  if (!DRAWER) return;
  if (!confirm(`Delete "${DRAWER.name}"? This can't be undone.`)) return;
  try {
    await api(`/api/leads/${DRAWER.id}`, { method: "DELETE" });
    toast("Deleted");
    closeDrawer();
    loadLeads();
    loadStats();
  } catch (ex) { toast(ex.message, 3500); }
});

/* ---------------- boot ---------------- */
(async function boot() {
  try {
    const s = await api("/api/session");
    if (s.authed) { CSRF = s.csrf; enterApp(); }
    else showLogin();
  } catch (_) { showLogin(); }
})();
