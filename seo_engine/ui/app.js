"use strict";

const $ = (id) => document.getElementById(id);
let ownerToken = sessionStorage.getItem("seo-engine-owner-token") || "";
let currentReport = null;
let isRunning = false;
let signinAttempt = "";

function say(id, message, kind = "") {
  const node = $(id);
  node.textContent = message;
  node.dataset.kind = kind;
}

async function api(path, options = {}) {
  const response = await fetch(path, {
    ...options,
    headers: { "Authorization": `Bearer ${ownerToken}`, "Accept": "application/json", ...(options.body ? { "Content-Type": "application/json" } : {}) },
    cache: "no-store",
  });
  const data = await response.json().catch(() => ({}));
  if (!response.ok) {
    const error = data.message || data.error || `Request failed (HTTP ${response.status})`;
    if (response.status === 401) lock();
    throw new Error(error);
  }
  return data;
}

function lock() {
  ownerToken = "";
  currentReport = null;
  signinAttempt = "";
  sessionStorage.removeItem("seo-engine-owner-token");
  $("owner-token").value = "";
  $("ai-key").value = "";
  $("jev-key").value = "";
  $("approve-jev").checked = false;
  $("workspace").hidden = true;
  $("unlock").hidden = false;
  $("lock-button").hidden = true;
  $("auth-state").textContent = "LOCKED";
  $("auth-state").classList.remove("ready");
  $("start-signin").hidden = false;
}

async function unlock() {
  const value = $("owner-token").value.trim() || ownerToken;
  if (!value) return say("unlock-message", "Enter the dashboard token.", "error");
  ownerToken = value;
  $("unlock-button").disabled = true;
  say("unlock-message", "Checking access…");
  try {
    const config = await api("/v1/ui/config");
    sessionStorage.setItem("seo-engine-owner-token", ownerToken);
    $("owner-token").value = "";
    $("unlock").hidden = true;
    $("workspace").hidden = false;
    $("lock-button").hidden = false;
    $("auth-state").textContent = "OWNER ACCESS";
    $("auth-state").classList.add("ready");
    const byokOption = $("ai-mode").querySelector('option[value="byok"]');
    byokOption.disabled = !config.byok_configured;
    if (!config.opencode_configured) {
      say("connection-message", "OpenCode is not configured on this Python server. SEO-only mode is available.", "error");
      $("ai-mode").value = "off";
    } else {
      say("connection-message", "OpenCode is ready to check. One-time key mode defaults to the OpenAI API unless the server owner configures another compatible endpoint.");
    }
    updateMode();
  } catch (error) {
    if (ownerToken) lock();
    say("unlock-message", error.message, "error");
  } finally {
    $("unlock-button").disabled = false;
  }
}

function updateMode() {
  const mode = $("ai-mode").value;
  $("opencode-field").hidden = mode !== "opencode";
  $("byok-field").hidden = mode !== "byok";
  $("ai-approval-line").hidden = mode === "off";
  $("research-line").hidden = mode !== "opencode";
  if (mode !== "opencode") $("include-web-research").checked = false;
  $("paid-approval-line").hidden = mode !== "byok";
  $("check-connection").disabled = mode !== "opencode";
  if (mode === "off") $("approve-ai").checked = false;
  if (mode !== "byok") { $("ai-key").value = ""; $("ai-model").value = ""; $("approve-paid").checked = false; }
}

