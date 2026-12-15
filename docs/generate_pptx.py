import os
import zipfile
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

# Paths
REPO_ROOT = r"C:\Users\Aqua\.gemini\antigravity\scratch\cicd-github-actions-demo"
DOCX_PATH = os.path.join(REPO_ROOT, "docs", "BaoCao_CICD_GitHubActions_TranHaoKiet.docx")
TEMPLATE_PATH = r"C:\Users\Aqua\.gemini\antigravity\brain\16aee848-81dc-4ae5-a115-69485a0223e4\.user_uploaded\media_1797308606692_f6cf9798.pptx"
DASHBOARD_IMG = os.path.join(REPO_ROOT, ".taste-skill", "inspect", "desktop-fold.jpg")
MEDIA_DIR = r"C:\Users\Aqua\.gemini\antigravity\brain\16aee848-81dc-4ae5-a115-69485a0223e4\scratch\pptx_media"
OUT_PPTX = os.path.join(REPO_ROOT, "docs", "ThuyetTrinh_CICD_GitHubActions_TranHaoKiet.pptx")

# Strict monochrome black/gray/white palette
BLACK = RGBColor(0x11, 0x11, 0x11)
CODE_HDR = RGBColor(0x26, 0x26, 0x26)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GRAY_SOFT = RGBColor(0xF3, 0xF4, 0xF6)
BORDER = RGBColor(0xCC, 0xCC, 0xCC)
BORDER_STRONG = RGBColor(0x11, 0x11, 0x11)

TEXT_DARK = RGBColor(0x11, 0x11, 0x11)
TEXT_MUTED = RGBColor(0x40, 0x40, 0x40)
TEXT_LIGHT = RGBColor(0x66, 0x66, 0x66)
TEXT_ON_DARK = RGBColor(0xF3, 0xF4, 0xF6)
TEXT_ON_DARK_SUB = RGBColor(0xD1, 0xD5, 0xDB)

FONT_UI = "Segoe UI"
FONT_CODE = "Consolas"


def extract_media():
    os.makedirs(MEDIA_DIR, exist_ok=True)
    needed = ["image2.png", "image3.png", "image6.png", "image7.png", "image8.png", "image10.png"]
    paths = {}
    with zipfile.ZipFile(DOCX_PATH, "r") as z:
        for name in needed:
            arcname = f"word/media/{name}"
            if arcname not in z.namelist():
                raise FileNotFoundError(f"Missing {arcname} in {DOCX_PATH}")
            out_path = os.path.join(MEDIA_DIR, name)
            with open(out_path, "wb") as f:
                f.write(z.read(arcname))
            paths[name] = out_path
    if not os.path.exists(DASHBOARD_IMG):
        raise FileNotFoundError(f"Missing dashboard screenshot: {DASHBOARD_IMG}")
    paths["dashboard"] = DASHBOARD_IMG
    return paths


def add_rect(slide, x, y, w, h, fill=None, line=None, line_pt=1.0, rounded=False):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if rounded:
        try:
            shp.adjustments[0] = 0.04
        except Exception:
            pass
    if fill is not None:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    else:
        shp.fill.background()
    if line is not None:
        shp.line.color.rgb = line
        shp.line.width = Pt(line_pt)
    else:
        shp.line.fill.background()
    return shp


def add_textbox(slide, x, y, w, h, text="", font_name=FONT_UI, font_size=12, bold=False,
                color=TEXT_DARK, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, line_spacing=1.16):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    if text:
        p = tf.paragraphs[0]
        p.alignment = align
        p.line_spacing = line_spacing
        r = p.add_run()
        r.text = text
        r.font.name = font_name
        r.font.size = Pt(font_size)
        r.font.bold = bold
        r.font.color.rgb = color
    return tb


def add_bullets(slide, x, y, w, h, items, font_size=12, color=TEXT_DARK, bullet_char="▪ ",
                space_after=6, line_spacing=1.16, font_name=FONT_UI):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = line_spacing
        if isinstance(item, tuple):
            lead, rest = item
            r0 = p.add_run()
            r0.text = bullet_char
            r0.font.name = font_name
            r0.font.size = Pt(font_size)
            r0.font.bold = True
            r0.font.color.rgb = BLACK

            r1 = p.add_run()
            r1.text = lead + " "
            r1.font.name = font_name
            r1.font.size = Pt(font_size)
            r1.font.bold = True
            r1.font.color.rgb = color

            r2 = p.add_run()
            r2.text = rest
            r2.font.name = font_name
            r2.font.size = Pt(font_size)
            r2.font.bold = False
            r2.font.color.rgb = color
        else:
            r0 = p.add_run()
            r0.text = bullet_char
            r0.font.name = font_name
            r0.font.size = Pt(font_size)
            r0.font.bold = True
            r0.font.color.rgb = BLACK

            r1 = p.add_run()
            r1.text = item
            r1.font.name = font_name
            r1.font.size = Pt(font_size)
            r1.font.color.rgb = color
    return tb


def fit_image_in_box(slide, img_path, box_x, box_y, box_w, box_h):
    with Image.open(img_path) as im:
        iw, ih = im.size
    img_ratio = iw / ih
    box_ratio = box_w / box_h
    if img_ratio > box_ratio:
        w = box_w
        h = w / img_ratio
        x = box_x
        y = box_y + (box_h - h) / 2.0
    else:
        h = box_h
        w = h * img_ratio
        y = box_y
        x = box_x + (box_w - w) / 2.0
    return slide.shapes.add_picture(img_path, Inches(x), Inches(y), width=Inches(w), height=Inches(h))


def add_pill(slide, x, y, w, h, text, fill, color, font_size=10, font_name=FONT_UI, bold=True, line=None):
    add_rect(slide, x, y, w, h, fill=fill, line=line, line_pt=1.0, rounded=True)
    add_textbox(slide, x + 0.05, y, w - 0.10, h, text, font_name=font_name, font_size=font_size,
                bold=bold, color=color, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)


