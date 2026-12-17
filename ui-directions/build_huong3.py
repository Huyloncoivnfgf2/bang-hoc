#!/usr/bin/env python3
# Dung ban UI moi (Linear/Notion) vao /tmp/index-new3.html + ban xem truoc preview-ui3.html co du lieu mau.
# KHONG ghi de index.html chinh thuc - chi thay sau khi user duyet anh chup.
import io, json, re

SRC = "/home/hatch/workspace/study-board-web/index.html"
s = io.open(SRC, encoding="utf-8").read()

# --- 1. Tach khoi style chinh, giu nguyen phan @font-face ---
st = s.index("<style>") + len("<style>")
en = s.index("</style>", st)
old_css = s[st:en]
font_part = old_css[: old_css.index("/* ===== Design tokens")]
assert font_part.count("@font-face") == 15, font_part.count("@font-face")

new_css = io.open("/tmp/newstyle3.css", encoding="utf-8").read()
full_new_css = font_part + new_css

# --- 2. Kiem tra: moi selector (class/id) o CSS cu phai con o CSS moi ---
def tokens(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    toks = set(re.findall(r"([.#][A-Za-z_][\w-]*)", css))
    toks = {t for t in toks if not re.fullmatch(r"#[0-9a-fA-F]{3,8}", t)}  # bo ma mau hex
    return toks

old_toks = tokens(old_css)
new_toks = tokens(full_new_css)
missing = sorted(old_toks - new_toks)
print("selector cu:", len(old_toks), "| moi:", len(new_toks), "| thieu:", missing)
assert not missing, f"Thieu selector: {missing}"

# --- 3. Ghep vao ban sao ---
out = s[:st] + full_new_css + s[en:]

# --- 4. Doi mau accent cung trong HTML/JS ---
reps = [
    ('background:#EAF1FE;color:#2563EB', 'background:#1D2F52;color:#7FB3FF'),
    ('background:#2563EB;width:100%', 'background:#3A8BFD;width:100%'),
    ('color: "#2563EB", soft: "#EAF1FE"', 'color: "#3A8BFD", soft: "rgba(58,139,253,.16)"'),
    ('stroke="#2563EB"', 'stroke="#3A8BFD"'),
    ('stroke="#2563eb"', 'stroke="#3A8BFD"'),
    # bang cham muc nho: nen mem toi + mau sang tren nen navy
    ('color: "#DC2626", soft: "#FDECEC"', 'color: "#F87171", soft: "rgba(248,113,113,.14)"'),
    ('color: "#D97706", soft: "#FDF3E3"', 'color: "#FBBF24", soft: "rgba(240,168,28,.14)"'),
    ('color: "#15803D", soft: "#E7F6EC"', 'color: "#3ECF72", soft: "rgba(62,207,114,.14)"'),
    # dai % nho: sang hon tren nen toi
    ('return { g1: "#15803D", g2: "#65A30D", g3: "#D9A404", g4: "#EA7A1F", g5: "#DC2626" }[b] || "#94A3B8";',
     'return { g1: "#3ECF72", g2: "#A3E635", g3: "#F0A81C", g4: "#FB923C", g5: "#F87171" }[b] || "#94A3B8";'),
    # khoi style cua #gate
    ('background:#F6F8FC;display:none', 'background:#0B1120;display:none'),
    ('.gate-card{background:#fff;', '.gate-card{background:#16203A;'),
    ('border:1px solid #E3E9F2;border-radius:20px;box-shadow:0 12px 40px rgba(26,35,50,.10)',
     'border:1px solid #2A3852;border-radius:16px;box-shadow:0 8px 24px rgba(0,0,0,.45),0 20px 48px rgba(0,0,0,.5)'),
    ('color:#1A2332;margin:14px 0 8px', 'color:#EEF3FA;margin:14px 0 8px'),
    ('color:#5B6B82;margin-bottom:22px', 'color:#A9BAD2;margin-bottom:22px'),
    ('#gateBtn{background:#2563eb;color:#fff;border:none;border-radius:12px',
     '#gateBtn{background:#3A8BFD;color:#fff;border:none;border-radius:10px'),
    # hop trang thai trong o tab Hom nay (chuoi JS)
    ('color:#5B6B82;font-size:14px', 'color:#A9BAD2;font-size:14px'),
    ('background:#2563eb;color:#fff;border:none;border-radius:12px;padding:13px 20px',
     'background:#3A8BFD;color:#fff;border:none;border-radius:10px;padding:13px 20px'),
]
for old, new in reps:
    c = out.count(old)
    assert c >= 1, f"khong thay anchor: {old[:60]}"
    out = out.replace(old, new)
    print(f"  doi mau x{c}: {old[:50]}")

io.open("/tmp/index-new3.html", "w", encoding="utf-8").write(out)
print("index-new bytes:", len(out))

# --- 5. Du lieu mau cho ban xem truoc ---
def L(row, topic, subject, lastGrade, learned, lastRev, cnt, due, status, notebook="", mistakes="", answer="", S="", D="", recall="", interval="", history=""):
    return {"row": row, "topic": topic, "subject": subject, "lastGrade": lastGrade, "learnedDate": learned,
            "lastReview": lastRev, "reviewCount": cnt, "dueDate": due, "status": status,
            "notebook": notebook, "mistakes": mistakes, "answer": answer, "S": S, "D": D,
            "recall": recall, "interval": interval, "history": history,
            "images": [], "files": [], "workImages": []}

lessons = [
    L(2, "Công thức Taylor giải mọi bài toán tìm giới hạn", "TOÁN", "Mới học", "21/08/2026", "", "", "21/08/2026", "Trễ hạn", recall="35%"),
    L(3, "Sulfur và Sulfur dioxide", "HÓA", "Mới học", "28/10/2026", "", "", "28/10/2026", "Trễ hạn", recall="41%"),
    L(4, "Sulfuric acid và muối sulfate", "HÓA", "Mới học", "12/11/2026", "", "", "12/11/2026", "Trễ hạn", recall="45%"),
    L(5, "Chuyển động tròn đều", "LÝ", "Khó", "20/10/2026", "13/11/2026", "2", "13/11/2026", "Trễ hạn",
      notebook="Vở Vật lí, trang 42", mistakes="Hay nhầm công thức gia tốc hướng tâm: $a_{ht} = \\frac{v^2}{r} = \\omega^2 r$",
      answer="Chu kì $T = \\frac{2\\pi}{\\omega}$, tần số $f = \\frac{1}{T}$.", S="6.4200", D="5.1200", recall="52%", interval="6",
      history="01/11/2026: Bình thường → S 3.10\n13/11/2026: Khó → S 6.42"),
    L(6, "Cực trị của các dạng tham số m", "TOÁN", "Mới học", "23/11/2026", "", "", "23/11/2026", "Trễ hạn", recall="52%"),
    L(7, "Lý thuyết Alkane", "HÓA", "Mới học", "25/11/2026", "", "", "25/11/2026", "Trễ hạn", recall="54%"),
    L(8, "Điện phân", "HÓA", "Mới học", "29/11/2026", "", "", "29/11/2026", "Trễ hạn", recall="63%"),
    L(9, "CSN - CSC VD VDC", "TOÁN", "Mới học", "29/11/2026", "", "", "29/11/2026", "Trễ hạn", recall="63%"),
    L(10, "Ứng dụng tích phân tính quãng đường chuyển động", "TOÁN", "Bình thường", "10/11/2026", "20/11/2026", "1", "20/11/2026", "Trễ hạn",
      S="4.1500", D="4.8000", recall="75%", interval="4", history="20/11/2026: Bình thường → S 4.15"),
    L(11, "Bài 12: Lí thuyết và các dạng câu hỏi về hoạt động giao tiếp", "VĂN", "Mới học", "27/11/2026", "", "", "27/11/2026", "Trễ hạn", recall="57%"),
    L(12, "Định luật bảo toàn động lượng", "LÝ", "Bình thường", "05/11/2026", "25/11/2026", "2", "01/12/2026", "Hôm nay cần ôn",
      S="8.3000", D="4.2000", recall="90%", interval="8", history="15/11/2026: Bình thường → S 3.90\n25/11/2026: Bình thường → S 8.30"),
    L(13, "Nguyên hàm hàm hữu tỉ", "TOÁN", "Dễ", "28/10/2026", "28/11/2026", "3", "01/12/2026", "Hôm nay cần ôn",
      S="12.5000", D="3.9000", recall="90%", interval="12", history="28/11/2026: Dễ → S 12.50"),
    L(14, "Cân bằng hóa học và nguyên lí Le Chatelier", "HÓA", "Bình thường", "02/11/2026", "26/11/2026", "2", "03/12/2026", "Chờ đặt lịch",
      S="9.1000", D="4.5000", recall="93%", interval="9"),
    L(15, "Dao động điều hòa - con lắc lò xo", "LÝ", "Khó", "15/10/2026", "29/11/2026", "4", "05/12/2026", "Chờ đặt lịch",
      S="15.2000", D="5.6000", recall="95%", interval="15"),
    L(16, "Chiến tranh thế giới thứ hai - nguyên nhân và diễn biến", "SỬ", "Bình thường", "08/11/2026", "24/11/2026", "1", "02/12/2026", "Chờ đặt lịch",
      S="7.4000", D="4.1000", recall="91%", interval="7"),
    L(17, "Hàm số lượng giác và phương trình lượng giác", "TOÁN", "Bình thường", "12/10/2026", "27/11/2026", "5", "10/12/2026", "Chờ đặt lịch",
      S="20.8000", D="3.7000", recall="96%", interval="21"),
    L(18, "Este - Lipit: tính chất và điều chế", "HÓA", "Khó", "18/11/2026", "28/11/2026", "1", "04/12/2026", "Chờ đặt lịch",
      S="5.6000", D="5.9000", recall="92%", interval="6"),
    L(19, "Sóng cơ và sự truyền sóng", "LÝ", "Bình thường", "22/11/2026", "30/11/2026", "1", "06/12/2026", "Chờ đặt lịch",
      S="6.8000", D="4.4000", recall="94%", interval="7"),
    L(20, "Cách mạng tháng Tám 1945", "SỬ", "Dễ", "01/11/2026", "25/11/2026", "2", "08/12/2026", "Chờ đặt lịch",
      S="11.3000", D="3.5000", recall="95%", interval="11"),
    L(21, "Phân tích bài thơ Tây Tiến", "VĂN", "Bình thường", "14/11/2026", "27/11/2026", "1", "05/12/2026", "Chờ đặt lịch",
      S="7.9000", D="4.0000", recall="93%", interval="8"),
    L(22, "Số phức và các phép toán", "TOÁN", "Bình thường", "25/11/2026", "30/11/2026", "1", "07/12/2026", "Chờ đặt lịch",
      S="6.1000", D="4.3000", recall="94%", interval="6"),
    L(23, "Amin - Amino axit - Protein", "HÓA", "Mới học", "01/12/2026", "", "", "01/12/2026", "Hôm nay cần ôn", recall="100%"),
    L(24, "Mạch dao động LC", "LÝ", "Mới học", "01/12/2026", "", "", "01/12/2026", "Hôm nay cần ôn", recall="100%"),
    L(25, "Phong trào yêu nước đầu thế kỉ XX", "SỬ", "Bình thường", "19/11/2026", "28/11/2026", "1", "06/12/2026", "Chờ đặt lịch",
      S="8.7000", D="4.6000", recall="94%", interval="9"),
]

notes = [
    {"row": 2, "time": "01/12/2026 08:15", "text": "Công thức cần nhớ: $p = \\frac{2}{3}n_0\\overline{W_đ}$ — áp suất khí lí tưởng theo động năng trung bình.", "subject": "LÝ"},
    {"row": 3, "time": "30/11/2026 21:40", "text": "Khi gặp giới hạn dạng vô định, thử Taylor trước khi dùng L'Hospital.", "subject": "TOÁN"},
    {"row": 4, "time": "29/11/2026 20:05", "text": "Nhớ ôn lại phần cân bằng hóa học trước thứ Sáu.", "subject": ""},
]

tasks = [
    {"row": 2, "id": "t1", "list": "Việc cần làm của tôi", "title": "Ôn 5 bài quên nhất", "desc": "", "date": "01/12/2026", "star": True, "done": False, "parent": "", "order": 1, "created": "01/12/2026"},
    {"row": 3, "id": "t2", "list": "Việc cần làm của tôi", "title": "Làm đề Hóa chương Este", "desc": "", "date": "02/12/2026", "star": False, "done": False, "parent": "", "order": 2, "created": "01/12/2026"},
    {"row": 4, "id": "t3", "list": "Việc cần làm của tôi", "title": "Đọc lại Tây Tiến", "desc": "", "date": "", "star": False, "done": False, "parent": "", "order": 3, "created": "01/12/2026"},
    {"row": 5, "id": "t4", "list": "Việc cần làm của tôi", "title": "Nộp bài tập Lý", "desc": "", "date": "30/11/2026", "star": False, "done": True, "parent": "", "order": 4, "created": "30/11/2026"},
]

seed = (
    "<script>\n"
    "/* Dữ liệu mẫu CHỈ cho bản xem trước giao diện - không có trong bản chính thức */\n"
    "try{\n"
    "  if(location.pathname.indexOf('preview-ui')>=0){\n"
    "    if(!localStorage.getItem('sb-cache-v1')) localStorage.setItem('sb-cache-v1', " + json.dumps(json.dumps({"at": 0, "lessons": lessons}, ensure_ascii=False)) + ");\n"
    "    if(!localStorage.getItem('sb-notes-v1')) localStorage.setItem('sb-notes-v1', " + json.dumps(json.dumps({"at": 0, "notes": notes}, ensure_ascii=False)) + ");\n"
    "    if(!localStorage.getItem('sb-tasks-v1')) localStorage.setItem('sb-tasks-v1', " + json.dumps(json.dumps({"at": 0, "tasks": tasks, "lists": ["Việc cần làm của tôi"]}, ensure_ascii=False)) + ");\n"
    "  }\n"
    "}catch(e){}\n"
    "</script>\n"
)

preview = out.replace("<body>", "<body>\n" + seed, 1)
assert "sb-cache-v1" in preview

# Ban xem truoc: go SDK Firebase de onAuthStateChanged(null) khong xoa du lieu mau
# tren trinh duyet chua dang nhap (ban chinh thuc giu nguyen Firebase).
for tag in (
    '<script src="https://www.gstatic.com/firebasejs/10.12.2/firebase-app-compat.js"></script>',
    '<script src="https://www.gstatic.com/firebasejs/10.12.2/firebase-auth-compat.js"></script>',
):
    assert preview.count(tag) == 1, tag
    preview = preview.replace(tag, "<!-- preview: da go Firebase SDK de giu du lieu mau -->")
io.open("/home/hatch/workspace/study-board-web/preview-ui3.html", "w", encoding="utf-8").write(preview)
print("preview bytes:", len(preview))
print("BUILD OK")