async function checkConnection() {
  $("check-connection").disabled = true;
  $("connection-pill").textContent = "CHECKING";
  say("connection-message", "Checking OpenCode access without using model tokens…");
  try {
    const status = await api("/v1/ui/connection");
    $("connection-pill").textContent = status.status === "connected" ? "CONNECTED" : "UNAVAILABLE";
    $("connection-pill").className = `pill ${status.status === "connected" ? "good" : "bad"}`;
    say("connection-message", status.message, status.status === "connected" ? "good" : "error");
    const modelSelect = $("opencode-model");
    const previous = modelSelect.value;
    modelSelect.replaceChildren(make("option", "", status.models?.length ? "Choose a model" : "Sign in to see models"));
    modelSelect.firstChild.value = "";
    for (const model of status.models || []) {
      const option = make("option", "", `${model.name} (${model.id})`);
      option.value = model.id;
      modelSelect.append(option);
    }
    modelSelect.disabled = !status.models?.length;
    $("start-signin").hidden = status.status === "connected";
    if (status.status === "connected") $("signin-flow").hidden = true;
    if ([...modelSelect.options].some((option) => option.value === previous)) modelSelect.value = previous;
  } catch (error) {
    $("start-signin").hidden = false;
    $("connection-pill").textContent = "UNAVAILABLE";
    $("connection-pill").className = "pill bad";
    say("connection-message", error.message, "error");
  } finally {
    $("check-connection").disabled = $("ai-mode").value !== "opencode";
  }
}

async function startSignin() {
  $("start-signin").disabled = true;
  say("connection-message", "Starting ChatGPT device-code sign-in…");
  try {
    const result = await api("/v1/ui/opencode/signin", { method: "POST" });
    signinAttempt = result.attempt_id;
    $("signin-link").href = result.url;
    $("signin-instructions").textContent = result.instructions;
    $("signin-flow").hidden = false;
    say("connection-message", "Open the authorization link, enter the code shown above, then check sign-in.");
  } catch (error) {
    say("connection-message", error.message, "error");
  } finally {
    $("start-signin").disabled = false;
  }
}

async function checkSignin() {
  if (!signinAttempt) return;
  $("check-signin").disabled = true;
  try {
    const result = await api(`/v1/ui/opencode/signin/${encodeURIComponent(signinAttempt)}`);
    if (result.status === "connected") {
      $("signin-flow").hidden = true;
      signinAttempt = "";
      await checkConnection();
    } else {
      say("connection-message", `Sign-in status: ${result.status}. Complete the authorization and check again.`);
    }
  } catch (error) {
    say("connection-message", error.message, "error");
  } finally {
    $("check-signin").disabled = false;
  }
}

function make(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined && text !== null) node.textContent = String(text);
  return node;
}

