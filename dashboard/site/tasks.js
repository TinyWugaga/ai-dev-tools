// 待辦任務區：採納的建議卡自動建一筆待辦（db tasks/<key>，state draft），Tiny 接受後由執行排程開 draft PR。
// 頁面只寫 draft／accepted／rejected 與 note；running、pr_open、done、failed 由執行排程回寫（第三階段）。
// 卡片內容存成快照，因為 data.json 只保留 60 天。
window.radarTasks = (() => {
  const $ = (id) => document.getElementById(id);
  const esc = (s) =>
    String(s ?? "").replace(
      /[&<>"']/g,
      (c) =>
        ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c],
    );
  const href = (u) => (/^https:\/\//i.test(u || "") ? esc(u) : "");
  const docId = (k) => k.replace(/[^a-z0-9_-]/gi, "_");
  const STATE = {
    draft: "待確認",
    accepted: "已接受，等排程",
    running: "執行中",
    pr_open: "PR 待審",
    failed: "失敗",
    done: "已完成",
    rejected: "已退回",
  };
  const OPEN = ["draft", "accepted", "running", "pr_open", "failed"];

  let db = null,
    days = [],
    disp = {},
    tasks = {},
    tasksReady = false,
    dispReady = false,
    dataReady = false,
    dirty = false;
  const notes = {},
    busy = new Set();

  const now = () => new Date().toISOString();

  function latestCard(k) {
    for (let i = days.length - 1; i >= 0; i--) {
      const c = (days[i].cards || []).find((x) => x.key === k);
      if (c) return { c, date: days[i].date };
    }
    return null;
  }

  async function create(k) {
    busy.add(k);
    try {
      const ref = db.doc("tasks/" + docId(k));
      const s = await ref.get();
      if (s.exists) return;
      const hit = latestCard(k),
        c = hit ? hit.c : {};
      await ref.set({
        key: k,
        card_date: hit ? hit.date : null,
        title: c.title || k,
        kind: c.kind || null,
        urgency: c.urgency || null,
        intents: c.intents || [],
        evidence_source: c.evidence_source || null,
        evidence_current: c.evidence_current || null,
        reasoning: c.reasoning || null,
        suggested_change: c.suggested_change || null,
        missing_card: !hit,
        note: "",
        state: "draft",
        created_at: now(),
        updated_at: now(),
        accepted_at: null,
        run_id: null,
        started_at: null,
        pr_url: null,
        branch: null,
        error: null,
        waits_on_pr: null,
      });
    } catch (e) {
      say("建立待辦失敗：" + (e && e.message ? e.message : e));
    } finally {
      busy.delete(k);
    }
  }

  async function drop(k) {
    busy.add(k);
    try {
      const ref = db.doc("tasks/" + docId(k));
      const s = await ref.get();
      if (s.exists && s.data().state === "draft") await ref.delete();
    } catch (e) {
      say("移除草稿失敗：" + (e && e.message ? e.message : e));
    } finally {
      busy.delete(k);
    }
  }

  function reconcile() {
    if (!db || !tasksReady || !dispReady || !dataReady) return;
    Object.values(disp).forEach((d) => {
      if (d.state === "adopted" && !tasks[d.key] && !busy.has(d.key)) create(d.key);
    });
    Object.values(tasks).forEach((t) => {
      const d = disp[t.key];
      if (t.state === "draft" && (!d || d.state !== "adopted") && !busy.has(t.key)) drop(t.key);
    });
  }

  function say(t) {
    const n = $("tasknote");
    if (n) n.textContent = t;
  }

  function item(t) {
    const k = esc(t.key),
      st = t.state,
      pr = href(t.pr_url),
      on = db && !busy.has(t.key) ? "" : "disabled";
    const wait = OPEN.includes(st) && Number.isInteger(t.waits_on_pr) ? t.waits_on_pr : null;
    const chips = [
      STATE[st] || st,
      t.card_date ? "卡片 " + t.card_date : null,
      t.kind,
      ...(t.intents || []).map((i) => "intent " + i),
    ].filter(Boolean);
    let acts = "";
    if (st === "draft")
      acts = `<button type="button" class="yes" data-task="accept" data-k="${k}" ${on}>接受，交給 AI 開 PR</button><button type="button" data-task="reject" data-k="${k}" ${on}>退回</button>`;
    else if (st === "accepted")
      acts = `<button type="button" data-task="back" data-k="${k}" ${on}>改回待確認</button>`;
    else if (st === "failed")
      acts = `<button type="button" class="yes" data-task="accept" data-k="${k}" ${on}>重新接受</button><button type="button" data-task="reject" data-k="${k}" ${on}>退回</button>`;
    else if (st === "rejected")
      acts = `<button type="button" data-task="reopen" data-k="${k}" ${on}>改回待確認</button>`;
    const note =
      st === "draft" || st === "failed"
        ? `<label class="tnote"><span>補充指示（選填，接受時一起送出）</span><textarea data-note="${k}" rows="2">${esc(
            notes[t.key] ?? t.note ?? "",
          )}</textarea></label>`
        : t.note
        ? `<p class="muted"><b>補充指示：</b>${esc(t.note)}</p>`
        : "";
    return `<li class="task"><div class="top"><b>${esc(t.title)}</b>${
      pr ? `<a href="${pr}" target="_blank" rel="noopener">PR</a>` : ""
    }</div><div class="chips">${
      wait ? `<span class="chip risk">等待 PR ${wait} 完成</span>` : ""
    }${chips.map((x) => `<span class="chip">${esc(x)}</span>`).join("")}</div>${
      t.error ? `<p class="terr">失敗原因：${esc(t.error)}</p>` : ""
    }${t.missing_card ? `<p class="muted">data.json 已找不到這張卡，只有 key。</p>` : ""}<details><summary>建議內容</summary><div class="ev"><div class="box cut"><b>來源證據</b>${esc(
      t.evidence_source,
    )}</div><div class="box cut"><b>目前設定</b>${esc(t.evidence_current)}</div></div>${
      t.reasoning ? `<p><b>理由：</b>${esc(t.reasoning)}</p>` : ""
    }${t.suggested_change ? `<pre>${esc(t.suggested_change)}</pre>` : ""}</details>${note}${
      acts ? `<div class="acts">${acts}</div>` : ""
    }</li>`;
  }

  const head = (title, extra) =>
    `<i class="tr" aria-hidden="true"></i><div class="bar"><span class="dot"></span><span class="dot"></span><h2>${title}</h2>${
      extra ? `<span class="mono" style="margin-left:auto;font-size:12px">${extra}</span>` : ""
    }</div>`;

  function render() {
    const box = $("tasks"),
      done = $("taskdone");
    if (!box) return;
    if (box.contains(document.activeElement) && document.activeElement.tagName === "TEXTAREA") {
      dirty = true;
      return;
    }
    dirty = false;
    const all = Object.values(tasks).sort((a, b) =>
      OPEN.indexOf(a.state) - OPEN.indexOf(b.state) || String(b.created_at).localeCompare(String(a.created_at)),
    );
    const open = all.filter((t) => OPEN.includes(t.state)),
      closed = all.filter((t) => !OPEN.includes(t.state));
    const count = (s) => all.filter((t) => t.state === s).length;
    const n = $("taskn");
    if (n) n.textContent = count("draft") ? String(count("draft")) : "";
    const body = !db
      ? '<p class="muted" style="margin:0">待辦離線：只有在 claude.ai 上才讀得到。</p>'
      : open.length
      ? `<ul class="tlist">${open.map(item).join("")}</ul>`
      : '<p class="muted" style="margin:0">目前沒有進行中的待辦。在每日報告採納建議卡，這裡就會出現。</p>';
    box.innerHTML = `${head(
      "待辦任務",
      `待確認 ${count("draft")} · 已接受 ${count("accepted")} · PR 待審 ${count("pr_open")}`,
    )}<div class="pend"><p class="muted" style="margin:0">採納的卡會自動出現在這裡。按「接受」後，執行排程會開 draft PR；merge、部署與付費驗證仍由你處理。</p>${body}<p id="tasknote" class="muted" style="margin:0" role="status"></p></div>`;
    done.hidden = !closed.length;
    done.innerHTML = closed.length
      ? `${head("已結束的任務", `已完成 ${count("done")} · 已退回 ${count("rejected")}`)}<div class="pend"><ul class="tlist">${closed
          .map(item)
          .join("")}</ul></div>`
      : "";
  }

  async function act(a, k) {
    const t = tasks[k];
    if (!t || !db) return;
    const patch = { updated_at: now() };
    if (a === "accept" && (t.state === "draft" || t.state === "failed")) {
      Object.assign(patch, {
        state: "accepted",
        accepted_at: now(),
        note: (notes[k] ?? t.note ?? "").trim(),
        error: null,
        run_id: null,
        started_at: null,
      });
    } else if (a === "reject" && (t.state === "draft" || t.state === "failed")) patch.state = "rejected";
    else if (a === "back" && t.state === "accepted") Object.assign(patch, { state: "draft", accepted_at: null });
    else if (a === "reopen" && t.state === "rejected") patch.state = "draft";
    else return;
    const prev = t;
    tasks[k] = { ...t, ...patch };
    busy.add(k);
    render();
    try {
      await db.doc("tasks/" + docId(k)).update(patch);
      if (a === "accept") delete notes[k];
    } catch (e) {
      tasks[k] = prev;
      say("儲存失敗，請再試一次。");
    } finally {
      busy.delete(k);
      render();
    }
  }

  document.addEventListener("click", (e) => {
    const b = e.target.closest("button[data-task]");
    if (b) act(b.dataset.task, b.dataset.k);
    else if (dirty && !e.target.closest("#tasks, #taskdone")) render();
  });
  document.addEventListener("input", (e) => {
    if (e.target.dataset && e.target.dataset.note !== undefined) notes[e.target.dataset.note] = e.target.value;
  });

  return {
    data(d) {
      days = d.days || [];
      dataReady = true;
      reconcile();
    },
    disp(map, fromCache) {
      disp = map;
      if (!fromCache) dispReady = true;
      reconcile();
    },
    db(ns) {
      db = ns;
      if (!ns) return render();
      ns.collection("tasks").onSnapshot(
        (s) => {
          tasks = {};
          s.docs.forEach((d) => {
            const v = d.data();
            if (v && v.key) tasks[v.key] = v;
          });
          if (!(s.metadata && s.metadata.fromCache)) tasksReady = true;
          render();
          reconcile();
        },
        () => {
          say("待辦讀取失敗。");
        },
      );
    },
  };
})();
