#!/usr/bin/env python3
# Thay the "Phan bo theo mon" o tab Hom nay bang "Phan bo theo % nho" (5 dai mau nhu tab Thong ke)
# theo yeu cau user 01/12/2026. Tab Thong ke giu nguyen.
import io

P = "/home/hatch/workspace/study-board-web/index.html"
s = io.open(P, encoding="utf-8").read()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, f"anchor count {c} != {n}: {old[:70]!r}"
    s = s.replace(old, new)

# 1. HTML: the o tab Hom nay (id distSubject -> distRecallToday)
rep(
    """      <div class="card">
        <h3>Phân bố theo môn</h3>
        <div id="distSubject"></div>
      </div>""",
    """      <div class="card">
        <h3>Phân bố theo % nhớ</h3>
        <div id="distRecallToday"></div>
      </div>"""
)

# 2. JS renderToday: bo phan bo theo mon, thay bang phan bo theo % nho (5 dai nhu renderStats)
rep(
    """  const total = lessons.length;
  const dist = distHTML(subjectCounts(lessons), total, function (c) { return c.chip.bar; });
  document.getElementById("distSubject").innerHTML = dist;""",
    """  const total = lessons.length;
  const bandsToday = [
    { label: "≥ 90%", key: "g1" }, { label: "80 - 90%", key: "g2" }, { label: "70 - 80%", key: "g3" },
    { label: "50 - 70%", key: "g4" }, { label: "< 50%", key: "g5" }
  ].map(function (b) {
    return { label: b.label, key: b.key, n: lessons.filter(function (L) { return recallBand(L) === b.key; }).length };
  });
  document.getElementById("distRecallToday").innerHTML =
    distHTML(bandsToday, total, function (c) { return bandColor(c.key); });"""
)

io.open(P, "w", encoding="utf-8").write(s)
print("PATCH OK")