def setup_content_slide(slide, title_text, slide_num, total=10):
    """Preserve HCMUE template background/title styling, remove empty content placeholder, add subtle slide num."""
    title_ph = slide.shapes.title
    if title_ph is not None:
        title_ph.left = Inches(0.45)
        title_ph.top = Inches(0.88)
        title_ph.width = Inches(12.15)
        title_ph.height = Inches(0.82)
        tf = title_ph.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title_text
        for run in p.runs:
            run.font.size = Pt(32)

    to_remove = [ph for ph in slide.placeholders if ph.placeholder_format.idx != 0]
    for ph in to_remove:
        el = ph._element
        el.getparent().remove(el)

    add_textbox(slide, 0.45, 7.14, 1.5, 0.25, f"{slide_num} / {total}",
                font_size=9.5, bold=True, color=TEXT_LIGHT)


def set_notes(slide, text):
    notes_slide = slide.notes_slide
    notes_slide.notes_text_frame.text = text.strip()


def build_presentation(media):
    prs = Presentation(TEMPLATE_PATH)
    content_layout = prs.slide_layouts[1]

    # =========================================================================
    # SLIDE 1: TRANG BÌA (Native HCMUE Title Slide)
    # =========================================================================
    s1 = prs.slides[0]
    t_ph = s1.placeholders[0]
    t_ph.left = Inches(1.1)
    t_ph.top = Inches(1.35)
    t_ph.width = Inches(11.13)
    t_ph.height = Inches(2.25)
    tf1 = t_ph.text_frame
    tf1.word_wrap = True
    tf1.clear()
    p_t = tf1.paragraphs[0]
    p_t.alignment = PP_ALIGN.CENTER
    p_t.line_spacing = 1.15
    r_t = p_t.add_run()
    r_t.text = "TÌM HIỂU LUỒNG CI/CD THÔNG QUA\nGITHUB ACTIONS VỚI VERCEL VÀ GITHUB PAGES"
    r_t.font.size = Pt(36)
    r_t.font.bold = True

    sub_ph = s1.placeholders[1]
    sub_ph.left = Inches(1.1)
    sub_ph.top = Inches(3.68)
    sub_ph.width = Inches(11.13)
    sub_ph.height = Inches(1.45)
    tf_sub = sub_ph.text_frame
    tf_sub.word_wrap = True
    tf_sub.clear()
    sub_lines = [
        ("Đề tài 10 · Học phần Điện toán đám mây (COMP1313)", 18, True),
        ("GVHD: ThS. Âu Bửu Long   |   SVTH: Trần Hào Kiệt – MSSV: 49.01.104.077", 15, False),
        ("Hệ thống thực nghiệm v1.2.0 · Năm 2026", 14, False),
    ]
    for i, (line, sz, is_b) in enumerate(sub_lines):
        p = tf_sub.paragraphs[0] if i == 0 else tf_sub.add_paragraph()
        p.alignment = PP_ALIGN.CENTER
        p.space_after = Pt(6)
        r = p.add_run()
        r.text = line
        r.font.size = Pt(sz)
        r.font.bold = is_b

    set_notes(s1, """[Thời lượng: 0.5 phút]
Kính chào Thầy và các bạn. Em là Trần Hào Kiệt, MSSV 49.01.104.077.
Hôm nay em xin trình bày Đề tài 10 của học phần Điện toán đám mây: Tìm hiểu luồng CI/CD thông qua GitHub Actions với Vercel và GitHub Pages.
Bài báo cáo gồm 2 phần: khoảng 10 phút trình bày kiến trúc, cấu trúc YAML và kết quả thực nghiệm, sau đó là 4 đến 5 phút demo trực tiếp trên hệ thống v1.2.0 đang chạy thực tế với chi phí 0 đồng.""")

    # =========================================================================
    # SLIDE 2: BÀI TOÁN & KHÁI NIỆM CI/CD
    # =========================================================================
    s2 = prs.slides[1]
    setup_content_slide(s2, "BÀI TOÁN & KHÁI NIỆM CI/CD", 2)

    add_rect(s2, 0.45, 1.78, 5.95, 2.66, fill=WHITE, line=BORDER, rounded=True)
    add_pill(s2, 0.68, 1.96, 2.05, 0.28, "TRƯỚC ĐÂY · THỦ CÔNG", fill=GRAY_SOFT, color=BLACK, font_size=9.5, line=BORDER)
    add_textbox(s2, 0.68, 2.32, 5.50, 0.30, "Quy trình build và upload rời rạc", font_size=14.5, bold=True, color=BLACK)
    add_bullets(s2, 0.68, 2.68, 5.50, 1.65, [
        ("Phụ thuộc thao tác tay:", "Lập trình viên tự chạy test, nén file rồi upload qua SSH hoặc web."),
        ("Lệch môi trường:", "Code chạy tốt ở máy cá nhân nhưng lỗi trên server vì khác runtime."),
        ("Phát hiện lỗi muộn:", "Quên chạy test hoặc lint khiến lỗi lọt thẳng lên môi trường công khai."),
    ], font_size=11.5, space_after=6)

    add_rect(s2, 6.65, 1.78, 5.95, 2.66, fill=WHITE, line=BORDER_STRONG, line_pt=1.25, rounded=True)
    add_pill(s2, 6.88, 1.96, 2.55, 0.28, "GIẢI PHÁP · CI/CD ZERO-TOUCH", fill=BLACK, color=WHITE, font_size=9.5)
    add_textbox(s2, 6.88, 2.32, 5.50, 0.30, "Chuẩn hóa và tự động hóa toàn trình", font_size=14.5, bold=True, color=BLACK)
    add_bullets(s2, 6.88, 2.68, 5.50, 1.65, [
        ("Cổng kiểm soát tự động:", "Mọi Pull Request đều phải vượt qua lint, test và build trước khi merge."),
        ("Runner đồng nhất:", "Thực thi trên máy ảo ubuntu-latest sạch, loại bỏ sai khác máy dev."),
        ("Zero-touch Deploy:", "Merge vào nhánh main là tự phát hành lên Public Cloud không cần SSH."),
    ], font_size=11.5, space_after=6)

    pillars = [
        ("CI · CONTINUOUS INTEGRATION", "Tích hợp liên tục",
         "Tự động kiểm tra cú pháp, chạy kiểm thử và đóng gói mỗi khi có commit hoặc Pull Request, phát hiện lỗi ngay tại thời điểm phát triển."),
        ("CD · CONTINUOUS DEPLOYMENT", "Phát hành liên tục",
         "Khi code đã qua cổng CI và hợp nhất vào nhánh main, pipeline tự động đẩy bản dựng mới lên Public Cloud mà không cần duyệt thủ công."),
        ("ZERO-TOUCH DEPLOY", "Triển khai không chạm",
         "Loại bỏ hoàn toàn bước copy file, SSH hay thao tác tay trên dashboard cloud; toàn bộ log và artifact được lưu vết minh bạch trên GitHub."),
    ]
    for i, (tag, title, desc) in enumerate(pillars):
        px = 0.45 + i * 4.12
        add_rect(s2, px, 4.64, 3.91, 2.36, fill=WHITE, line=BORDER, rounded=True)
        add_textbox(s2, px + 0.20, 4.82, 3.52, 0.24, tag, font_size=9.8, bold=True, color=TEXT_MUTED)
        add_textbox(s2, px + 0.20, 5.08, 3.52, 0.32, title, font_size=14.5, bold=True, color=BLACK)
        add_textbox(s2, px + 0.20, 5.46, 3.52, 1.42, desc, font_size=11.5, color=TEXT_MUTED, line_spacing=1.20)

    set_notes(s2, """[Thời lượng: 1 phút]
Trước khi đi vào cấu hình, slide này giải thích bài toán thực tế. Khi triển khai thủ công, lập trình viên thường build trên máy cá nhân rồi tự upload lên server. Cách này dễ phát sinh lệch phiên bản môi trường và dễ bỏ sót bước kiểm thử.
Với CI/CD, chúng ta tách thành 3 khái niệm cốt lõi:
- CI (Continuous Integration): mỗi lần mở Pull Request hoặc push code, hệ thống tự động chạy lint, test và build để chặn lỗi sớm.
- CD (Continuous Deployment): khi code sạch được merge vào main, pipeline tự động phát hành lên Public Cloud.
- Zero-touch Deploy: toàn bộ quá trình từ Git đến live URL không cần SSH hay bấm nút thủ công.""")

    # =========================================================================
    # SLIDE 3: KIẾN TRÚC TỔNG THỂ CI/CD
    # =========================================================================
    s3 = prs.slides[2]
    setup_content_slide(s3, "KIẾN TRÚC TỔNG THỂ CI/CD", 3)

    add_rect(s3, 0.45, 1.78, 7.65, 5.22, fill=WHITE, line=BORDER, rounded=True)
    fit_image_in_box(s3, media["image2.png"], 0.62, 1.90, 7.31, 4.64)
    add_textbox(s3, 0.62, 6.62, 7.31, 0.30,
                "Hình 1: Kiến trúc tổng thể Dev -> GitHub -> GitHub Actions -> GitHub Pages & Vercel",
                font_size=10.5, bold=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    layers = [
        ("01", "Môi trường phát triển cục bộ", "Lập trình viên viết mã nguồn Node.js và quản lý phiên bản bằng Git."),
        ("02", "Kho lưu trữ GitHub", "Quản lý nhánh main, tiếp nhận Pull Request và lưu Secrets / Variables."),
        ("03", "GitHub Actions Runner", "Máy ảo ubuntu-latest tự động chạy workflow CI kiểm thử và workflow CD."),
        ("04", "Hai đích Public Cloud", "Phát hành song song bản Static lên GitHub Pages và API Serverless lên Vercel."),
    ]
    for idx, (num, head, desc) in enumerate(layers):
        ly = 1.78 + idx * 1.06
        add_rect(s3, 8.32, ly, 4.28, 0.94, fill=WHITE, line=BORDER, rounded=True)
        add_pill(s3, 8.48, ly + 0.14, 0.42, 0.28, num, fill=BLACK, color=WHITE, font_size=10)
        add_textbox(s3, 9.00, ly + 0.12, 3.46, 0.26, head, font_size=12, bold=True, color=BLACK)
        add_textbox(s3, 9.00, ly + 0.40, 3.46, 0.48, desc, font_size=10.5, color=TEXT_MUTED, line_spacing=1.14)

    add_rect(s3, 8.32, 6.04, 4.28, 0.96, fill=GRAY_SOFT, line=BORDER_STRONG, line_pt=1.25, rounded=True)
    add_textbox(s3, 8.50, 6.13, 3.94, 0.24, "CHI PHÍ THỰC NGHIỆM: $0", font_size=11, bold=True, color=BLACK)
    add_textbox(s3, 8.50, 6.38, 3.94, 0.56,
                "Tách riêng Static Hosting (GitHub Pages) và Serverless Node.js (Vercel) để chứng minh luồng đa đám mây miễn phí.",
                font_size=10.2, color=TEXT_MUTED, line_spacing=1.14)

    set_notes(s3, """[Thời lượng: 1.5 phút]
Đây là sơ đồ kiến trúc tổng thể gồm 4 tầng nối tiếp nhau của hệ thống.
Ở tầng 1, lập trình viên phát triển ứng dụng Node.js trên máy cá nhân và đẩy commit lên tầng 2 là kho lưu trữ GitHub.
Tầng 3 là GitHub Actions chạy trên runner ubuntu-latest: khi có Pull Request, workflow CI sẽ chạy kiểm thử; khi merge vào nhánh main, hai workflow CD được kích hoạt độc lập.
Tầng 4 là hai đích Public Cloud với vai trò bổ trợ nhau: GitHub Pages phục vụ giao diện tĩnh với tốc độ cao, còn Vercel chạy Serverless Functions để xử lý các API động như /health và /api/sum. Toàn bộ hệ thống vận hành với chi phí 0 đồng.""")

    # =========================================================================
    # SLIDE 4: GIẢI PHẪU FILE YAML GITHUB ACTIONS
    # =========================================================================
    s4 = prs.slides.add_slide(content_layout)
    setup_content_slide(s4, "GIẢI PHẪU FILE YAML GITHUB ACTIONS", 4)

    add_rect(s4, 0.45, 1.78, 5.55, 5.22, fill=BLACK, line=BORDER_STRONG, rounded=False)
    add_rect(s4, 0.45, 1.78, 5.55, 0.38, fill=CODE_HDR)
    add_textbox(s4, 0.65, 1.84, 4.6, 0.26, ".github/workflows/ci.yml & cd-*.yml",
                font_name=FONT_CODE, font_size=10, bold=True, color=WHITE)

    yaml_lines = [
        "name: CI - Lint, Test & Build",
        "on:",
        "  pull_request: { branches: [main] }",
        "  push: { branches: [main] }",
        "",
        "permissions:",
        "  contents: read",
        "",
        "concurrency:",
        "  group: ci-${{ github.ref }}",
        "  cancel-in-progress: true",
        "",
        "jobs:",
        "  build-and-test:",
        "    runs-on: ubuntu-latest",
        "    steps:",
        "      - uses: actions/checkout@v4",
        "      - uses: actions/setup-node@v4",
        "        with: { node-version: 20 }",
        "      - run: npm ci",
        "      - run: npm run lint",
        "      - run: npm test",
        "      - run: npm run build",
        "",
        "# Trong CD workflow (cd-vercel.yml):",
        "# needs: verify",
        "# env: { VERCEL_TOKEN: ${{ secrets.VERCEL_TOKEN }} }",
    ]
    add_textbox(s4, 0.62, 2.22, 5.22, 4.70, "\n".join(yaml_lines),
                font_name=FONT_CODE, font_size=9.2, color=TEXT_ON_DARK, line_spacing=1.12)

    yaml_cards = [
        ("1. name & on", "Định danh & Sự kiện",
         "Gắn tên hiển thị trên tab Actions và khai báo trigger như pull_request hoặc push vào nhánh main."),
        ("2. permissions", "Phân quyền tối thiểu",
         "Giới hạn quyền GITHUB_TOKEN theo từng workflow: CI chỉ cần contents: read, Pages thêm pages: write và id-token: write."),
        ("3. concurrency", "Chống chồng chéo job",
         "Đặt cancel-in-progress: true để tự hủy lượt chạy cũ khi push nhiều commit liên tiếp trên cùng nhánh."),
        ("4. jobs & runs-on", "Công việc & Runner",
         "Mỗi job chạy trên máy ảo Ubuntu sạch (ubuntu-latest), đảm bảo tách biệt hoàn toàn giữa các lần kiểm thử."),
        ("5. steps: uses vs run", "Action sẵn dùng & Shell",
         "uses gọi action có sẵn (checkout, setup-node); run thực thi lệnh CLI trực tiếp như npm ci, npm test, npm run build."),
        ("6. needs & secrets", "Phụ thuộc & Nạp bí mật",
         "needs buộc job deploy chỉ chạy khi job verify thành công; secrets nạp VERCEL_TOKEN an toàn không lộ mã nguồn."),
    ]
    for idx, (tag, title, desc) in enumerate(yaml_cards):
        col = idx % 2
        row = idx // 2
        cx = 6.22 + col * 3.24
        cy = 1.78 + row * 1.78
        add_rect(s4, cx, cy, 3.14, 1.66, fill=WHITE, line=BORDER, rounded=True)
        add_textbox(s4, cx + 0.14, cy + 0.12, 2.86, 0.22, tag, font_name=FONT_CODE, font_size=10, bold=True, color=TEXT_MUTED)
        add_textbox(s4, cx + 0.14, cy + 0.36, 2.86, 0.26, title, font_size=12, bold=True, color=BLACK)
        add_textbox(s4, cx + 0.14, cy + 0.66, 2.86, 0.92, desc, font_size=10.3, color=TEXT_MUTED, line_spacing=1.15)

    set_notes(s4, """[Thời lượng: 1.5 phút]
Để đáp ứng yêu cầu nghiên cứu file YAML của GitHub Actions, bên trái là đoạn cấu hình thực tế trong repo và bên phải là 6 thành phần cốt lõi:
1. name và on: đặt tên workflow và định nghĩa sự kiện kích hoạt là pull_request hoặc push vào main.
2. permissions: áp dụng nguyên tắc phân quyền tối thiểu, job CI chỉ có quyền đọc mã nguồn.
3. concurrency: nếu push 2 commit liên tiếp, lượt chạy cũ tự hủy để tiết kiệm thời gian runner.
4. jobs và runs-on: cấp một máy ảo ubuntu-latest mới tinh cho mỗi job.
5. steps: phân biệt giữa uses để gọi action cộng đồng như checkout@v4 và run để chạy lệnh npm.
6. needs và secrets: dùng needs để khóa điều kiện job deploy chỉ chạy sau verify, và dùng secrets để nạp VERCEL_TOKEN bảo mật.
[Gợi ý hỏi đáp]: uses gọi một module action đóng gói sẵn từ Marketplace, còn run chạy trực tiếp lệnh shell trên runner.""")

    # =========================================================================
    # SLIDE 5: CẤU TRÚC DỰ ÁN & 3 WORKFLOWS
    # =========================================================================
    s5 = prs.slides.add_slide(content_layout)
    setup_content_slide(s5, "CẤU TRÚC DỰ ÁN & 3 WORKFLOWS", 5)

    wfs = [
        ("ci.yml", "Cổng kiểm soát chất lượng", "Trigger: pull_request / push (main)",
         "Chạy npm ci -> lint -> 4/4 test -> build và lưu dist-artifact làm bằng chứng."),
        ("cd-pages.yml", "Triển khai Static Hosting", "Trigger: push main + workflow_dispatch",
         "Build dist/pages kèm metadata commit, deploy lên GitHub Pages qua OIDC."),
        ("cd-vercel.yml", "Triển khai Serverless Node.js", "Trigger: push main + biến repo",
         "Chạy job verify trước, sau đó deploy bản Serverless qua VERCEL_TOKEN."),
    ]
    for i, (fname, title, trig, desc) in enumerate(wfs):
        wx = 0.45 + i * 4.12
        add_rect(s5, wx, 1.78, 3.91, 1.72, fill=WHITE, line=BORDER, rounded=True)
        add_pill(s5, wx + 0.16, 1.92, 1.45, 0.26, fname, fill=BLACK, color=WHITE, font_size=9.5, font_name=FONT_CODE)
        add_textbox(s5, wx + 0.16, 2.24, 3.58, 0.26, title, font_size=12.5, bold=True, color=BLACK)
        add_textbox(s5, wx + 0.16, 2.50, 3.58, 0.22, trig, font_name=FONT_CODE, font_size=9.2, color=TEXT_MUTED)
        add_textbox(s5, wx + 0.16, 2.76, 3.58, 0.66, desc, font_size=10.5, color=TEXT_MUTED, line_spacing=1.15)

    add_rect(s5, 0.45, 3.68, 7.25, 3.32, fill=WHITE, line=BORDER, rounded=True)
    fit_image_in_box(s5, media["image3.png"], 0.60, 3.78, 6.95, 2.80)
    add_textbox(s5, 0.60, 6.64, 6.95, 0.28,
                "Hình 2: Cơ chế tách biệt hai đích triển khai Public Cloud từ nhánh main",
                font_size=10, bold=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    add_rect(s5, 7.92, 3.68, 4.68, 3.32, fill=GRAY_SOFT, line=BORDER_STRONG, line_pt=1.25, rounded=True)
    add_textbox(s5, 8.14, 3.84, 4.24, 0.24, "KIẾN TRÚC CODE BẢN v1.2.0", font_size=10, bold=True, color=TEXT_MUTED)
    add_textbox(s5, 8.14, 4.10, 4.24, 0.32, "Shared Renderer src/dashboard.js", font_size=14, bold=True, color=BLACK)
    add_bullets(s5, 8.14, 4.48, 4.24, 2.40, [
        ("Một nguồn giao diện duy nhất:", "Hàm renderDashboard() phục vụ đồng thời cả Vercel (src/app.js) và GitHub Pages (scripts/build.js)."),
        ("Tích hợp Smoke Test API:", "Bảng /api/sum gửi request trực tiếp từ trình duyệt tới Serverless endpoint."),
        ("Hỗ trợ CORS:", "src/app.js bật Access-Control-Allow-Origin: * giúp bản tĩnh trên GitHub Pages kiểm tra chéo được API trên Vercel."),
    ], font_size=10.8, space_after=6)

    set_notes(s5, """[Thời lượng: 1 phút]
Thay vì viết một file YAML khổng lồ khó bảo trì, em tách thành 3 workflow rõ ràng: ci.yml lo kiểm thử, cd-pages.yml và cd-vercel.yml cùng lắng nghe nhánh main để triển khai song song. Như ở Hình 2, hai luồng CD chạy độc lập nên nếu một nền tảng gặp sự cố mạng thì nền tảng còn lại không bị ảnh hưởng.
Về mặt mã nguồn ứng dụng bản v1.2.0, cả Vercel và GitHub Pages dùng chung một bộ renderer tại src/dashboard.js. Riêng src/app.js trên Vercel mở header CORS để trang tĩnh trên GitHub Pages cũng có thể gọi thử nghiệm API /health và /api/sum theo thời gian thực.""")

    # =========================================================================
    # SLIDE 6: CỔNG KIỂM SOÁT CI: RED -> GREEN
    # =========================================================================
    s6 = prs.slides.add_slide(content_layout)
    setup_content_slide(s6, "CỔNG KIỂM SOÁT CI: KỊCH BẢN RED -> GREEN", 6)

    timeline = [
        ("1", "Tạo PR #1 có lỗi cố ý", "Commit 550d187 làm sai logic hàm sum"),
        ("2", "CI tự động chặn merge · RED", "Lint pass nhưng Test fail (exit code 1)"),
        ("3", "Sửa lỗi & push lại · GREEN", "Commit 3e8423f đạt 4/4 test + artifact"),
    ]
    for i, (num, head, sub) in enumerate(timeline):
        tx = 0.45 + i * 4.16
        add_rect(s6, tx, 1.78, 3.83, 0.76, fill=WHITE, line=BORDER_STRONG if i > 0 else BORDER, line_pt=1.2, rounded=True)
        add_pill(s6, tx + 0.14, 1.94, 0.34, 0.30, num, fill=BLACK, color=WHITE, font_size=10)
        add_textbox(s6, tx + 0.56, 1.86, 3.16, 0.26, head, font_size=11.5, bold=True, color=BLACK)
        add_textbox(s6, tx + 0.56, 2.14, 3.16, 0.32, sub, font_size=10, color=TEXT_MUTED)
        if i < 2:
            add_textbox(s6, tx + 3.84, 1.96, 0.30, 0.34, "→", font_size=15, bold=True, color=TEXT_LIGHT, align=PP_ALIGN.CENTER)

    add_rect(s6, 0.45, 2.70, 5.95, 4.30, fill=WHITE, line=BORDER, rounded=True)
    add_pill(s6, 0.65, 2.86, 2.85, 0.28, "FAIL · Run 49450094930 · 16s",
             fill=GRAY_SOFT, color=BLACK, font_size=9.5, font_name=FONT_CODE, line=BORDER_STRONG)
    add_textbox(s6, 3.70, 2.88, 2.50, 0.26, "Hình 5 · PR #1 bị chặn", font_size=10, bold=True, color=TEXT_MUTED, align=PP_ALIGN.RIGHT)
    fit_image_in_box(s6, media["image6.png"], 0.65, 3.24, 5.55, 2.40)
    add_bullets(s6, 0.65, 5.76, 5.55, 1.15, [
        ("Bước thất bại:", "Vượt qua npm run lint nhưng dừng ngay ở Run automated tests với exit code 1."),
        ("Ý nghĩa kiểm soát:", "GitHub đánh dấu trạng thái đỏ trên PR #1, ngăn không cho code lỗi lọt vào main."),
    ], font_size=10.8, space_after=5)

    add_rect(s6, 6.65, 2.70, 5.95, 4.30, fill=WHITE, line=BORDER_STRONG, line_pt=1.25, rounded=True)
    add_pill(s6, 6.85, 2.86, 2.85, 0.28, "PASS · Run 49450213930 · 15s",
             fill=BLACK, color=WHITE, font_size=9.5, font_name=FONT_CODE)
    add_textbox(s6, 9.90, 2.88, 2.50, 0.26, "Hình 6 · Đạt 4/4 test", font_size=10, bold=True, color=TEXT_MUTED, align=PP_ALIGN.RIGHT)
    fit_image_in_box(s6, media["image7.png"], 6.85, 3.24, 5.55, 2.40)
    add_bullets(s6, 6.85, 5.76, 5.55, 1.15, [
        ("Kết quả sau khi sửa:", "Toàn bộ 4/4 test cases đạt 100%, hoàn tất trong 15 giây."),
        ("Xuất artifact:", "Tự động build và lưu gói dist-artifact để kiểm tra lại bản dựng trước khi merge."),
    ], font_size=10.8, space_after=5)

    set_notes(s6, """[Thời lượng: 1.5 phút]
Để chứng minh cổng CI thực sự hoạt động chứ không chỉ chạy cho có, em thực hiện kịch bản Red-to-Green trên Pull Request số 1.
Đầu tiên, em cố ý sửa sai hàm cộng trong commit 550d187. Workflow ci.yml ở Run 49450094930 lập tức báo đỏ sau 16 giây tại bước Run automated tests, dù bước lint cú pháp vẫn qua. Nhờ vậy lỗi logic bị chặn trước khi merge.
Sau khi sửa đúng code và push commit 3e8423f vào cùng PR, Run 49450213930 chạy lại trong 15 giây, đạt 4/4 test cases và đóng gói thành công dist-artifact. Lúc này PR mới sẵn sàng để merge vào main.""")

    # =========================================================================
    # SLIDE 7: TRIỂN KHAI ZERO-TOUCH LÊN 2 PUBLIC CLOUD
    # =========================================================================
    s7 = prs.slides.add_slide(content_layout)
    setup_content_slide(s7, "TRIỂN KHAI ZERO-TOUCH LÊN 2 PUBLIC CLOUD", 7)

    add_rect(s7, 0.45, 1.78, 5.95, 4.38, fill=WHITE, line=BORDER, rounded=True)
    add_textbox(s7, 0.65, 1.92, 3.10, 0.30, "GitHub Pages · Static Hosting", font_size=14, bold=True, color=BLACK)
    add_pill(s7, 3.84, 1.92, 2.36, 0.28, "Run 49458889439 · 28s",
             fill=BLACK, color=WHITE, font_size=9.2, font_name=FONT_CODE)
    fit_image_in_box(s7, media["image8.png"], 0.65, 2.30, 5.55, 2.30)
    add_bullets(s7, 0.65, 4.72, 5.55, 1.35, [
        ("Tiến trình:", "Job build chạy 14s tạo dist/pages, job deploy chạy 14s."),
        ("Xác thực OIDC:", "Dùng id-token ngắn hạn, không cần lưu API key tĩnh."),
        ("URL công khai:", "roikiz147-del.github.io/cicd-github-actions-demo/"),
    ], font_size=10.8, space_after=5)

    add_rect(s7, 6.65, 1.78, 5.95, 4.38, fill=WHITE, line=BORDER, rounded=True)
    add_textbox(s7, 6.85, 1.92, 3.10, 0.30, "Vercel · Serverless Node.js", font_size=14, bold=True, color=BLACK)
    add_pill(s7, 10.04, 1.92, 2.36, 0.28, "Run 49458889482 · 49s",
             fill=BLACK, color=WHITE, font_size=9.2, font_name=FONT_CODE)
    fit_image_in_box(s7, media["image10.png"], 6.85, 2.30, 5.55, 2.30)
    add_bullets(s7, 6.85, 4.72, 5.55, 1.35, [
        ("Tiến trình:", "Job verify chạy 14s, job deploy-vercel chạy 35s."),
        ("Xác thực Token:", "Sử dụng VERCEL_TOKEN được mã hóa trong GitHub Secrets."),
        ("URL công khai:", "cicd-github-actions-demo.vercel.app/ (kèm /health, /api/sum)"),
    ], font_size=10.8, space_after=5)

    add_rect(s7, 0.45, 6.30, 12.15, 0.70, fill=GRAY_SOFT, line=BORDER_STRONG, line_pt=1.25, rounded=True)
    add_textbox(s7, 0.65, 6.38, 11.75, 0.54,
                "Kết luận luồng CD: Chỉ sau 1 thao tác merge vào main (commit 71b57d9), hai workflow tự động kích hoạt song song và đưa bản v1.2.0 lên cả 2 Public Cloud trong dưới 50 giây — không cần SSH hay thao tác thủ công.",
                font_size=11.5, bold=True, color=BLACK, valign=MSO_ANCHOR.MIDDLE)

    set_notes(s7, """[Thời lượng: 1.5 phút]
Sau khi code sạch được merge vào nhánh main ở commit 71b57d9 của bản v1.2.0, hai workflow CD tự động chạy song song:
- Bên trái là GitHub Pages với Run 49458889439: hoàn tất trong 28 giây gồm 14 giây build và 14 giây deploy. GitHub Pages dùng cơ chế OIDC token ngắn hạn nên không phải tạo hay quản lý khóa bí mật tĩnh.
- Bên phải là Vercel với Run 49458889482: chạy verify 14 giây rồi deploy Serverless Function mất 35 giây, tổng 49 giây, sử dụng VERCEL_TOKEN lưu trong GitHub Secrets.
Chỉ từ một lần push hoặc merge, bản v1.2.0 đã live trên cả 2 đám mây công khai trong chưa đầy 1 phút.
[Gợi ý hỏi đáp]: Vì sao dùng OIDC cho Pages mà vẫn dùng Token cho Vercel? Do GitHub Pages tích hợp native OIDC với GitHub Actions, còn Vercel CLI trong phạm vi đồ án dùng VERCEL_TOKEN lưu dạng Encrypted Secret.""")

    # =========================================================================
    # SLIDE 8: KẾT QUẢ THỰC NGHIỆM v1.2.0 & BẢO MẬT
    # =========================================================================
    s8 = prs.slides.add_slide(content_layout)
    setup_content_slide(s8, "KẾT QUẢ THỰC NGHIỆM v1.2.0 & BẢO MẬT", 8)

    kpis = [
        ("$0", "Chi phí Public Cloud", "Miễn phí hoàn toàn trên GitHub & Vercel"),
        ("4 / 4", "Automated Tests", "Đạt 100% trước mọi lần phát hành"),
        ("15s – 49s", "Thời gian Pipeline", "Phản hồi nhanh từ lúc push đến live"),
        ("2 Cloud", "Đích triển khai", "Static Hosting + Serverless API"),
    ]
    for i, (val, lbl, sub) in enumerate(kpis):
        kx = 0.45 + i * 3.09
        add_rect(s8, kx, 1.78, 2.89, 1.12, fill=WHITE, line=BORDER_STRONG if i == 0 else BORDER,
                 line_pt=1.25 if i == 0 else 1.0, rounded=True)
        add_textbox(s8, kx + 0.16, 1.88, 2.56, 0.42, val, font_size=21, bold=True, color=BLACK)
        add_textbox(s8, kx + 0.16, 2.32, 2.56, 0.24, lbl, font_size=11, bold=True, color=BLACK)
        add_textbox(s8, kx + 0.16, 2.56, 2.56, 0.26, sub, font_size=9.5, color=TEXT_MUTED)

    rows_data = [
        ["Tiêu chí", "GitHub Pages", "Vercel"],
        ["Mô hình triển khai", "Static Hosting (HTML/CSS/JS từ dist/pages)", "Serverless Node.js Runtime (Express-style handler)"],
        ["Cơ chế xác thực", "OIDC Token ngắn hạn (id-token: write)", "Encrypted Secret (secrets.VERCEL_TOKEN)"],
        ["Run ID bản v1.2.0", "49458889439 (commit 71b57d9)", "49458889482 (commit 71b57d9)"],
        ["Tổng thời gian chạy", "28 giây (14s build + 14s deploy)", "49 giây (14s verify + 35s deploy)"],
        ["Kiểm chứng live", "HTTP 200 OK · Dashboard v1.2.0", "HTTP 200 OK · /health & /api/sum (200 / 400)"],
    ]
    tbl_shape = s8.shapes.add_table(len(rows_data), 3, Inches(0.45), Inches(3.06), Inches(12.15), Inches(2.48))
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(2.65)
    tbl.columns[1].width = Inches(4.75)
    tbl.columns[2].width = Inches(4.75)
    for r_idx, row in enumerate(rows_data):
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_idx, c_idx)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            if r_idx == 0:
                cell.fill.fore_color.rgb = BLACK
            elif r_idx % 2 == 1:
                cell.fill.fore_color.rgb = WHITE
            else:
                cell.fill.fore_color.rgb = GRAY_SOFT
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            run = p.add_run()
            run.text = val
            run.font.name = FONT_UI
            run.font.size = Pt(10.5 if r_idx > 0 else 11)
            run.font.bold = (r_idx == 0 or c_idx == 0)
            run.font.color.rgb = WHITE if r_idx == 0 else BLACK

    secs = [
        ("Least Privilege", "Phân quyền permissions riêng từng workflow; CI chỉ có quyền đọc contents: read."),
        ("Encrypted Secrets", "VERCEL_TOKEN mã hóa tại GitHub Secrets, tuyệt đối không hardcode trong mã nguồn."),
        ("OIDC Token ngắn hạn", "GitHub Pages xác thực bằng token tạm thời cấp theo từng lượt chạy, tự hết hạn ngay."),
    ]
    for i, (stitle, sdesc) in enumerate(secs):
        sx = 0.45 + i * 4.12
        add_rect(s8, sx, 5.72, 3.91, 1.28, fill=GRAY_SOFT, line=BORDER, line_pt=1.0, rounded=True)
        add_textbox(s8, sx + 0.16, 5.84, 3.58, 0.24, f"BẢO MẬT · {stitle.upper()}", font_size=10, bold=True, color=BLACK)
        add_textbox(s8, sx + 0.16, 6.14, 3.58, 0.74, sdesc, font_size=10.8, color=TEXT_MUTED, line_spacing=1.18)

    set_notes(s8, """[Thời lượng: 1 phút]
Slide này tổng kết các chỉ số thực nghiệm của bản v1.2.0. Với chi phí 0 đồng, toàn bộ bộ test 4/4 đều pass, thời gian phản hồi từ lúc push code đến khi lên cloud chỉ từ 15 đến 49 giây.
Bảng đối chiếu cho thấy sự khác biệt rõ ràng giữa hai nền tảng: GitHub Pages chạy Static Hosting nhanh hơn với 28 giây và dùng OIDC, còn Vercel mất 49 giây nhưng đổi lại có môi trường Serverless Node.js để phục vụ API thật.
Cuối cùng là 3 lớp bảo mật bắt buộc trong quy trình: phân quyền tối thiểu permissions, mã hóa Secrets và sử dụng OIDC token ngắn hạn.""")

    # =========================================================================
    # SLIDE 9: KỊCH BẢN DEMO TRỰC TIẾP
    # =========================================================================
    s9 = prs.slides.add_slide(content_layout)
    setup_content_slide(s9, "KỊCH BẢN DEMO TRỰC TIẾP (4–5 PHÚT)", 9)

    add_rect(s9, 0.45, 1.78, 7.50, 4.62, fill=WHITE, line=BORDER, rounded=True)
    fit_image_in_box(s9, media["dashboard"], 0.60, 1.88, 7.20, 4.12)
    add_textbox(s9, 0.60, 6.06, 7.20, 0.26,
                "Giao diện Data-Terminal v1.2.0 với khu vực Smoke Test /api/sum mở rộng phục vụ demo",
                font_size=10, bold=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    demo_steps = [
        ("1", "Mở 2 trang Live", "Mở đồng thời bản Vercel và GitHub Pages, đối chiếu trạng thái v1.2.0."),
        ("2", "Chạy Smoke Test /api/sum", "Bấm 3 preset: 2 + 3 (200 OK), 15 + 27 (200 OK), và Lỗi 400 (abc + 3)."),
        ("3", "Đối chiếu GitHub Actions", "Mở tab Actions xem Run đỏ 49450094930 và Run xanh 49458889482."),
        ("4", "Live Push (nếu đủ thời gian)", "Chỉnh 1 dòng nhỏ, push lên main và quan sát pipeline tự chạy."),
    ]
    for i, (num, title, desc) in enumerate(demo_steps):
        dy = 1.78 + i * 1.18
        add_rect(s9, 8.15, dy, 4.45, 1.06, fill=WHITE, line=BORDER, rounded=True)
        add_pill(s9, 8.32, dy + 0.15, 0.36, 0.30, num, fill=BLACK, color=WHITE, font_size=10.5)
        add_textbox(s9, 8.80, dy + 0.13, 3.66, 0.28, title, font_size=12.5, bold=True, color=BLACK)
        add_textbox(s9, 8.80, dy + 0.42, 3.66, 0.56, desc, font_size=10.5, color=TEXT_MUTED, line_spacing=1.15)

    add_rect(s9, 0.45, 6.52, 12.15, 0.48, fill=BLACK, rounded=True)
    add_textbox(s9, 0.62, 6.58, 11.80, 0.36,
                "Vercel: https://cicd-github-actions-demo.vercel.app   |   GitHub Pages: https://roikiz147-del.github.io/cicd-github-actions-demo/",
                font_name=FONT_CODE, font_size=10.2, bold=True, color=WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)

    set_notes(s9, """[Thời lượng: 4–5 phút Demo trực tiếp]
Bây giờ em xin chuyển sang trình duyệt để demo trực tiếp hệ thống v1.2.0 đang hoạt động:
Bước 1: Em mở hai đường dẫn live trên Vercel và GitHub Pages. Trên màn hình dashboard có hiển thị trạng thái kết nối và lịch sử workflow thực tế từ GitHub API.
Bước 2: Em test trực tiếp endpoint Serverless tại mục Smoke Test /api/sum bằng 3 nút preset: 2 + 3 trả về HTTP 200 OK với sum = 5; 15 + 27 trả về 42; và trường hợp Lỗi 400 khi nhập abc + 3 để chứng minh API có validate đầu vào.
Bước 3: Em chuyển sang tab GitHub Actions trên repo để Thầy và các bạn xem lại log Run đỏ 49450094930 của PR #1 và Run xanh 49458889482 của lần deploy v1.2.0.
Bước 4: Nếu mạng ổn định và còn thời gian, em có thể push thử một thay đổi nhỏ để cả lớp quan sát workflow tự động chạy.""")

    # =========================================================================
    # SLIDE 10: TỔNG KẾT & HỎI ĐÁP
    # =========================================================================
    s10 = prs.slides.add_slide(content_layout)
    setup_content_slide(s10, "TỔNG KẾT & HỎI ĐÁP", 10)

    add_rect(s10, 0.45, 1.78, 5.95, 3.78, fill=WHITE, line=BORDER_STRONG, line_pt=1.25, rounded=True)
    add_pill(s10, 0.68, 1.96, 2.00, 0.28, "KẾT QUẢ ĐẠT ĐƯỢC", fill=BLACK, color=WHITE, font_size=9.5)
    add_bullets(s10, 0.68, 2.38, 5.50, 3.00, [
        ("Hoàn thành đầy đủ Đề tài 10:", "Xây dựng sơ đồ kiến trúc, phân tích YAML và mô tả trọn vẹn quy trình CI/CD zero-touch."),
        ("Chứng minh thực nghiệm rõ ràng:", "Kịch bản Red -> Green trên PR #1 và hệ thống v1.2.0 chạy thực tế trên 2 Public Cloud với chi phí $0."),
        ("Đảm bảo tính tái lập và an toàn:", "Tách 3 workflow sạch sẽ, áp dụng least privilege, Secrets và OIDC token ngắn hạn."),
    ], font_size=12, space_after=12, line_spacing=1.22)

    add_rect(s10, 6.65, 1.78, 5.95, 3.78, fill=WHITE, line=BORDER, rounded=True)
    add_pill(s10, 6.88, 1.96, 2.45, 0.28, "HẠN CHẾ & HƯỚNG MỞ RỘNG", fill=GRAY_SOFT, color=BLACK, font_size=9.5, line=BORDER)
    add_bullets(s10, 6.88, 2.38, 5.50, 3.00, [
        ("Chưa có Staging & Auto-Rollback:", "Hiện đẩy thẳng lên production sau merge; cần bổ sung bước kiểm tra healthcheck để rollback tự động nếu lỗi."),
        ("Chưa đóng gói Container:", "Ứng dụng Node.js chạy trực tiếp trên Serverless/Static; có thể mở rộng sang Docker cho workload phức tạp."),
        ("Siết chặt bảo vệ nhánh:", "Bật Branch Protection Rulesets bắt buộc CI xanh mới cho phép merge và giám sát log tập trung."),
    ], font_size=12, space_after=12, line_spacing=1.22)

    add_rect(s10, 0.45, 5.74, 12.15, 1.26, fill=BLACK, rounded=True)
    add_textbox(s10, 0.75, 5.88, 11.55, 0.42,
                "Cảm ơn Thầy và các bạn đã lắng nghe · Mời đặt câu hỏi (Q&A)",
                font_size=19, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_textbox(s10, 0.75, 6.36, 11.55, 0.36,
                "Repository: https://github.com/roikiz147-del/cicd-github-actions-demo",
                font_name=FONT_CODE, font_size=11, color=TEXT_ON_DARK_SUB, align=PP_ALIGN.CENTER)

    set_notes(s10, """[Thời lượng: 0.5 phút]
Tổng kết lại, đồ án đã hoàn thành toàn bộ luồng CI/CD tự động hóa từ khâu viết code, kiểm thử Red-to-Green trên Pull Request, đến triển khai zero-touch lên 2 Public Cloud với chi phí 0 đồng.
Trong tương lai, hệ thống có thể mở rộng thêm môi trường staging, cơ chế tự động rollback khi healthcheck thất bại và đóng gói Docker cho các dịch vụ lớn hơn.
Em xin cảm ơn Thầy và các bạn đã lắng nghe. Em rất mong nhận được câu hỏi và góp ý từ Thầy và các bạn.
[Gợi ý Q&A nếu thầy hỏi vì sao không dùng AWS/Azure như tên đề tài gốc]: Trong quá trình thực hiện, tài khoản AWS/Azure miễn phí yêu cầu xác minh thẻ quốc tế và thời gian chờ kích hoạt kéo dài. Em đã chuyển sang cặp GitHub Pages và Vercel để đảm bảo quy tắc 0 đồng cho sinh viên mà vẫn giữ nguyên 100% bản chất kiến trúc CI/CD, phân quyền OIDC/Secrets và tách biệt Static với Serverless trên Public Cloud.""")

    prs.save(OUT_PPTX)
    return OUT_PPTX


if __name__ == "__main__":
    media = extract_media()
    out = build_presentation(media)
    print(f"Generated: {out} ({os.path.getsize(out)} bytes)")
