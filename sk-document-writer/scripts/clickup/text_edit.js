// Runs inside Aside. WORKSPACE and EDITS are prepended by page_tool.py: [{doc, page, has, sel, type, mode}].
// "has" is text that only the target block contains, "sel" is the exact text to replace.
const find = ({ has, sel, mode }) => {
  const ed = document.querySelector('[data-test="task-editor"] .ql-editor') || document.querySelector(".ql-editor.ql-cls-checklist");
  if (!ed) return { err: "no editor" };
  const B = []; [...ed.children].forEach((e) => { if (e.tagName === "OL" || e.tagName === "UL") B.push(...e.children); else B.push(e); });
  const norm = (s) => s.replace(/\u00a0/g, " ");
  const hit = B.map((e, i) => [e, i]).filter(([e]) => norm(e.textContent).includes(has));
  if (hit.length !== 1) return { err: "blocks " + hit.length };
  const texts = (x) => { const w = document.createTreeWalker(x, NodeFilter.SHOW_TEXT), o = []; let n; while ((n = w.nextNode())) o.push(n); return o; };
  const [e, i] = hit[0], X = texts(e), r = document.createRange();
  const at = (p, end) => { let n = 0; for (const t of X) { const L = t.data.length; if (end ? p <= n + L : p < n + L) return [t, p - n]; n += L; } return null; };
  const raw = norm(X.map((t) => t.data).join(""));
  if (mode === "dropBlock") {
    let j = i + 1; while (j < B.length && !B[j].textContent.replace(/[\s\u200b\ufeff]/g, "")) j++;
    if (raw.replace(/[\u200b\ufeff]/g, "").trim() !== has || !/ql-block/.test(B[j].className)) return { err: "drop " + raw + B[j].className };
    r.setStart(X[0], 0); r.setEnd(texts(B[j])[0], 0);
  } else if (mode === "dropNextEmpty") {
    const n = B[i + 1]; if (!n || n.textContent.replace(/[\s\u200b\ufeff]/g, "")) return { err: "next is not empty" };
    const l = X[X.length - 1]; r.setStart(l, l.data.length); r.collapse(true);
  } else {
    const p = raw.lastIndexOf(sel); if (p < 0) return { err: "no sel" };
    r.setStart(...at(p, false)); r.setEnd(...at(p + sel.length, true));
  }
  ed.focus(); const s = getSelection(); s.removeAllRanges(); s.addRange(r); e.scrollIntoView({ block: "center" });
  return { got: norm(s.toString()), n: B.length };
};
for (const pg of [...new Set(EDITS.map((e) => e.page))]) {
  const E = EDITS.filter((e) => e.page === pg), t = await openTab(`https://app.clickup.com/${WORKSPACE}/v/dc/${E[0].doc}/${pg}`, { waitUntil: "domcontentloaded" });
  try {
    let last = -1, same = 0;
    for (let i = 0; i < 50 && same < 4; i++) { let n = 0; try { n = await t.evaluate(() => { const e = document.querySelector('[data-test="task-editor"] .ql-editor') || document.querySelector(".ql-editor.ql-cls-checklist"); return e ? e.textContent.length : 0; }); } catch {} same = n > 20 && n === last ? same + 1 : 0; last = n; await sleep(400); }
    for (const e of E) {
      const f = await t.evaluate(find, e);
      if (f.err || (e.sel && f.got !== e.sel)) { console.log("FAIL", pg, JSON.stringify([e.has, f])); break; }
      await sleep(120);
      if (e.type) await t.keyboard.type(e.type, { delay: 15 }); else await t.keyboard.press("Delete");
      await sleep(300); console.log("DONE", pg, e.has.slice(0, 40));
    }
    await sleep(3500);
  } finally { await closeTab(t); }
}
