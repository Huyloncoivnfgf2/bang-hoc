#!/usr/bin/env python3
# Bo han tab Thong ke theo yeu cau user 01/12/2026 (anh chup tab Thong ke + "bo phan thong ke di").
import io

P = "/home/hatch/workspace/study-board-web/index.html"
s = io.open(P, encoding="utf-8").read()

def rep(old, new="", n=1):
    global s
    c = s.count(old)
    assert c == n, f"anchor count {c} != {n}: {old[:70]!r}"
    s = s.replace(old, new)

# 1. Nut tab Thong ke
rep("""    <button class="tabbtn" data-tab="stats" type="button">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M3 3v18h18"/><path d="M8 17v-6M13 17V7M18 17v-9"/></svg>
      Thống kê
    </button>
""")

# 2. Nut "Xem thong ke day du" o the Muc nho theo mon (tab Hom nay)
rep("""        <button class="linklike" id="gotoStats" type="button">Xem thống kê đầy đủ →</button>
""")

# 3. Pane Thong ke
rep("""
  <!-- ===== TAB THỐNG KÊ ===== -->
  <section class="tabpane" id="pane-stats">
    <div class="summary-grid">
      <div class="card">
        <h3>Phân bố theo môn</h3>
        <div id="distSubject2"></div>
      </div>
      <div class="card">
        <h3>Phân bố theo % nhớ</h3>
        <div id="distRecall"></div>
      </div>
    </div>
    <div class="card">
      <h3>Theo trạng thái</h3>
      <div id="distStatus"></div>
    </div>
  </section>
""")

# 4. Ham renderStats
rep("""function renderStats() {
  const total = lessons.length;
  document.getElementById("distSubject2").innerHTML =
    distHTML(subjectCounts(lessons), total, function (c) { return c.chip.bar; });
  const bands = [
    { label: "≥ 90%", key: "g1" }, { label: "80 - 90%", key: "g2" }, { label: "70 - 80%", key: "g3" },
    { label: "50 - 70%", key: "g4" }, { label: "< 50%", key: "g5" }
  ].map(function (b) {
    return { label: b.label, key: b.key, n: lessons.filter(function (L) { return recallBand(L) === b.key; }).length };
  });
  document.getElementById("distRecall").innerHTML =
    distHTML(bands, total, function (c) { return bandColor(c.key); });
  const sts = ["Trễ hạn", "Hôm nay cần ôn", "Chờ đặt lịch"].map(function (s) {
    return { label: s, n: lessons.filter(function (L) { return L.status === s; }).length };
  });
  document.getElementById("distStatus").innerHTML =
    distHTML(sts, total, function (c) {
      return c.label === "Trễ hạn" ? "#DC2626" : c.label === "Hôm nay cần ôn" ? "#D97706" : "#94A3B8";
    });
  animateBars(document.getElementById("pane-stats"));
}

""")

# 5. Loi goi renderStats trong renderAll_Tabs
rep("""  renderAll();
  renderStats();
""", """  renderAll();
""")

# 6. Dong animateBars cho stats trong switchTab
rep("""  if (name === "stats") animateBars(document.getElementById("pane-stats"));
""")

# 7. Handler nut gotoStats
rep("""document.getElementById("gotoStats").addEventListener("click", function () { switchTab("stats"); });
""")

io.open(P, "w", encoding="utf-8").write(s)
print("PATCH OK")
