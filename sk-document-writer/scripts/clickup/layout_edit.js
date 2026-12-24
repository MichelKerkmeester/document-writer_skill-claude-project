// Runs inside Aside. MODE ("plan" | "write"), WORKSPACE and TARGETS are prepended by page_tool.py.
const planFn = (T) => {
  const ed = document.querySelector('[data-test="task-editor"] .ql-editor') || document.querySelector(".ql-editor.ql-cls-checklist");
  if (!ed) return { err: ["no editor " + location.pathname] };
  const junk = /[\s\u200b\ufeff\u00a0*_\\`]/;
  const kindOf = (e) => {
    if (e.tagName === "HR") return "hr";
    if (/^H\d$/.test(e.tagName)) return e.textContent.trim() ? "h" : "spacer";
    if (e.matches(".ql-table-embed") || e.querySelector(".ql-table-embed, table")) return "tbl";
    if (e.tagName === "BLOCKQUOTE" || /blockquote/.test(e.className)) return "q";
    if (e.matches("[class*=attachment]") || e.querySelector("[class*=attachment]")) return "card";
    if (e.tagName === "DIV" && e.classList.contains("ql-block")) return e.textContent.replace(/[\s\u200b\ufeff]/g, "") ? "p" : "empty";
    return "?" + e.tagName + "." + e.className;
  };
  const B = [];
  [...ed.children].forEach((e) => { if (e.tagName === "OL" || e.tagName === "UL") [...e.children].forEach((li) => B.push({ k: "li", e: li, ind: +((/ql-indent-(\d)/.exec(li.className) || [])[1] || 0) })); else B.push({ k: kindOf(e), e }); });
  const ops = [], err = []; let ti = 0, prev = null, emptyBefore = false, head = -1, drop = null;
  B.forEach((b, bi) => {
    if (b.k === "empty") { /* The editor keeps one line after a closing divider. */ if (B[bi + 1] && B[bi - 1] && B[bi - 1].k === "hr") ops.push({ b: bi, op: "ungap" }); emptyBefore = true; return; }
    // A written contents list is dropped from its heading up to the block after its spacer.
    if (drop && !drop.end) { if (drop.spacer) { drop.end = bi; ops.push(drop); emptyBefore = false; prev = "spacer"; } else { drop.spacer = b.k === "spacer"; if (!["hr", "li", "spacer"].includes(b.k)) err.push("unexpected block in contents: " + b.k); return; } }
    if (b.k === "h" && b.e.textContent.trim() === "Contents" && !(T[ti] && T[ti].t === "Contents")) { drop = { b: bi, op: "drop", s: "Contents" }; return; }
    if (T[ti] && T[ti].k === "hr" && b.k !== "hr" && prev === "h") { ops.push({ b: head, op: "hr", empties: bi - head - 1, s: B[head].e.textContent.slice(0, 40) }); ti++; prev = "hr"; emptyBefore = false; }
    // A missing spacer is made by pressing Enter at the start of the heading, which leaves an empty heading above it.
    if (b.k === "h" && T[ti] && T[ti].k === "spacer" && T[ti + 1] && T[ti + 1].k === "h") { ops.push({ b: bi, op: "spacer", s: b.e.textContent.slice(0, 40) }); ti++; }
    if (b.k === "h") head = bi;
    const t = T[ti];
    if (!t) { err.push("extra live block " + b.k + " " + b.e.textContent.slice(0, 60)); return; }
    if (t.k !== b.k) { err.push(`kind ${b.k}/${t.k} at ${bi}: ${b.e.textContent.slice(0, 50)} | ${t.t.slice(0, 50)}`); ti++; prev = b.k; emptyBefore = false; return; }
    if (b.k === "p" && !emptyBefore && (prev === "li" || prev === "p") && t.gap) ops.push({ b: bi, op: "gap", s: b.e.textContent.slice(0, 40) });
    if (b.k === "tbl" || b.k === "card" || b.k === "hr" || b.k === "spacer") { ti++; prev = b.k; emptyBefore = false; return; }
    let d = "", at = []; const raw = b.e.textContent;
    for (let i = 0; i < raw.length; i++) if (!junk.test(raw[i])) { d += raw[i]; at.push(i); }
    // A bare URL shows as a link card without text, so the live text may stop where the URL starts.
    if (t.t.startsWith(d) && t.t.slice(d.length).startsWith("http")) { ti++; prev = b.k; emptyBefore = false; return; }
    if (!d.startsWith(t.t)) { err.push(`text at ${bi}: ${d.slice(0, 70)} | ${t.t.slice(0, 70)}`); ti++; prev = b.k; emptyBefore = false; return; }
    if (b.k === "li" && t.ind !== b.ind) err.push(`indent ${b.ind}/${t.ind}: ${raw.slice(0, 40)}`);
    let pos = t.t.length; ti++;
    while (pos < d.length) {
      const n = T[ti]; let q = pos;
      if (n && !d.startsWith(n.t, q) && ".:/".includes(d[q])) q++;
      if (!n || n.k !== b.k || !d.startsWith(n.t, q)) { err.push(`split at ${bi}: …${d.slice(pos, pos + 60)} | ${n && n.t.slice(0, 60)}`); break; }
      ops.push({ b: bi, op: "split", from: at[pos - 1] + 1, to: at[q], cut: raw.slice(at[pos - 1] + 1, at[q]), gap: n.k === "p" && n.gap, tab: n.k === "li" ? n.ind - b.ind : 0, s: raw.slice(at[q], at[q] + 40) });
      pos = q + n.t.length; ti++;
    }
    prev = b.k; emptyBefore = false;
  });
  if (ti < T.length) err.push(`missing in live: ${T.length - ti} from ${T[ti].k} ${T[ti].t.slice(0, 60)}`);
  const cnt = (s) => ed.querySelectorAll(s).length;
  return { ops, err, n: B.length, empties: B.filter((b) => b.k === "empty").length,
    emptyUnderHr: B.filter((b, i) => b.k === "empty" && B[i - 1] && B[i - 1].k === "hr").length,
    emptyAroundTbl: B.filter((b, i) => b.k === "empty" && B[i - 1] && B[i - 1].k === "tbl" ).length,
    doubleEmpty: B.filter((b, i) => b.k === "empty" && B[i - 1] && B[i - 1].k === "empty").length,
    counts: { card: B.filter((b) => b.k === "card").length, tbl: cnt(".ql-table-embed"), hr: cnt("hr"), a: cnt("a[href]"), img: cnt("img"), h: cnt("h1,h2,h3,h4"),
      bold: [...ed.querySelectorAll("strong,b")].map((e) => e.textContent).join("").replace(/\s/g, "").length },
    len: [...ed.textContent].filter((c) => !junk.test(c)).length };
};
// Selects [from,to) of the block's text, counted over its own text nodes.
const caretFn = ({ b, from, to, at, end }) => {
  const ed = document.querySelector('[data-test="task-editor"] .ql-editor') || document.querySelector(".ql-editor.ql-cls-checklist");
  const B = []; [...ed.children].forEach((e) => { if (e.tagName === "OL" || e.tagName === "UL") B.push(...e.children); else B.push(e); });
  if (at) {
    const texts = (x) => { const w = document.createTreeWalker(x, NodeFilter.SHOW_TEXT), o = []; let n; while ((n = w.nextNode())) o.push(n); return o; };
    const x = texts(B[b]), r = document.createRange(), s = getSelection(); ed.focus();
    if (at === "end") { const l = x[x.length - 1]; r.setStart(l, l.data.length); }
    else if (x.length) r.setStart(x[0], 0); else r.setStart(B[b], 0);
    if (at === "span") r.setEnd(texts(B[end])[0], 0); else r.collapse(true);
    s.removeAllRanges(); s.addRange(r); B[b].scrollIntoView({ block: "center" });
    return { sel: s.toString(), n: B.length };
  }
  const e = B[b], w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); let t, n = 0, A = null, Z = null, last = null;
  while ((t = w.nextNode())) { const L = t.data.length; if (!A && from < n + L) A = [t, from - n]; if (!Z && to <= n + L) Z = [t, to - n]; n += L; last = t; if (A && Z) break; }
  if (from === to) Z = A;
  if (!A || !Z) return null;
  ed.focus(); const r = document.createRange(); r.setStart(...A); r.setEnd(...Z); const s = getSelection(); s.removeAllRanges(); s.addRange(r);
  e.scrollIntoView({ block: "center" });
  return { sel: s.toString(), n: B.length };
};
const nFn = () => { const ed = document.querySelector('[data-test="task-editor"] .ql-editor') || document.querySelector(".ql-editor.ql-cls-checklist"); return [...ed.children].reduce((a, e) => a + (e.tagName === "OL" || e.tagName === "UL" ? e.children.length : 1), 0); };
const ready = async (t) => { let last = -1, same = 0; for (let i = 0; i < 60; i++) { let n = 0; try { n = await t.evaluate(() => { const e = document.querySelector('[data-test="task-editor"] .ql-editor') || document.querySelector(".ql-editor.ql-cls-checklist"); return e ? e.textContent.length : 0; }); } catch {} same = n > 20 && n === last ? same + 1 : 0; last = n; if (same >= 4) return true; await sleep(500); } return false; };
const emit = (o) => console.log("@@" + encodeURIComponent(JSON.stringify(o)) + "@@");
const one = async (P) => {
  const url = `https://app.clickup.com/${WORKSPACE}/v/dc/${P.doc}/${P.page}`; const t = await openTab(url, { waitUntil: "domcontentloaded" });
  const R = { page: P.page, name: P.name };
  try {
    R.ready = await ready(t); R.before = await t.evaluate(planFn, P.T);
    if (MODE === "write" && R.ready && !R.before.err.length && R.before.ops.length) {
      const run = async (o) => {
        const press = async (sel, key, grow) => {
          if (sel) { const c = await t.evaluate(caretFn, sel); if (!c || c.sel.replace(/\s/g, "") !== (sel.cut || "").replace(/\s/g, "")) throw new Error("caret " + JSON.stringify([o, c])); await sleep(60); }
          const n = await t.evaluate(nFn); await t.keyboard.press(key); await sleep(60);
          const m = await t.evaluate(nFn); if (m !== n + grow) throw new Error(`press ${key} grew ${m - n} ` + JSON.stringify(o));
        };
        const grown = async (what, n, grow) => { let m; for (let i = 0; i < 25; i++) { m = await t.evaluate(nFn); if (m === n + grow) return; await sleep(40); } throw new Error(`${what} grew ${m - n}, not ${grow} ` + JSON.stringify(o)); };
        const place = async (c) => { if (!(await t.evaluate(caretFn, c))) throw new Error("caret " + JSON.stringify(o)); await sleep(80); };
        const key = async (k, grow) => { const n = await t.evaluate(nFn); await t.keyboard.press(k); await grown(k, n, grow); await sleep(40); };
        if (o.op === "drop") { await place({ b: o.b, at: "span", end: o.end }); return key("Delete", o.b - o.end); }
        if (o.op === "ungap") { await place({ b: o.b, at: "start" }); return key("Delete", -1); }
        if (o.op === "hr") {
          await place({ b: o.b, at: "end" }); await key("Enter", 1);
          const n = await t.evaluate(nFn); await t.keyboard.type("--- ", { delay: 40 }); await grown("divider", n, 1); await sleep(60);
          for (let i = 0; i <= o.empties; i++) await key("Delete", -1);
          return;
        }
        if (o.op === "gap" || o.op === "spacer") return press({ b: o.b, from: 0, to: 0 }, "Enter", 1);
        await press({ b: o.b, from: o.from, to: o.to, cut: o.cut }, "Enter", 1);
        if (o.gap) await press(null, "Enter", 1);
        for (let i = 0; i < o.tab; i++) await press(null, "Tab", 0);
      };
      // Bottom to top, and within a block right to left, so earlier positions stay valid. A gap or spacer goes last for its block, because it moves the block down.
      const seq = R.before.ops.map((o) => o).sort((x, y) => y.b - x.b || (x.op === "spacer") - (y.op === "spacer") || (y.from ?? -1) - (x.from ?? -1));
      let done = 0; try { for (const o of seq) { await run(o); done++; } } catch (e) { R.fail = String(e); }
      R.done = done; await sleep(4000);
      if (!R.fail) { await t.goto(url); await sleep(3000); R.ready2 = await ready(t); R.after = await t.evaluate(planFn, P.T); }
    }
  } catch (e) { R.fail = String(e); } finally { await closeTab(t); }
  emit(R);
};
if (MODE === "plan") await Promise.all(TARGETS.map(one)); else for (const P of TARGETS) await one(P);
