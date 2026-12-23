#!/usr/bin/env python3
# Tao newstyle3.css tu newstyle.css (Huong 2) -> Huong 3: nen navy dam kieu Bam May,
# chu to ro, accent xanh song #3A8BFD, giu nguyen moi selector.
import io

s = io.open("/tmp/newstyle.css", encoding="utf-8").read()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, f"anchor count {c} != {n}: {old[:70]!r}"
    s = s.replace(old, new)

def repall(old, new, minn=1):
    global s
    c = s.count(old)
    assert c >= minn, f"anchor count {c} < {minn}: {old[:70]!r}"
    s = s.replace(old, new)
    print(f"  repall x{c}: {old[:50]}")

# --- 1. Token block ---
rep("""  /* ===== Design tokens (Linear/Notion clean, 01/12/2026) =====
     Nền trắng xám ấm, viền hairline, bóng gần như phẳng, accent indigo #5E6AD2 dùng tiết chế.
     Bo góc: nút/ô nhập 8px; thẻ/modal 12px; dòng bài 10px; chip lọc giữ pill.
     Màu môn pastel + chữ đậm sẫm GIỮ NGUYÊN theo ý chủ. Không dark mode (chủ đã chốt bảng sáng).
     Khung Pomodoro + trình xem ảnh/PDF giữ nguyên token riêng đã duyệt. */
  :root{
    --bg:#FAFAF9; --card:#FFFFFF; --ink:#1F1F1E; --muted:#6F6E69; --faint:#9B9B98;
    --accent:#5E6AD2; --accent-soft:#EEF0FC; --line:#E9E9E7; --line-strong:#D9D9D6;
    --red:#DC2626; --red-soft:#FBEAEA; --orange:#D97706; --orange-soft:#FBF3E4;
    --green:#15803D; --green-soft:#EAF5EE; --gray-soft:#F1F1EF;
    --shadow:0 1px 2px rgba(15,15,15,.04);
    --shadow-pop:0 4px 16px rgba(15,15,15,.08),0 12px 32px rgba(15,15,15,.10);
    --ring:0 0 0 3px rgba(94,106,210,.16);
    --radius:12px;
  }""",
"""  /* ===== Design tokens (Hướng 3: đậm cá tính kiểu Bấm Máy, 01/12/2026) =====
     Nền navy đậm, chữ to rõ, accent xanh sống #3A8BFD + điểm nhấn vàng/hồng/xanh lá.
     Màu môn pastel + chữ đậm sẫm GIỮ NGUYÊN theo ý chủ (hiện như sticker trên nền tối).
     Khung Pomodoro + trình xem ảnh/PDF giữ nguyên token riêng đã duyệt. */
  :root{
    color-scheme:dark;
    --bg:#0B1120; --card:#16203A; --ink:#EEF3FA; --muted:#A9BAD2; --faint:#7C8EA9;
    --accent:#3A8BFD; --accent-soft:#1D2F52; --line:#2A3852; --line-strong:#3A4A61;
    --red:#F87171; --red-soft:rgba(248,113,113,.14); --orange:#F0A81C; --orange-soft:rgba(240,168,28,.14);
    --green:#3ECF72; --green-soft:rgba(62,207,114,.14); --gray-soft:#1E2A44;
    --shadow:0 2px 10px rgba(0,0,0,.35);
    --shadow-pop:0 8px 24px rgba(0,0,0,.45),0 20px 48px rgba(0,0,0,.5);
    --ring:0 0 0 3px rgba(58,139,253,.35);
    --radius:16px;
  }""")

# --- 2. Body: chu to hon + glow nen ---
rep("background:var(--bg); color:var(--ink); font-size:15px",
    "background:radial-gradient(1200px 520px at 50% -12%, #18294D 0%, var(--bg) 62%); color:var(--ink); font-size:16px")

# --- 3. Be mat sang -> be mat navy ---
repall("background:#fff", "background:var(--card)")
rep(".pdfcanvas{display:block; margin:0 auto; height:auto; border-radius:8px; box-shadow:0 2px 14px rgba(15,15,15,.16); background:var(--card)}",
    ".pdfcanvas{display:block; margin:0 auto; height:auto; border-radius:8px; box-shadow:0 2px 14px rgba(0,0,0,.4); background:#fff}")