function renderReport(report) {
  currentReport = report;
  $("result").hidden = false;
  $("review").hidden = false;
  $("result-status").textContent = String(report.analysis.status || "UNKNOWN").toUpperCase();
  const meta = $("result-meta");
  meta.replaceChildren();
  for (const [label, value] of [
    ["TARGET", report.product.url],
    ["PAGE SAMPLE", `${report.analysis.coverage?.attempted ?? 0} attempted · ${report.analysis.coverage?.extracted ?? 0} extracted`],
    ["OBSERVED TASKS", report.analysis.observed_task_count],
    ["COLLECTED", report.analysis.collected_at],
  ]) {
    const item = make("div", "meta-item");
    item.append(make("small", "", label), make("strong", "", value || "Unavailable"));
    meta.append(item);
  }
  const list = $("task-list");
  list.replaceChildren();
  if (!report.analysis.tasks.length) list.append(make("p", "empty-state", "No supported fix tasks appeared in this one-page sample. Review coverage before drawing a conclusion."));
  for (const [index, task] of report.analysis.tasks.entries()) {
    const article = make("article", "task");
    const head = make("div", "task-head");
    head.append(make("span", "task-number", String(index + 1).padStart(2, "0")), make("h3", "", task.title || task.rule_id));
    head.append(make("span", `severity severity-${task.priority}`, String(task.priority || "review").toUpperCase()));
    article.append(head);
    article.append(make("p", "task-fix", task.proposed_fix || "Inspect this finding before changing the site."));
    const evidence = task.evidence?.[0];
    article.append(make("div", "task-evidence", `RULE ${task.rule_id} · ${task.affected_urls?.[0] || "URL unavailable"} · ${evidence?.observed_at || "date unavailable"}`));
    article.append(make("div", "task-validation", `VERIFY  ${task.validation || "Recheck the affected page."}`));
    list.append(article);
  }
  const keywords = report.keywords || {};
  const keywordList = $("keyword-list");
  keywordList.replaceChildren();
  if (!keywords.candidates?.length) keywordList.append(make("p", "fine-print", "No useful on-page phrase was extracted in this sample. Check the page headings and product description."));
  for (const row of keywords.candidates || []) {
    const item = make("p", "fine-print", `${row.phrase} · unmeasured candidate · `);
    const url = row.source_urls?.[0];
    if (url) {
      const link = make("a", "", "source page");
      link.href = url;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      item.append(link);
    }
    keywordList.append(item);
  }
  const jev = report.jev || {};
  $("jev-results").hidden = jev.status === "not_requested";
  const jevList = $("jev-list");
  jevList.replaceChildren();
  if (jev.status === "complete") {
    const labels = { page_type: "Page type", intent: "Search intent", helpfulness: "Helpfulness", specificity: "Specificity", citable: "AI citability", trust: "Trust signals", title_fit: "Title fit", meta_fit: "Description fit" };
    for (const [key, answer] of Object.entries(jev.judgments || {})) {
      const rubric = jev.rubrics?.[key];
      const description = answer.type === "choice" ? rubric?.[answer.value] : Array.isArray(rubric) ? rubric[Math.min(rubric.length - 1, Math.max(0, Math.round(answer.raw)))] : "";
      const value = answer.type === "choice" ? answer.value : `${Math.round((answer.value || 0) * 100)} / 100`;
      jevList.append(make("p", "fine-print", `${labels[key] || key}: ${value} · ${answer.band || "review"}${typeof description === "string" ? ` · ${description}` : ""}`));
    }
    jevList.append(make("p", "fine-print", `Model: ${jev.usage?.model_returned || jev.source?.model_requested || "not reported"} · Input tokens: ${jev.usage?.input_tokens ?? "not reported"}`));
  } else if (jev.status !== "not_requested") {
    jevList.append(make("p", "fine-print", `Jev unavailable: ${jev.message || "No judgment returned"}. The observed page audit is still available.`));
  }
  const research = report.research || {};
  $("research-results").hidden = research.status === "not_requested";
  const researchList = $("research-list");
  researchList.replaceChildren();
  if (research.status === "unavailable") researchList.append(make("p", "fine-print", research.message || "Web search was unavailable."));
  if (research.status === "no_results") researchList.append(make("p", "fine-print", "The one web search returned no usable results."));
  for (const row of research.results || []) {
    const item = make("p", "fine-print");
    const link = make("a", "", row.title || row.url);
    link.href = row.url;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    item.append(link, document.createTextNode(` — ${row.snippet || "No snippet"}`));
    researchList.append(item);
  }
  const ai = report.ai || {};
  $("ai-text").textContent = ai.status === "complete" ? ai.text : ai.message || "No AI explanation was requested.";
  const usage = ai.usage || {};
  const usageText = ai.status === "complete"
    ? `Provider: ${ai.provider || "unknown"} · Model: ${typeof ai.model === "object" ? `${ai.model.providerID}/${ai.model.id}` : ai.model || "not reported"} · Tokens: ${usage.input ?? usage.prompt_tokens ?? "not reported"} in / ${usage.output ?? usage.completion_tokens ?? "not reported"} out · Cost: ${ai.cost_usd ?? "not reported"}`
    : `AI status: ${ai.status || "unavailable"}. The observed SEO tasks remain available for human review.`;
  $("ai-usage").textContent = usageText;
  const limits = $("limit-list");
  limits.replaceChildren();
  for (const item of report.analysis.limitations || []) limits.append(make("p", "", typeof item === "string" ? item : JSON.stringify(item)));
  say("review-message", "Review the evidence, then approve the report for handoff or request changes.");
  $("result").scrollIntoView({ behavior: "smooth", block: "start" });
}

