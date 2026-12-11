// 重大消息頁（B 層，只供閱讀）：讀 data.json 的 news，訂閱開關存 Artifact db 的 subscriptions/<topic>。
// 訂閱改動由下一次每日排程讀取生效；排程沒訂閱的主題不會發出任何 request。
window.radarNews = (() => {
  const $ = (id) => document.getElementById(id);
  const esc = (s) =>
    String(s ?? "").replace(
      /[&<>"']/g,
      (c) =>
        ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c],
    );
  const href = (u) => (/^https?:\/\//i.test(u || "") ? esc(u) : "#");
  const TOPICS = {
    models: { label: "他廠新模型", default: true },
    products: { label: "AI 產品與服務動態", default: true },
    skills: { label: "熱門 skill／plugin", default: true },
  };
  const VERDICT = { 可以試: "yes", 先觀察: "", 不建議: "no" };
  let news = { topics: {}, days: [] },
    idx = 0,
    db = null,
    subs = {},
    ready = false,
    view = "daily";

  try {
    if (localStorage.getItem("radar-view") === "news") view = "news";
  } catch (e) {}

  // 有中文譯文就顯示譯文，原文放 title 讓滑鼠停留時看
  const tr = (zh, orig) =>
    zh && zh !== orig
      ? `<span class="tr-zh" title="${esc(orig)}">${esc(zh)}</span>`
      : esc(orig);
  const chip = (t, cls = "") => `<span class="chip ${cls}">${esc(t)}</span>`;
  const day = () => news.days[idx];
  const effective = (t) => {
    if (t in subs) return subs[t];
    const d = news.days[news.days.length - 1];
    if (d && t in d.subscriptions) return d.subscriptions[t];
    return !!(news.topics[t] || {}).default;
  };

  function setView(v) {
    view = v;
    try {
      localStorage.setItem("radar-view", v);
    } catch (e) {}
    document.querySelectorAll(".dv").forEach((el) => (el.hidden = v !== "daily"));
    $("newsview").hidden = v !== "news";
    document
      .querySelectorAll("#views button")
      .forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.view === v)));
    render();
  }

  function item(i) {
    return `<li class="nitem"><a href="${href(i.url)}" target="_blank" rel="noopener">${tr(
      i.title_zh,
      i.title,
    )}</a><div class="chips">${chip(i.vendor)}${i.taiwan ? chip("台灣", "tw") : ""}${
      i.secondary ? chip("媒體轉述") : ""
    }${i.published ? chip(i.published.slice(0, 10)) : ""}</div>${
      i.summary ? `<p class="muted">${tr(i.summary_zh, i.summary)}</p>` : ""
    }</li>`;
  }

  function skill(s) {
    const v = s.verdict;
    const head = v
      ? `<span class="verdict ${VERDICT[v.verdict] ?? ""}">${esc(v.verdict)}</span>`
      : s.prelim
        ? `<span class="verdict">${esc(s.prelim)}（初判）</span>`
        : `<span class="verdict muted">未判讀</span>`;
    const facts = [
      "★ " + s.stars.toLocaleString(),
      s.reason === "surge" ? "+" + s.delta_per_day + " / 日" : "新 repo",
      s.license || "無 license",
      s.pushed_at ? "push " + s.pushed_at.slice(0, 10) : null,
    ].filter(Boolean);
    return `<li class="nitem"><div class="top"><a href="${href(s.url)}" target="_blank" rel="noopener" class="mono">${esc(
      s.id,
    )}</a>${head}</div><div class="chips">${facts
      .map((f) => chip(f))
      .join("")}${(s.signals || []).map((x) => chip(x, "risk")).join("")}${(s.readme_flags || [])
      .map((x) => chip("README 提到 " + x, "risk"))
      .join("")}</div>${s.description ? `<p>${tr(s.description_zh, s.description)}</p>` : ""}${
      v
        ? `<ul class="why">${v.reasons.map((r) => `<li>${esc(r)}</li>`).join("")}</ul>${
            v.overlaps ? `<p class="muted">和現有的重疊：${esc(v.overlaps)}</p>` : ""
          }`
        : ""
    }</li>`;
  }

  function section(t, body, count) {
    const label = (news.topics[t] || {}).label || t;
    return `<section class="win"><i class="tr" aria-hidden="true"></i><div class="bar"><span class="dot"></span><span class="dot"></span><h2>${esc(
      label,
    )}</h2><span style="margin-left:auto" class="mono">${count}</span></div>${body}</section>`;
  }

  function renderSubs() {
    const d = news.days[news.days.length - 1];
    $("nsubs").innerHTML = Object.entries(news.topics)
      .map(([t, m]) => {
        const on = effective(t),
          pending = d && t in d.subscriptions && d.subscriptions[t] !== on;
        return `<li><button type="button" data-sub="${esc(t)}" aria-pressed="${on}" ${
          db ? "" : "disabled"
        }>${on ? "訂閱中" : "未訂閱"}</button><span>${esc(m.label)}</span>${
          pending ? `<span class="note">下次排程生效</span>` : ""
        }</li>`;
      })
      .join("");
    $("nsubnote").textContent = db
      ? "改動會在下一次每日排程生效；沒訂閱的主題不會去抓。"
      : "訂閱設定離線（只能在 claude.ai 上切換）。";
  }

  function render() {
    if (!ready || view !== "news") return;
    renderSubs();
    const d = day();
    $("nday").innerHTML = news.days
      .map((x) => `<option value="${esc(x.date)}">${esc(x.date)}</option>`)
      .join("");
    if (!d) {
      $("nlist").innerHTML =
        '<p class="empty">還沒有重大消息：每日排程跑過 scripts/news.py 後才會有資料。</p>';
      $("nhealth").innerHTML = "";
      return;
    }
    $("nday").value = d.date;
    $("nprev").disabled = idx === 0;
    $("nnext").disabled = idx === news.days.length - 1;
    const parts = [];
    for (const t of ["models", "products"]) {
      if (!d.subscriptions[t]) continue;
      const list = d.items.filter((i) => i.topic === t);
      parts.push(
        section(
          t,
          list.length
            ? `<ul class="nlist">${list.map(item).join("")}</ul>`
            : '<p class="muted pad">這天沒有新消息。</p>',
          list.length,
        ),
      );
    }
    if (d.subscriptions.skills)
      parts.push(
        section(
          "skills",
          d.skills.length
            ? `<ul class="nlist">${d.skills.map(skill).join("")}</ul><p class="muted pad">建議只是初判：前 3 名由每日任務讀 README 判斷，真要安裝仍要另外評估。</p>`
            : '<p class="muted pad">這天沒有 star 暴增或新竄起的 repo。第一次執行只有新 repo，star 增量從第二天起才算得出來。</p>',
          d.skills.length,
        ),
      );
    const dropped = d.dropped_items || [];
    if (dropped.length)
      parts.push(
        `<section class="win"><details><summary>已濾掉 ${dropped.length} 則（沒對到主題規則，用來檢查漏判）</summary><ul class="nlist">${dropped
          .map(
            (x) =>
              `<li class="nitem"><a href="${href(x.url)}" target="_blank" rel="noopener">${esc(
                x.title || x.url,
              )}</a><div class="chips">${chip(x.source)}${
                x.published ? chip(x.published.slice(0, 10)) : ""
              }</div></li>`,
          )
          .join("")}</ul></details></section>`,
      );
    if (d.skipped_topics.length)
      parts.push(
        `<p class="muted">沒訂閱、這天沒抓：${d.skipped_topics
          .map((t) => esc((news.topics[t] || {}).label || t))
          .join("、")}</p>`,
      );
    $("nlist").innerHTML = parts.join("");
    $("nhealth").innerHTML = d.health
      .map((h) => {
        const ok = h.status === "ok" || h.status === "baseline",
          bad = h.fail_streak >= 2;
        const lamp = ok ? "var(--ok)" : bad ? "var(--bad)" : "var(--warn)";
        const st = ok ? h.status + (h.new ? " · 新 " + h.new : "") : h.status + " · 連 " + h.fail_streak + " 天";
        return `<li><span class="lamp" style="background:${lamp}"></span><span class="mono">${esc(
          h.source,
        )}</span><span class="${bad ? "st-bad" : ""}">${esc(st)}</span>${
          h.error ? `<span class="note">${esc(h.error)}</span>` : ""
        }</li>`;
      })
      .join("");
    $("nload").textContent = d.reading_load
      ? "判讀文字量約 " + d.reading_load.chars.toLocaleString() + " 字（估 token 用，不是實測）"
      : "";
  }

  document.addEventListener("click", async (e) => {
    const b = e.target.closest("button");
    if (!b) return;
    if (b.dataset.view) setView(b.dataset.view);
    else if (b.id === "nprev" && idx > 0) {
      idx--;
      render();
    } else if (b.id === "nnext" && idx < news.days.length - 1) {
      idx++;
      render();
    } else if (b.dataset.sub && db) {
      const t = b.dataset.sub,
        prev = subs[t],
        v = !effective(t);
      subs[t] = v;
      render();
      try {
        await db.doc("subscriptions/" + t).set({ topic: t, enabled: v, at: new Date().toISOString() });
      } catch (err) {
        if (prev === undefined) delete subs[t];
        else subs[t] = prev;
        render();
        $("nsubnote").textContent = "儲存失敗，請再試一次。";
      }
    }
  });
  document.addEventListener("change", (e) => {
    if (e.target.id !== "nday") return;
    idx = news.days.findIndex((d) => d.date === e.target.value);
    render();
  });

  return {
    data(d) {
      news = d.news || { days: [] };
      if (!news.topics || !Object.keys(news.topics).length) news.topics = TOPICS;
      idx = Math.max(0, news.days.length - 1);
      ready = true;
      setView(view);
    },
    db(ns) {
      db = ns;
      if (!ns) return render();
      ns.collection("subscriptions").onSnapshot(
        (snap) => {
          subs = {};
          snap.docs.forEach((s) => {
            const v = s.data();
            if (v && v.topic) subs[v.topic] = !!v.enabled;
          });
          render();
        },
        () => {
          db = null;
          render();
        },
      );
    },
  };
})();