repall("#FCFCFB", "var(--gray-soft)")
repall("#F7F7F5", "var(--gray-soft)")
repall("#FAFAF9", "var(--gray-soft)")
repall("#F1F1EF", "var(--gray-soft)")
repall("#E9E9E7", "#243354")
repall("#D9D9D6", "var(--line-strong)")
repall("#C9C9C4", "var(--line-strong)")

# --- 4. Thanh phan rieng ---
rep("#notice{display:none; background:#FFF8E6; border:1px solid #F0E2B6; color:#7A5410;",
    "#notice{display:none; background:#33270E; border:1px solid #6B5518; color:#FFD97A;")
rep(".urgent{border:1px solid #F0C9C9; background:#FFFDFD}",
    ".urgent{border:1px solid rgba(248,113,113,.5); background:rgba(248,113,113,.08)}")
rep("background:#1F1F1E; color:#fff;", "background:#2A3852; border:1px solid var(--line-strong); color:#fff;")
rep(".overlay{position:fixed; inset:0; background:rgba(15,15,15,.42);",
    ".overlay{position:fixed; inset:0; background:rgba(3,6,14,.7);")
rep("#gradeOverlay{z-index:70; background:rgba(15,15,15,.5)}",
    "#gradeOverlay{z-index:70; background:rgba(3,6,14,.72)}")
rep(".taskdate.over{background:#FBE3E3; color:#B42318}", ".taskdate.over{background:rgba(248,113,113,.16); color:#FCA5A5}")
rep(".taskdate.today{background:#FBEED3; color:#9A5B00}", ".taskdate.today{background:rgba(240,168,28,.16); color:#FFD97A}")
rep(".taskdate.soon{background:#E4E9FB; color:#3D4DB0}", ".taskdate.soon{background:rgba(58,139,253,.16); color:#93C5FD}")
rep(".btn.danger{color:#B42318}", ".btn.danger{color:#F87171}")
rep(".d-sec.answer .dbody{border-left-color:#15803D; background:#FAFCFA}",
    ".d-sec.answer .dbody{border-left-color:#3ECF72; background:rgba(62,207,114,.07)}")
rep(".d-sec.mistakes .dbody{border-left-color:#D97706; background:#FCFBF7}",
    ".d-sec.mistakes .dbody{border-left-color:#F0A81C; background:rgba(240,168,28,.07)}")
rep("box-shadow:0 0 0 2px #5E6AD2,", "box-shadow:0 0 0 2px #3A8BFD,")
rep(".rowdel{position:absolute; top:6px; right:6px; width:28px; height:28px; display:flex; align-items:center; justify-content:center; font-size:13px; border-radius:50%; background:rgba(220,38,38,.07);",
    ".rowdel{position:absolute; top:6px; right:6px; width:28px; height:28px; display:flex; align-items:center; justify-content:center; font-size:13px; border-radius:50%; background:rgba(248,113,113,.14);")
rep(".rowdel:hover{background:rgba(220,38,38,.16)}", ".rowdel:hover{background:rgba(248,113,113,.26)}")

# --- 5. Chu to ro hon ---
rep(".title{display:flex; align-items:center; gap:9px; font-size:17px; font-weight:600;",
    ".title{display:flex; align-items:center; gap:9px; font-size:21px; font-weight:800;")
rep("font:inherit; font-weight:500; font-size:14px; padding:8px 14px; border-radius:8px;",
    "font:inherit; font-weight:600; font-size:15px; padding:9px 16px; border-radius:10px;")
rep(".tabbtn{flex:1; min-width:0; appearance:none; border:1px solid transparent; background:transparent; font:inherit; font-weight:500; font-size:14px;\n    color:var(--muted); padding:8px 6px;",
    ".tabbtn{flex:1; min-width:0; appearance:none; border:1px solid transparent; background:transparent; font:inherit; font-weight:600; font-size:15px;\n    color:var(--muted); padding:10px 8px;")
rep(".card h3{margin:0 0 12px; font-size:14px; font-weight:600;",
    ".card h3{margin:0 0 12px; font-size:16px; font-weight:700;")
rep(".row-topic{display:block; font-weight:500; font-size:15px;",
    ".row-topic{display:block; font-weight:600; font-size:16px;")
rep("body .row-topic{display:block; -webkit-line-clamp:unset; overflow:visible; overflow-wrap:break-word; font-size:13px; line-height:1.35; text-align:center; font-weight:500}",
    "body .row-topic{display:block; -webkit-line-clamp:unset; overflow:visible; overflow-wrap:break-word; font-size:14px; line-height:1.35; text-align:center; font-weight:600}")