async function run(event) {
  event.preventDefault();
  if (isRunning) return;
  if (!$("run-form").reportValidity()) return;
  const mode = $("ai-mode").value;
  const payload = {
    name: $("product-name").value,
    url: $("site-url").value,
    business: $("business").value,
    region: $("region").value,
    ai_mode: mode,
    approve_live_fetch: $("approve-fetch").checked,
    approve_ai_send: mode !== "off" && $("approve-ai").checked,
    include_web_research: mode === "opencode" && $("include-web-research").checked,
  };
  if ($("jev-key").value.trim()) {
    payload.jev_key = $("jev-key").value;
    payload.approve_jev_api = $("approve-jev").checked;
  }
  if (mode === "byok") {
    payload.ai_key = $("ai-key").value;
    payload.ai_model = $("ai-model").value;
    payload.approve_paid_api = $("approve-paid").checked;
  }
  if (mode === "opencode") {
    payload.opencode_model = $("opencode-model").value;
    if (!payload.opencode_model) return say("run-message", "Sign in and choose an OpenCode model before running AI analysis.", "error");
  }
  if (!payload.approve_live_fetch) return say("run-message", "Approve the public website fetch to continue.", "error");
  if (mode !== "off" && !payload.approve_ai_send) return say("run-message", "Approve sending the bounded findings to your AI service.", "error");
  if (mode === "byok" && !payload.approve_paid_api) return say("run-message", "Approve one possible paid API request.", "error");
  if (payload.jev_key && !payload.approve_jev_api) return say("run-message", "Approve one TypeSafe Jev request to continue.", "error");
  isRunning = true;
  $("run-button").disabled = true;
  $("run-button").textContent = "Analyzing…";
  $("result").hidden = true;
  $("review").hidden = true;
  currentReport = null;
  say("run-message", "Fetching one public page. This may take up to a minute…");
  try {
    const report = await api("/v1/ui/run", { method: "POST", body: JSON.stringify(payload) });
    $("ai-key").value = "";
    $("jev-key").value = "";
    $("approve-jev").checked = false;
    say("run-message", "Analysis complete. Review the evidence below.", "good");
    renderReport(report);
  } catch (error) {
    $("ai-key").value = "";
    $("jev-key").value = "";
    $("approve-jev").checked = false;
    say("run-message", error.message, "error");
  } finally {
    isRunning = false;
    $("run-button").disabled = false;
    $("run-button").textContent = "Run analysis ↗";
  }
}

async function review(decision) {
  if (!currentReport) return;
  const feedback = $("review-feedback").value;
  $("approve-button").disabled = true;
  $("changes-button").disabled = true;
  try {
    const data = await api("/v1/ui/review", { method: "POST", body: JSON.stringify({ run_id: currentReport.run_id, decision, feedback }) });
    currentReport.review = data.review;
    if (currentReport.evaluation) currentReport.evaluation.human_verdict = data.review.status;
    say("review-message", decision === "approved_for_handoff" ? "Approved for handoff. No code or content was changed." : "Changes requested. Your feedback is attached to this preview run.", "good");
  } catch (error) {
    say("review-message", error.message, "error");
  } finally {
    $("approve-button").disabled = false;
    $("changes-button").disabled = false;
  }
}

function download() {
  if (!currentReport) return;
  const blob = new Blob([JSON.stringify(currentReport, null, 2)], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = `seo-engine-${currentReport.run_id}.json`;
  link.click();
  URL.revokeObjectURL(url);
}

$("unlock-button").addEventListener("click", unlock);
$("owner-token").addEventListener("keydown", (event) => { if (event.key === "Enter") unlock(); });
$("lock-button").addEventListener("click", lock);
$("ai-mode").addEventListener("change", updateMode);
$("check-connection").addEventListener("click", checkConnection);
$("start-signin").addEventListener("click", startSignin);
$("check-signin").addEventListener("click", checkSignin);
$("run-form").addEventListener("submit", run);
$("approve-button").addEventListener("click", () => review("approved_for_handoff"));
$("changes-button").addEventListener("click", () => review("needs_changes"));
$("download-button").addEventListener("click", download);
if (ownerToken) unlock();