rep(".subj{display:inline-flex; align-items:center; font-weight:600; font-size:12.5px;",
    ".subj{display:inline-flex; align-items:center; font-weight:700; font-size:13px;")
rep("body .subj{font-size:11px;", "body .subj{font-size:11.5px;")
rep(".recallbox .pct{font-weight:600; font-size:15px}", ".recallbox .pct{font-weight:700; font-size:17px}")
rep("body .recallbox .pct{font-size:13px; font-weight:600}", "body .recallbox .pct{font-size:14px; font-weight:700}")
rep(".chipstat b{font-size:14.5px; color:var(--ink); font-weight:600}",
    ".chipstat b{font-size:16px; color:var(--ink); font-weight:700}")
rep(".modal h3{margin:0 30px 4px 0; font-size:17px; font-weight:600;",
    ".modal h3{margin:0 30px 4px 0; font-size:19px; font-weight:700;")
rep("#detailOverlay h3{font-size:20px; font-weight:600;", "#detailOverlay h3{font-size:22px; font-weight:800;")
rep(".note-text{white-space:pre-wrap; line-height:1.65; font-size:15.5px;",
    ".note-text{white-space:pre-wrap; line-height:1.65; font-size:16px;")
rep(".tasktitle{font-weight:500;", ".tasktitle{font-weight:600;")
rep(".gradeopt b{display:block; font-size:15.5px; font-weight:600}",
    ".gradeopt b{display:block; font-size:16.5px; font-weight:700}")
rep(".tabbtn{flex:none; font-size:13px; padding:8px 12px;", ".tabbtn{flex:none; font-size:14px; padding:9px 13px;")

# --- 6. Diem nhan manh + vui mat ---
rep(".btn.primary{background:var(--accent); border-color:var(--accent); color:#fff}",
    ".btn.primary{background:linear-gradient(135deg,#3A8BFD,#2B6FE0); border-color:transparent; color:#fff; box-shadow:0 4px 14px rgba(58,139,253,.35)}")
rep(".btn.primary:hover{background:#4F5BC4; border-color:#4F5BC4}",
    ".btn.primary:hover{background:linear-gradient(135deg,#5AA1FF,#3A8BFD); border-color:transparent}")
rep(".btn.primary:active{background:#4753B5}", ".btn.primary:active{background:#2B6FE0}")
rep(".tabbtn.active{background:var(--card); color:var(--ink); border-color:var(--line); box-shadow:var(--shadow); font-weight:600}",
    ".tabbtn.active{background:linear-gradient(135deg,#3A8BFD,#2B6FE0); color:#fff; border-color:transparent; box-shadow:0 4px 14px rgba(58,139,253,.35); font-weight:700}")
rep(".fchip.active{background:var(--ink); border-color:var(--ink); color:#fff}",
    ".fchip.active{background:var(--accent); border-color:var(--accent); color:#fff}")
rep(".tchip.active{background:var(--ink); border-color:var(--ink); color:#fff}",
    ".tchip.active{background:var(--accent); border-color:var(--accent); color:#fff}")
rep(".boardswitch .boardbtn.active{background:var(--card); color:var(--ink); border-color:var(--line); box-shadow:var(--shadow)}",
    ".boardswitch .boardbtn.active{background:linear-gradient(135deg,#3A8BFD,#2B6FE0); color:#fff; border-color:transparent; box-shadow:0 4px 14px rgba(58,139,253,.35)}")
rep(".card{background:var(--card); border:1px solid var(--line); border-radius:var(--radius); box-shadow:var(--shadow); padding:16px}",
    ".card{background:var(--card); border:1px solid var(--line); border-radius:var(--radius); box-shadow:var(--shadow); padding:18px}")
rep("border:1px solid var(--line); border-radius:10px; padding:11px 14px;",
    "border:1px solid var(--line); border-radius:14px; padding:12px 14px;")
rep("body .row{position:relative; flex-direction:column; flex-wrap:nowrap; align-items:center; text-align:center; padding:10px 8px 8px; gap:4px; row-gap:4px; border-radius:10px}",
    "body .row{position:relative; flex-direction:column; flex-wrap:nowrap; align-items:center; text-align:center; padding:11px 8px 9px; gap:4px; row-gap:4px; border-radius:14px}")

# --- 7. KaTeX tren nen toi ---
s += "\n  .katex{color:var(--ink)}\n"

io.open("/tmp/newstyle3.css", "w", encoding="utf-8").write(s)
print("STYLE3 OK, bytes:", len(s))
