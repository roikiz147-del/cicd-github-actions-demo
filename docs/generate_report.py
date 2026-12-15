import os
import docx
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

OUTPUT_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "BaoCao_CICD_GitHubActions_TranHaoKiet.docx",
)


def set_cell_shading(cell, fill_hex):
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shd)


def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for side, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_borders(table, color="CBD5E1", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(borders)


def add_cover_border(section):
    sectPr = section._sectPr
    pgBorders = parse_xml(
        f'<w:pgBorders {nsdecls("w")} w:offsetFrom="page">'
        f'<w:top w:val="double" w:sz="18" w:space="24" w:color="1D4ED8"/>'
        f'<w:left w:val="double" w:sz="18" w:space="24" w:color="1D4ED8"/>'
        f'<w:bottom w:val="double" w:sz="18" w:space="24" w:color="1D4ED8"/>'
        f'<w:right w:val="double" w:sz="18" w:space="24" w:color="1D4ED8"/>'
        f"</w:pgBorders>"
    )
    sectPr.append(pgBorders)


def add_page_number_footer(section):
    footer = section.footer
    footer.is_linked_to_previous = False
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)

    run_begin = p.add_run()
    run_begin.font.name = "Times New Roman"
    run_begin.font.size = Pt(11)
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    run_begin._r.append(fldChar1)

    run_instr = p.add_run()
    run_instr.font.name = "Times New Roman"
    run_instr.font.size = Pt(11)
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls("w"))
    run_instr._r.append(instrText)

    run_sep = p.add_run()
    run_sep.font.name = "Times New Roman"
    run_sep.font.size = Pt(11)
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    run_sep._r.append(fldChar2)

    run_num = p.add_run("2")
    run_num.font.name = "Times New Roman"
    run_num.font.size = Pt(11)

    run_end = p.add_run()
    run_end.font.name = "Times New Roman"
    run_end.font.size = Pt(11)
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run_end._r.append(fldChar3)


def add_toc_field(doc):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run()
    run.font.name = "Times New Roman"
    run.font.size = Pt(12)
    run._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w")))
    run._r.append(
        parse_xml(
            r'<w:instrText %s xml:space="preserve"> TOC \o "1-3" \h \z \u </w:instrText>'
            % nsdecls("w")
        )
    )
    run._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w")))
    run._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w")))


def configure_a4_margins(section):
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(2.0)


def add_prose(doc, text, indent=True, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.line_spacing = 1.3
    pf.space_before = Pt(0)
    pf.space_after = Pt(6)
    pf.first_line_indent = Cm(1.0) if indent else Cm(0)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)
    r.bold = bold
    r.italic = italic
    return p


def add_bullet(doc, lead, text):
    p = doc.add_paragraph(style="List Bullet")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.line_spacing = 1.25
    pf.space_before = Pt(0)
    pf.space_after = Pt(4)
    if lead:
        r1 = p.add_run(lead)
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(13)
        r1.bold = True
    r2 = p.add_run(text)
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(13)
    return p


def add_heading_custom(doc, text, level=1, center=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.keep_with_next = True
    pf.first_line_indent = Cm(0)
    pf.space_before = Pt(12 if level == 1 else 8)
    pf.space_after = Pt(6 if level == 1 else 4)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.bold = True
    if level == 1:
        r.font.size = Pt(14)
    elif level == 2:
        r.font.size = Pt(13)
    else:
        r.font.size = Pt(13)
        r.italic = True
    return p


def add_table_block(doc, caption, headers, rows, col_widths_cm=None):
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.keep_with_next = True
    cap.paragraph_format.space_before = Pt(8)
    cap.paragraph_format.space_after = Pt(4)
    cap.paragraph_format.first_line_indent = Cm(0)
    rc = cap.add_run(caption)
    rc.font.name = "Times New Roman"
    rc.font.size = Pt(12)
    rc.bold = True
    rc.italic = True

    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table, color="CBD5E1", sz="4")

    hdr_cells = table.rows[0].cells
    for idx, text in enumerate(headers):
        cell = hdr_cells[idx]
        set_cell_shading(cell, "EAF1F8")
        set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.15
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(11.5)
        r.bold = True

    for r_idx, row_data in enumerate(rows):
        row_cells = table.rows[r_idx + 1].cells
        for c_idx, val in enumerate(row_data):
            cell = row_cells[c_idx]
            set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            r.font.size = Pt(11.5)

    if col_widths_cm:
        for row in table.rows:
            for i, w in enumerate(col_widths_cm):
                row.cells[i].width = Cm(w)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(6)


def add_yaml_box(doc, title, yaml_text):
    t = doc.add_paragraph()
    t.paragraph_format.keep_with_next = True
    t.paragraph_format.space_before = Pt(6)
    t.paragraph_format.space_after = Pt(3)
    t.paragraph_format.first_line_indent = Cm(0)
    rt = t.add_run(title)
    rt.font.name = "Times New Roman"
    rt.font.size = Pt(12)
    rt.bold = True

    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table, color="CBD5E1", sz="6")
    cell = table.rows[0].cells[0]
    cell.width = Cm(16.0)
    set_cell_shading(cell, "F8FAFC")
    set_cell_margins(cell, top=120, bottom=120, left=160, right=160)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(yaml_text.strip())
    r.font.name = "Consolas"
    r.font.size = Pt(9.5)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(6)


def add_figure_placeholder(doc, fig_num, placeholder_desc, caption_text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table, color="94A3B8", sz="6")
    cell = table.rows[0].cells[0]
    cell.width = Cm(15.5)
    set_cell_shading(cell, "F1F5F9")
    set_cell_margins(cell, top=320, bottom=320, left=200, right=200)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER

    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.2
    r = p.add_run(f"[Hình {fig_num} — {placeholder_desc}]")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r.italic = True
    r.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_before = Pt(4)
    cap.paragraph_format.space_after = Pt(8)
    cap.paragraph_format.first_line_indent = Cm(0)
    rc = cap.add_run(f"Hình {fig_num} {caption_text}")
    rc.font.name = "Times New Roman"
    rc.font.size = Pt(12)
    rc.bold = True
    rc.italic = True


def build_cover_page(doc):
    s0 = doc.sections[0]
    configure_a4_margins(s0)
    add_cover_border(s0)

    def center_line(text, size, bold=False, italic=False, before=0, after=4, color=None):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(before)
        p.paragraph_format.space_after = Pt(after)
        p.paragraph_format.first_line_indent = Cm(0)
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(size)
        r.bold = bold
        r.italic = italic
        if color:
            r.font.color.rgb = color
        return p

    center_line("TRƯỜNG ĐẠI HỌC SƯ PHẠM THÀNH PHỐ HỒ CHÍ MINH", 13, bold=True, before=6, after=2)
    center_line("KHOA CÔNG NGHỆ THÔNG TIN", 13, bold=True, before=0, after=2)
    center_line("──────────────────────────────", 12, before=0, after=28)

    logo_tbl = doc.add_table(rows=1, cols=1)
    logo_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(logo_tbl, color="CBD5E1", sz="4")
    c = logo_tbl.rows[0].cells[0]
    c.width = Cm(6.5)
    set_cell_shading(c, "F8FAFC")
    set_cell_margins(c, top=280, bottom=280, left=120, right=120)
    lp = c.paragraphs[0]
    lp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    lr = lp.add_run("[Chỗ chèn logo Trường ĐH Sư phạm TP.HCM]")
    lr.font.name = "Times New Roman"
    lr.font.size = Pt(11)
    lr.italic = True
    lr.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    center_line("BÁO CÁO CUỐI KỲ", 16, bold=True, before=42, after=8)
    center_line("HỌC PHẦN: ĐIỆN TOÁN ĐÁM MÂY", 14, bold=True, before=0, after=28)
    center_line(
        "ĐỀ TÀI: TÌM HIỂU LUỒNG CI/CD THÔNG QUA GITHUB ACTIONS\nVỚI VERCEL VÀ GITHUB PAGES",
        15,
        bold=True,
        before=0,
        after=46,
    )

    center_line("Sinh viên thực hiện: Trần Hào Kiệt", 13, before=0, after=4)
    center_line("MSSV: 49.01.104.077", 13, before=0, after=4)
    center_line("Giảng viên hướng dẫn: ThS. Âu Bửu Long", 13, before=0, after=88)
    center_line("Thành phố Hồ Chí Minh – 2026", 13, bold=True, before=0, after=0)


def build_report():
    doc = Document()
    normal_style = doc.styles["Normal"]
    normal_style.font.name = "Times New Roman"
    normal_style.font.size = Pt(13)

    # Section 0: Cover page
    build_cover_page(doc)

    # Section 1: Main report body (no border, page numbers starting at 2)
    s1 = doc.add_section()
    configure_a4_margins(s1)
    add_page_number_footer(s1)

    # LỜI CẢM ƠN
    add_heading_custom(doc, "LỜI CẢM ƠN", level=1, center=True)
    add_prose(
        doc,
        "Em xin gửi lời cảm ơn chân thành đến ThS. Âu Bửu Long, giảng viên học phần Điện toán đám mây, cùng Khoa Công nghệ Thông tin, Trường Đại học Sư phạm Thành phố Hồ Chí Minh. Những kiến thức nền tảng về hệ phân tán, hạ tầng điện toán đám mây và mô hình cung cấp dịch vụ trên giảng đường là cơ sở quan trọng để em tiếp cận và triển khai đề tài này.",
    )
    add_prose(
        doc,
        "Báo cáo tập trung nghiên cứu quy trình Tích hợp liên tục và Triển khai liên tục (CI/CD) thông qua GitHub Actions kết hợp với hai nền tảng Public Cloud là Vercel và GitHub Pages ở mức chi phí $0. Toàn bộ mã nguồn, tệp cấu hình YAML và các kịch bản kiểm thử đều được chạy thực nghiệm trực tiếp trên kho lưu trữ GitHub công khai. Em rất mong nhận được những góp ý từ giảng viên để hoàn thiện hơn nữa kiến thức và cách trình bày.",
    )

    doc.add_page_break()

    # MỤC LỤC
    add_heading_custom(doc, "MỤC LỤC", level=1, center=True)
    add_toc_field(doc)
    toc_lines = [
        "LỜI CẢM ƠN",
        "Tóm tắt báo cáo",
        "1. Mở đầu (1.1. Bài toán và lý do chọn đề tài; 1.2. Mục tiêu nghiên cứu; 1.3. Phạm vi và phương pháp thực hiện)",
        "2. Cơ sở lý thuyết (2.1. Điện toán đám mây và Public Cloud; 2.2. Tích hợp liên tục và Triển khai liên tục; 2.3. Kiến trúc GitHub Actions; 2.4. Tổng quan Vercel và GitHub Pages)",
        "3. Kiến trúc hệ thống CI/CD và thiết kế ứng dụng mẫu (3.1. Kiến trúc tổng thể; 3.2. Thiết kế ứng dụng Node.js/Express; 3.3. Tách biệt hai đích triển khai)",
        "4. Nghiên cứu chi tiết các thành phần trong file YAML của GitHub Actions (4.1. Từ khóa YAML; 4.2. Workflow CI; 4.3. Workflow CD GitHub Pages; 4.4. Workflow CD Vercel)",
        "5. Quy trình tự động hóa đẩy code, build, test và deploy zero-touch (5.1. Luồng nhánh và cổng CI; 5.2. Luồng build và deploy zero-touch; 5.3. Bảo mật, chi phí và rủi ro)",
        "6. Thực nghiệm và kịch bản kiểm thử (6.1. Môi trường; 6.2–6.5. Bốn kịch bản Red/Green/Pages/Vercel; 6.6. Tổng hợp kết quả)",
        "7. Đánh giá và kết luận (7.1. Ưu điểm; 7.2. Hạn chế và đánh đổi; 7.3. Kết luận và hướng phát triển)",
        "Tài liệu tham khảo",
    ]
    for line in toc_lines:
        add_prose(doc, line, indent=False)

    doc.add_page_break()

    # TÓM TẮT BÁO CÁO
    add_heading_custom(doc, "Tóm tắt báo cáo", level=1, center=False)
    add_prose(
        doc,
        "Báo cáo nghiên cứu luồng Tích hợp liên tục và Triển khai liên tục (CI/CD) sử dụng GitHub Actions để tự động hóa hoàn toàn quá trình kiểm tra mã nguồn, đóng gói và phát hành ứng dụng web lên Public Cloud. Hai đích triển khai được lựa chọn là GitHub Pages (phục vụ nội dung tĩnh và thông tin build) và Vercel (vận hành ứng dụng Node.js/Express đầy đủ dưới dạng Serverless Function), đều hoạt động trên gói miễn phí $0 không yêu cầu thẻ thanh toán.",
    )
    add_prose(
        doc,
        "Về mặt cấu trúc, báo cáo phân tích sâu các thành phần cốt lõi trong tệp cấu hình YAML của GitHub Actions gồm trigger (on), runner (runs-on), jobs, cơ chế phụ thuộc tuần tự (needs), steps, action tái sử dụng (uses), biến môi trường và kho bí mật (secrets/vars). Ba workflow thực tế (ci.yml, cd-github-pages.yml và cd-vercel.yml) được xây dựng nhằm tách bạch rõ giai đoạn kiểm định trên Pull Request với giai đoạn phát hành zero-touch khi mã nguồn hợp nhất vào nhánh main.",
    )
    add_prose(
        doc,
        "Quy trình tự động hóa được kiểm chứng qua bốn kịch bản thực nghiệm trên kho lưu trữ roikiz147-del/cicd-github-actions-demo. Ở Pull Request #1, một lỗi cố ý tại endpoint /api/sum khiến bộ kiểm thử tự động thất bại (Run 49450094930) và chặn việc phát hành; sau khi khắc phục lỗi và nâng phiên bản lên 1.1.0, pipeline đạt trạng thái thành công (Run 49450213930), tạo gói dist-artifact và được hợp nhất vào nhánh main.",
    )
    add_prose(
        doc,
        "Khi hợp nhất và đẩy mã nguồn lên nhánh main (cập nhật hoàn chỉnh lên phiên bản 1.2.0 tại commit 71b57d9), hai pipeline triển khai liên tục tự động kích hoạt không cần can thiệp thủ công: GitHub Pages phát hành thành công tại https://roikiz147-del.github.io/cicd-github-actions-demo/ (Run 49458889439) và Vercel phát hành thành công ứng dụng Express tại https://cicd-github-actions-demo.vercel.app (Run 49458889482) với các endpoint /, /health và /api/sum đều phản hồi HTTP 200. Kết quả chứng minh mô hình CI/CD zero-touch giúp loại bỏ thao tác thủ công, ngăn chặn mã lỗi lên môi trường production và đảm bảo khả năng lặp lại tin cậy.",
    )

    doc.add_page_break()

    # 1. MỞ ĐẦU
    add_heading_custom(doc, "1. Mở đầu", level=1)
    add_heading_custom(doc, "1.1. Bài toán và lý do chọn đề tài", level=2)
    add_prose(
        doc,
        "Trong quy trình phát triển phần mềm truyền thống, lập trình viên sau khi hoàn tất thay đổi mã nguồn thường phải tự chạy kiểm thử trên máy cá nhân, tự đóng gói sản phẩm rồi tải thủ công lên máy chủ lưu trữ. Cách làm này dễ phát sinh sai sót do con người: quên chạy kiểm thử trước khi phát hành, khác biệt môi trường giữa máy cá nhân và máy chủ (hiện tượng \"chạy được trên máy tôi\"), hoặc gián đoạn dịch vụ khi thao tác cập nhật bằng tay.",
    )
    add_prose(
        doc,
        "Việc chỉ đưa mã nguồn lên một dịch vụ lưu trữ (hosting) chưa phải là CI/CD. Hosting đơn thuần chỉ cung cấp không gian chạy ứng dụng, trong khi CI/CD đóng vai trò dây chuyền kiểm định chất lượng và vận chuyển tự động đứng giữa lập trình viên và môi trường Public Cloud. GitHub Actions được chọn làm công cụ nghiên cứu vì tích hợp trực tiếp với kho lưu trữ mã nguồn, hỗ trợ mô tả pipeline bằng định dạng YAML rõ ràng và cung cấp sẵn máy ảo runner miễn phí cho kho lưu trữ công khai. Kết hợp cùng Vercel và GitHub Pages ở gói $0 giúp toàn bộ quy trình được kiểm chứng thực tế mà không phát sinh rào cản chi phí.",
    )

    add_heading_custom(doc, "1.2. Mục tiêu nghiên cứu", level=2)
    add_prose(
        doc,
        "Báo cáo hướng tới ba mục tiêu trọng tâm gắn với yêu cầu của đề tài:",
    )
    add_bullet(
        doc,
        "Thiết kế và mô hình hóa kiến trúc CI/CD: ",
        "Xây dựng sơ đồ kiến trúc tổng thể và sơ đồ trình tự thể hiện luồng đi của mã nguồn từ máy lập trình viên qua GitHub Actions đến hai đích Public Cloud.",
    )
    add_bullet(
        doc,
        "Phân tích cấu trúc tệp YAML trong GitHub Actions: ",
        "Giải thích vai trò của từng từ khóa (on, permissions, concurrency, jobs, needs, runs-on, steps, uses, run, environment, secrets, vars) trên ba workflow chạy thật.",
    )
    add_bullet(
        doc,
        "Chứng minh quy trình build, test và deploy zero-touch: ",
        "Xây dựng ứng dụng mẫu Node.js/Express và thực thi các kịch bản thực nghiệm từ lúc phát hiện lỗi, sửa lỗi đến khi triển khai tự động và kiểm tra sức khỏe (smoke test) sau phát hành.",
    )

    add_heading_custom(doc, "1.3. Phạm vi và phương pháp thực hiện", level=2)
    add_prose(
        doc,
        "Phạm vi thực nghiệm tập trung vào một ứng dụng web nhẹ viết bằng Node.js 20 và Express 4, sử dụng bộ kiểm thử tích hợp sẵn node:test và tập lệnh build tùy chỉnh bằng Node.js. Toàn bộ quá trình chạy trên các dịch vụ miễn phí $0 gồm GitHub (mã nguồn và GitHub Actions), GitHub Pages (Static Web Hosting) và Vercel (Serverless/PaaS cho Express API). Báo cáo không mở rộng sang cụm Kubernetes phức tạp hay cơ sở dữ liệu phân tán có tính phí.",
    )
    add_prose(
        doc,
        "Phương pháp thực hiện kết hợp đối chiếu tài liệu chính thức (GitHub Docs, Vercel Docs, chuẩn NIST SP 800-145) với thực nghiệm kiểm thử hộp đen trên pipeline thật. Mỗi bước đều thu thập nhật ký thực thi (workflow run ID, thời gian chạy, trạng thái exit code và mã phản hồi HTTP) để làm bằng chứng đối chiếu khách quan.",
    )

    # 2. CƠ SỞ LÝ THUYẾT
    add_heading_custom(doc, "2. Cơ sở lý thuyết", level=1)
    add_heading_custom(doc, "2.1. Điện toán đám mây, mô hình PaaS/Serverless và Public Cloud", level=2)
    add_prose(
        doc,
        "Theo định nghĩa NIST SP 800-145 (Mell & Grance, 2011), điện toán đám mây là mô hình cho phép truy cập mạng theo nhu cầu tới kho tài nguyên tính toán dùng chung, có thể cấp phát và thu hồi nhanh với ít thao tác quản trị. Public Cloud là mô hình triển khai trong đó hạ tầng được cung cấp mở cho công chúng bởi các nhà cung cấp dịch vụ đám mây.",
    )
    add_prose(
        doc,
        "Trong hệ sinh thái Public Cloud hiện đại, bên cạnh mô hình hạ tầng IaaS (quản lý máy ảo, mạng, hệ điều hành), mô hình PaaS (Platform as a Service) và Serverless Function giúp lập trình viên không phải cấu hình hệ điều hành hay web server thủ công. Nền tảng tự động tiếp nhận gói mã nguồn, cài đặt runtime, định tuyến HTTPS và mở rộng tài nguyên theo lượng truy cập. Điều này đặc biệt phù hợp với các pipeline CD hiện đại vì bước triển khai chỉ cần gọi giao thức chuẩn hoặc công cụ CLI của nền tảng.",
    )

    add_heading_custom(doc, "2.2. Tích hợp liên tục (CI) và Triển khai liên tục (CD)", level=2)
    add_prose(
        doc,
        "Tích hợp liên tục (Continuous Integration – CI) là thực hành kỹ thuật yêu cầu các thành viên hợp nhất thay đổi mã nguồn vào nhánh chung thường xuyên, và mỗi lần hợp nhất đều được kiểm chứng tự động bằng quá trình build và chạy bộ kiểm thử (Humble & Farley, 2010). Mục tiêu cốt lõi của CI là phát hiện sớm xung đột mã và lỗi hồi quy trước khi mã đi vào nhánh chính.",
    )
    add_prose(
        doc,
        "Triển khai liên tục (Continuous Deployment – CD) mở rộng chuỗi tự động hóa đó: mọi thay đổi đã vượt qua toàn bộ cổng kiểm tra CI sẽ được tự động đóng gói và phát hành thẳng lên môi trường production mà không cần bước duyệt hoặc thao tác thủ công trên máy chủ (zero-touch deployment). Cần phân biệt với Continuous Delivery (chỉ dừng ở mức sẵn sàng phát hành, chờ con người bấm nút xác nhận). Trong đề tài này, pipeline được thiết lập theo hướng Continuous Deployment hoàn chỉnh sau khi mã hợp nhất vào nhánh main.",
    )

    add_heading_custom(doc, "2.3. Kiến trúc và cơ chế vận hành của GitHub Actions", level=2)
    add_prose(
        doc,
        "GitHub Actions là nền tảng tự động hóa theo sự kiện (event-driven) tích hợp trực tiếp vào kho lưu trữ GitHub (GitHub, n.d.-a). Khi một sự kiện xảy ra (ví dụ: pull_request, push hoặc workflow_dispatch), bộ điều phối của GitHub đọc các tệp YAML trong thư mục .github/workflows/ và tạo lịch thực thi các job tương ứng.",
    )
    add_prose(
        doc,
        "Mỗi job chạy trên một runner độc lập — trong thực nghiệm này là máy ảo sạch ubuntu-latest do GitHub cung cấp theo từng lượt chạy (ephemeral runner). Nhờ cơ chế runner sạch, mọi bước cài đặt thư viện (npm ci), kiểm tra cú pháp, chạy test và đóng gói đều có tính lặp lại tuyệt đối và không bị ảnh hưởng bởi trạng thái tồn dư trên máy cá nhân. Sau khi kết thúc, kết quả chạy (logs, trạng thái đạt/lỗi và artifact) được lưu lại trên giao diện GitHub Actions để phục vụ truy vết.",
    )

    add_heading_custom(doc, "2.4. Tổng quan hai nền tảng Public Cloud: Vercel và GitHub Pages", level=2)
    add_prose(
        doc,
        "Hai nền tảng được chọn đại diện cho hai mô hình lưu trữ phổ biến trên Public Cloud ở chi phí $0: static web hosting (GitHub Pages) và nền tảng ứng dụng web động/Serverless (Vercel). Bảng 1 tổng hợp sự khác biệt kỹ thuật và vai trò phối hợp của hai nền tảng trong đề tài.",
    )

    add_table_block(
        doc,
        "Bảng 1 So sánh đặc điểm kỹ thuật giữa GitHub Pages và Vercel ($0 Free Tier)",
        ["Tiêu chí", "GitHub Pages", "Vercel (Hobby Free Tier)"],
        [
            ["Mô hình dịch vụ", "Static Site Hosting + CDN", "PaaS / Serverless Functions + Edge Network"],
            ["Khả năng xử lý Backend", "Không (chỉ phục vụ HTML/CSS/JS/JSON tĩnh)", "Có (chạy Node.js Express qua Serverless Function)"],
            ["Cơ chế xác thực CD", "OIDC tích hợp sẵn qua GitHub (id-token: write)", "VERCEL_TOKEN lưu trong GitHub Secrets"],
            ["Đích triển khai", "https://roikiz147-del.github.io/cicd-github-actions-demo/", "https://cicd-github-actions-demo.vercel.app"],
            ["Chi phí & điều kiện", "$0 miễn phí cho repo công khai", "$0 miễn phí, không yêu cầu thẻ tín dụng"],
        ],
        col_widths_cm=[3.5, 6.2, 6.3],
    )

    # 3. KIẾN TRÚC HỆ THỐNG CI/CD VÀ THIẾT KẾ ỨNG DỤNG MẪU
    add_heading_custom(doc, "3. Kiến trúc hệ thống CI/CD và thiết kế ứng dụng mẫu", level=1)
    add_heading_custom(doc, "3.1. Kiến trúc tổng thể luồng CI/CD", level=2)
    add_prose(
        doc,
        "Kiến trúc hệ thống gồm bốn tầng nối tiếp nhau: (1) Môi trường phát triển cục bộ của lập trình viên sử dụng Git; (2) Kho lưu trữ GitHub quản lý nhánh main và nhánh tính năng thông qua Pull Request; (3) Hệ thống GitHub Actions thực thi tự động hóa trên runner ubuntu-latest; và (4) Hai môi trường Public Cloud gồm GitHub Pages và Vercel tiếp nhận bản phát hành. Việc tách biệt giữa luồng kiểm định trên nhánh phụ và luồng phát hành trên nhánh main bảo đảm rằng không có mã lỗi nào đi thẳng ra môi trường người dùng.",
    )
    add_figure_placeholder(
        doc,
        1,
        "Sơ đồ kiến trúc tổng thể luồng CI/CD từ máy dev -> GitHub -> GitHub Actions -> GitHub Pages & Vercel",
        "Kiến trúc tổng thể luồng CI/CD với GitHub Actions, GitHub Pages và Vercel",
    )

    add_heading_custom(doc, "3.2. Thiết kế ứng dụng Node.js/Express mẫu", level=2)
    add_prose(
        doc,
        "Để minh họa đầy đủ cả khía cạnh tĩnh (static dashboard) và động (REST API, health check), ứng dụng mẫu cicd-github-actions-demo được xây dựng trên Node.js 20 và Express 4. Mã nguồn được tổ chức gọn, tách bạch logic ứng dụng (src/app.js) khỏi điểm khởi chạy cục bộ (src/server.js) và điểm vào cho nền tảng Serverless của Vercel (api/index.js). Bảng 2 liệt kê các tệp cốt lõi trong kho lưu trữ.",
    )

    add_table_block(
        doc,
        "Bảng 2 Cấu trúc mã nguồn và vai trò từng thành phần trong dự án mẫu",
        ["Đường dẫn tệp", "Thành phần / Endpoint", "Vai trò trong hệ thống CI/CD"],
        [
            ["src/app.js", "GET /, GET /health, GET /api/sum", "Ứng dụng Express trung tâm: phục vụ dashboard từ src/dashboard.js, bật CORS cho /health, /api/sum và xử lý logic API cộng hai số a, b."],
            ["src/dashboard.js", "renderDashboard(...)", "Module giao diện dashboard dùng chung (style data-terminal) cho cả Vercel và GitHub Pages, tích hợp live /health, Smoke Test /api/sum và bảng lịch sử Runs."],
            ["src/server.js", "app.listen(PORT)", "Khởi chạy máy chủ HTTP khi kiểm thử cục bộ trên cổng 3000 hoặc biến PORT."],
            ["api/index.js & vercel.json", "Vercel Serverless Entry", "Xuất đối tượng Express app và cấu hình rewrite toàn bộ đường dẫn (.*) về hàm serverless."],
            ["scripts/build.js", "npm run build", "Đóng gói thư mục dist/ và gọi renderDashboard() để sinh dist/pages/index.html kèm build-info.json cho GitHub Pages."],
            ["tests/app.test.js", "4 test cases (node:test)", "Kiểm tra tự động HTTP 200 cho /, /health, phép cộng ?a=2&b=3 và HTTP 400 khi tham số không hợp lệ."],
            ["package.json", "Scripts: lint, test, build, start", "Chuẩn hóa các lệnh kiểm tra cú pháp (node --check bao gồm src/dashboard.js), chạy test và build để GitHub Actions gọi thống nhất."],
        ],
        col_widths_cm=[4.0, 4.2, 7.8],
    )

    add_heading_custom(doc, "3.3. Tách biệt hai đích triển khai Public Cloud", level=2)
    add_prose(
        doc,
        "Thay vì gộp chung một quy trình phức tạp, hệ thống tách hai workflow CD độc lập cùng lắng nghe sự kiện trên nhánh main. Nhờ đó, mỗi nền tảng có thể sử dụng đúng cơ chế đóng gói và xác thực tối ưu nhất: GitHub Pages nhận gói tệp tĩnh dist/pages thông qua upload-pages-artifact và deploy-pages bằng token OIDC; trong khi Vercel nhận toàn bộ mã nguồn Express cùng api/index.js thông qua Vercel CLI và thực hiện smoke test trực tiếp lên endpoint /health.",
    )
    add_figure_placeholder(
        doc,
        2,
        "Sơ đồ phân tách hai nhánh triển khai CD độc lập lên GitHub Pages và Vercel",
        "Cơ chế tách biệt hai đích triển khai Public Cloud từ cùng một nhánh main",
    )

    # 4. NGHIÊN CỨU CHI TIẾT CÁC THÀNH PHẦN TRONG FILE YAML CỦA GITHUB ACTIONS
    add_heading_custom(doc, "4. Nghiên cứu chi tiết các thành phần trong file YAML của GitHub Actions", level=1)
    add_heading_custom(doc, "4.1. Cấu trúc tổng quát và bảng ánh xạ từ khóa", level=2)
    add_prose(
        doc,
        "Mỗi tệp workflow trong GitHub Actions là một tài liệu YAML đặt tại đường dẫn .github/workflows/*.yml. Khi đọc tệp YAML, hệ thống biên dịch cấu trúc thành đồ thị thực thi gồm sự kiện kích hoạt, danh sách job và chuỗi step tuần tự. Bảng 3 tổng hợp ý nghĩa của các từ khóa quan trọng xuất hiện trong ba workflow của dự án.",
    )

    add_table_block(
        doc,
        "Bảng 3 Tổng hợp các thành phần từ khóa trong tệp YAML của GitHub Actions",
        ["Từ khóa YAML", "Cấp độ", "Chức năng và cách áp dụng trong dự án"],
        [
            ["name", "Workflow", "Đặt tên hiển thị trên tab Actions của GitHub (ví dụ: CI - Lint, Test & Build)."],
            ["on", "Workflow", "Định nghĩa trigger kích hoạt: pull_request (nhánh main), push (nhánh main), workflow_dispatch (chạy tay)."],
            ["permissions", "Workflow", "Giới hạn quyền của GITHUB_TOKEN theo nguyên tắc tối thiểu (contents: read, pages: write, id-token: write)."],
            ["concurrency", "Workflow", "Ngăn nhiều lượt deploy chạy đè lên nhau (group: \"pages\", cancel-in-progress: false)."],
            ["jobs / <job_id>", "Workflow", "Khai báo các công việc chính trong pipeline; mặc định các job chạy song song trừ khi có needs."],
            ["needs", "Job", "Tạo phụ thuộc tuần tự: deploy chỉ chạy khi job test-and-build hoặc build hoàn tất thành công."],
            ["runs-on", "Job", "Chỉ định hệ điều hành máy ảo runner (ubuntu-latest)."],
            ["if", "Job / Step", "Điều kiện thực thi (ví dụ kiểm tra vars.ENABLE_VERCEL_DEPLOY == 'true' trước khi deploy)."],
            ["environment", "Job", "Gắn job với môi trường bảo vệ (github-pages, production-vercel) và hiển thị URL trực tiếp."],
            ["steps / uses / run", "Job", "Danh sách bước tuần tự: uses gọi action có sẵn (checkout@v4, setup-node@v4); run thực thi lệnh shell."],
            ["secrets / vars", "Biểu thức", "Truy cập bí mật mã hóa (secrets.VERCEL_TOKEN) hoặc biến cấu hình công khai (vars.ENABLE_VERCEL_DEPLOY)."],
        ],
        col_widths_cm=[3.6, 2.4, 10.0],
    )

    add_heading_custom(doc, "4.2. Phân tích workflow CI (ci.yml)", level=2)
    add_prose(
        doc,
        "Tệp .github/workflows/ci.yml đóng vai trò cổng kiểm soát chất lượng cho mọi Pull Request gửi vào nhánh main. Toàn bộ quy trình gồm một job duy nhất mang tên ci chạy trên ubuntu-latest, thực hiện lần lượt năm bước: kéo mã nguồn, cài đặt Node.js 20 kèm cache npm, cài đặt gói phụ thuộc chuẩn xác theo lockfile (npm ci), kiểm tra cú pháp cùng bộ test tự động, cuối cùng build và tải lên dist-artifact lưu giữ trong 7 ngày.",
    )
    add_yaml_box(
        doc,
        "Trích đoạn cấu hình .github/workflows/ci.yml:",
        """name: CI - Lint, Test & Build
on:
  pull_request:
    branches: [main]
  workflow_dispatch:

jobs:
  ci:
    name: Build & Test (Node 20)
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'
      - run: npm ci
      - run: npm run lint
      - run: npm test
      - run: npm run build
      - uses: actions/upload-artifact@v4
        with:
          name: dist-artifact
          path: dist/
          retention-days: 7""",
    )

    add_heading_custom(doc, "4.3. Phân tích workflow CD GitHub Pages (cd-github-pages.yml)", level=2)
    add_prose(
        doc,
        "Tệp .github/workflows/cd-github-pages.yml tách làm hai job rõ rệt là build và deploy, liên kết bằng khóa needs: build. Ở cấp workflow, quyền pages: write và id-token: write cho phép action deploy-pages@v4 xác thực trực tiếp qua giao thức OIDC mà không cần tạo hay lưu trữ bất kỳ mật khẩu nào. Khóa concurrency với cancel-in-progress: false bảo đảm lượt triển khai đang chạy không bị ngắt giữa chừng gây lỗi trang web.",
    )
    add_yaml_box(
        doc,
        "Trích đoạn cấu hình .github/workflows/cd-github-pages.yml:",
        """name: CD - GitHub Pages ($0 Free Tier)
on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: "pages"
  cancel-in-progress: false

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: '20', cache: 'npm' }
      - run: |
          npm ci
          npm run lint
          npm test
          npm run build
      - uses: actions/configure-pages@v5
      - uses: actions/upload-pages-artifact@v3
        with: { path: dist/pages }

  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4""",
    )

    add_heading_custom(doc, "4.4. Phân tích workflow CD Vercel (cd-vercel.yml)", level=2)
    add_prose(
        doc,
        "Tệp .github/workflows/cd-vercel.yml cũng tuân thủ nguyên tắc kiểm định trước khi phát hành thông qua hai job test-and-build và deploy-vercel. Điều kiện if ở job deploy-vercel kiểm tra biến kho lưu trữ vars.ENABLE_VERCEL_DEPLOY == 'true' (hoặc chạy tay qua workflow_dispatch), giúp người quản trị bật hoặc tắt việc triển khai Vercel linh hoạt mà không cần sửa mã YAML. Bước cuối cùng dùng Vercel CLI đẩy bản production và gọi ngay lệnh curl --fail --retry 3 tới đường dẫn /health để tự động xác nhận ứng dụng hoạt động sau khi deploy.",
    )
    add_yaml_box(
        doc,
        "Trích đoạn cấu hình .github/workflows/cd-vercel.yml:",
        """name: CD - Vercel ($0 Free Tier)
on:
  push:
    branches: [main]
  workflow_dispatch:

jobs:
  test-and-build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: '20', cache: 'npm' }
      - run: |
          npm ci
          npm run lint
          npm test
          npm run build

  deploy-vercel:
    needs: test-and-build
    if: github.event_name == 'workflow_dispatch' || vars.ENABLE_VERCEL_DEPLOY == 'true'
    runs-on: ubuntu-latest
    environment: production-vercel
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: '20' }
      - name: Deploy to Vercel Production & Smoke Test
        env:
          CLOUD_PROVIDER: vercel
        run: |
          DEPLOY_URL=$(npx --yes vercel@latest deploy --prod --yes --token="${{ secrets.VERCEL_TOKEN }}")
          echo "Deployed URL: $DEPLOY_URL"
          echo "DEPLOY_URL=$DEPLOY_URL" >> "$GITHUB_ENV"
          curl --fail --retry 3 --retry-delay 5 "$DEPLOY_URL/health" """,
    )

    # 5. QUY TRÌNH TỰ ĐỘNG HÓA ĐẨY CODE, BUILD, TEST VÀ DEPLOY ZERO-TOUCH
    add_heading_custom(doc, "5. Quy trình tự động hóa đẩy code, build, test và deploy zero-touch", level=1)
    add_heading_custom(doc, "5.1. Luồng phát triển nhánh và cổng kiểm soát chất lượng CI", level=2)
    add_prose(
        doc,
        "Quy trình chuẩn bắt đầu khi lập trình viên tạo một nhánh tính năng riêng (ví dụ: demo/ci-fail-then-fix) từ nhánh main, thực hiện chỉnh sửa và đẩy lên GitHub để mở Pull Request. Ngay thời điểm Pull Request được tạo hoặc có commit mới đẩy lên nhánh đó, GitHub Actions tự động kích hoạt ci.yml.",
    )
    add_prose(
        doc,
        "Nếu bất kỳ lệnh nào trong chuỗi npm ci -> npm run lint -> npm test -> npm run build trả về mã thoát khác 0, GitHub đánh dấu trạng thái kiểm tra thất bại (màu đỏ). Nhờ vậy, lập trình viên và người duyệt mã nhận biết ngay vị trí lỗi trong log của runner thay vì hợp nhất mã hỏng vào nhánh chính. Chỉ khi toàn bộ kiểm thử đạt yêu cầu, gói dist-artifact mới được tạo ra và Pull Request sẵn sàng để hợp nhất.",
    )
    add_figure_placeholder(
        doc,
        3,
        "Sơ đồ trình tự (Sequence Diagram) cho luồng Pull Request và cổng kiểm soát CI (Red -> Green)",
        "Trình tự xử lý Pull Request qua cổng kiểm soát chất lượng CI",
    )

    add_heading_custom(doc, "5.2. Luồng build tự động và triển khai zero-touch khi merge vào main", level=2)
    add_prose(
        doc,
        "Sau khi Pull Request vượt qua CI và được hợp nhất (merge) vào nhánh main, sự kiện push trên nhánh main lập tức kích hoạt đồng thời cd-github-pages.yml và cd-vercel.yml. Toàn bộ các bước tiếp theo diễn ra hoàn toàn tự động (zero-touch): không ai cần đăng nhập vào bảng điều khiển quản trị, không ai cần gõ lệnh tải tệp thủ công.",
    )
    add_prose(
        doc,
        "Cụ thể, pipeline tự động chạy lại bộ kiểm thử trên trạng thái mới nhất của nhánh main, thực thi script build để sinh dist/pages kèm metadata commit SHA và thời gian build, đồng thời đóng gói hàm serverless cho Vercel. Khi job kiểm tra hoàn tất, hai nền tảng Public Cloud tiếp nhận bản cập nhật mới và bước smoke test tự động xác nhận trạng thái sẵn sàng phục vụ.",
    )
    add_figure_placeholder(
        doc,
        4,
        "Sơ đồ trình tự (Sequence Diagram) cho luồng Merge vào main và Deploy zero-touch lên GitHub Pages & Vercel",
        "Trình tự build tự động và triển khai zero-touch lên Public Cloud khi merge vào main",
    )

    add_heading_custom(doc, "5.3. Bảo mật, phân quyền, chi phí và phương án xử lý rủi ro", level=2)
    add_heading_custom(doc, "5.3.1. Bảo mật và phân quyền", level=3)
    add_prose(
        doc,
        "Nguyên tắc bảo mật trọng tâm trong pipeline là không bao giờ lưu trữ mã khóa bí mật (token) trực tiếp trong mã nguồn hay tệp YAML. Đối với GitHub Pages, workflow áp dụng cơ chế xác thực không mật khẩu OIDC thông qua quyền id-token: write và giới hạn GITHUB_TOKEN chỉ được phép đọc mã nguồn (contents: read). Đối với Vercel, mã truy cập VERCEL_TOKEN được mã hóa trong GitHub Repository Secrets và chỉ được giải mã vào biến môi trường của runner khi job deploy-vercel thực thi; đồng thời GitHub tự động che giấu (mask) giá trị bí mật trong mọi dòng log.",
    )

    add_heading_custom(doc, "5.3.2. Chi phí vận hành ($0 Free Tier)", level=3)
    add_prose(
        doc,
        "Toàn bộ kiến trúc được thiết kế tuân thủ nguyên tắc $0: GitHub Actions miễn phí không giới hạn phút chạy trên runner tiêu chuẩn đối với kho lưu trữ công khai; GitHub Pages miễn phí lưu trữ và băng thông SSL cho trang tĩnh công khai; Vercel gói Hobby cung cấp hoàn toàn miễn phí việc triển khai và thực thi Serverless Functions mà không yêu cầu thẻ tín dụng. Nhờ vậy, sinh viên có thể tái lập và trình diễn toàn bộ chu trình CI/CD thực tế mà không phát sinh rủi ro tài chính.",
    )

    add_heading_custom(doc, "5.3.3. Rủi ro và phương án xử lý", level=3)
    add_prose(
        doc,
        "Trong quá trình vận hành pipeline thực tế, một số sự cố kỹ thuật có thể xảy ra ở khâu kết nối hoặc cấu hình bảo vệ của nền tảng Public Cloud. Bảng 4 tóm tắt các rủi ro thường gặp và phương án khắc phục tương ứng.",
    )

    add_table_block(
        doc,
        "Bảng 4 Các rủi ro kỹ thuật và phương án xử lý trong pipeline CI/CD",
        ["Rủi ro tiềm ẩn", "Nguyên nhân", "Phương án xử lý"],
        [
            ["Lộ token triển khai", "Đưa trực tiếp token vào mã nguồn hoặc in ra log.", "Lưu token trong GitHub Secrets, tuyệt đối không commit vào Git; thu hồi/xoay vòng token ngay nếu nghi ngờ lộ."],
            ["Smoke test / URL công khai bị chặn đăng nhập", "Nền tảng bật Deployment Protection (SSO) mặc định cho dự án mới.", "Tắt ssoProtection qua cấu hình dự án hoặc dùng curl kiểm tra mã HTTP và nội dung phản hồi thực tế."],
            ["Triển khai đè nhau khi push liên tiếp", "Hai lượt commit sát nhau cùng chạy job deploy.", "Cấu hình concurrency trong YAML để xếp hàng tuần tự, không hủy ngang tiến trình đang ghi dữ liệu."],
            ["Sai lệch phiên bản thư viện", "Dùng npm install tạo cây phụ thuộc khác máy dev.", "Dùng npm ci trong runner để cài đặt chính xác theo tệp package-lock.json đã kiểm chứng."],
        ],
        col_widths_cm=[4.2, 5.2, 6.6],
    )

    # 6. THỰC NGHIỆM VÀ KỊCH BẢN KIỂM THỬ
    add_heading_custom(doc, "6. Thực nghiệm và kịch bản kiểm thử", level=1)
    add_heading_custom(doc, "6.1. Môi trường thực nghiệm", level=2)
    add_prose(
        doc,
        "Toàn bộ thực nghiệm được triển khai trên kho lưu trữ công khai https://github.com/roikiz147-del/cicd-github-actions-demo. Bảng 5 ghi nhận thông số môi trường và các công cụ sử dụng trong quá trình kiểm thử.",
    )

    add_table_block(
        doc,
        "Bảng 5 Thông số môi trường thực nghiệm CI/CD",
        ["Thành phần", "Thông số cụ thể"],
        [
            ["Kho lưu trữ GitHub", "roikiz147-del/cicd-github-actions-demo (Public Repository)"],
            ["Runner CI/CD", "GitHub-hosted runner ubuntu-latest, Node.js 20"],
            ["Bộ kiểm thử tự động", "4 test cases viết bằng node:test và node:assert/strict"],
            ["Đích Public Cloud 1", "GitHub Pages — https://roikiz147-del.github.io/cicd-github-actions-demo/"],
            ["Đích Public Cloud 2", "Vercel (Hobby Free) — https://cicd-github-actions-demo.vercel.app"],
        ],
        col_widths_cm=[5.0, 11.0],
    )

    add_heading_custom(doc, "6.2. Kịch bản 1: CI chặn mã lỗi trên Pull Request #1 (Red)", level=2)
    add_prose(
        doc,
        "Để chứng minh vai trò cổng kiểm soát chất lượng của CI, nhánh demo/ci-fail-then-fix được tạo từ main. Tại commit 550d187, hàm xử lý GET /api/sum trong src/app.js bị cố ý sửa từ phép cộng (a + b) thành phép trừ (a - b), sau đó mở Pull Request #1 vào nhánh main.",
    )
    add_prose(
        doc,
        "Kết quả: Workflow CI - Lint, Test & Build (Run ID 49450094930) tự động kích hoạt, vượt qua bước kiểm tra cú pháp npm run lint nhưng thất bại ngay tại bước Run automated tests sau 16 giây do test case GET /api/sum?a=2&b=3 kỳ vọng kết quả 5 nhưng nhận về -1. Các bước build và đóng gói phía sau bị bỏ qua hoàn toàn, ngăn chặn mã lỗi đi vào nhánh chính.",
    )
    add_figure_placeholder(
        doc,
        5,
        "Ảnh chụp màn hình GitHub Actions Run 49450094930 báo đỏ (X) tại bước Run automated tests",
        "Kết quả thực nghiệm Kịch bản 1 — CI phát hiện lỗi logic và chặn Pull Request #1",
    )

    add_heading_custom(doc, "6.3. Kịch bản 2: Sửa lỗi, CI đạt và tạo build artifact (Green)", level=2)
    add_prose(
        doc,
        "Trên cùng Pull Request #1, commit 3e8423f khôi phục phép cộng (a + b) trong src/app.js đồng thời nâng phiên bản ứng dụng từ 1.0.0 lên 1.1.0 rồi đẩy lên nhánh demo/ci-fail-then-fix.",
    )
    add_prose(
        doc,
        "Kết quả: Workflow CI (Run ID 49450213930) tự động chạy lại và hoàn tất thành công trong 15 giây. Toàn bộ 4/4 test cases đạt 100%, bước Build artifact tạo gói phân phối sạch và bước Upload build artifact lưu trữ thành công tệp nén dist-artifact trên GitHub Actions. Sau đó, Pull Request #1 được hợp nhất vào nhánh main.",
    )
    add_figure_placeholder(
        doc,
        6,
        "Ảnh chụp màn hình GitHub Actions Run 49450213930 báo xanh (✓) và artifact dist-artifact trên PR #1",
        "Kết quả thực nghiệm Kịch bản 2 — CI vượt qua 4/4 test cases và tạo dist-artifact",
    )

    add_heading_custom(doc, "6.4. Kịch bản 3: Triển khai zero-touch lên GitHub Pages", level=2)
    add_prose(
        doc,
        "Khi mã nguồn phiên bản 1.2.0 (commit 71b57d9, tích hợp dashboard data-terminal dùng chung) được đẩy lên nhánh main, workflow CD - GitHub Pages ($0 Free Tier) (Run ID 49458889439) tự động kích hoạt mà không cần thao tác thủ công. Job Lint, Test & Build Pages chạy trong 14 giây để tạo thư mục dist/pages, tiếp theo job Deploy to GitHub Pages chạy trong 14 giây để xuất bản lên hạ tầng GitHub Pages.",
    )
    add_prose(
        doc,
        "Kiểm tra thực tế bằng yêu cầu HTTP tới địa chỉ công khai https://roikiz147-del.github.io/cicd-github-actions-demo/ trả về mã trạng thái HTTP 200 OK, hiển thị đầy đủ giao diện dashboard, phiên bản 1.2.0, mã commit SHA 71b57d9 và liên kết tới tệp build-info.json.",
    )
    add_figure_placeholder(
        doc,
        7,
        "Ảnh chụp màn hình CD Run 49458889439 và trang web live trên GitHub Pages (v1.2.0)",
        "Kết quả thực nghiệm Kịch bản 3 — Triển khai tự động và truy cập thành công GitHub Pages",
    )

    add_heading_custom(doc, "6.5. Kịch bản 4: Triển khai zero-touch lên Vercel và kiểm chứng API", level=2)
    add_prose(
        doc,
        "Sau khi cấu hình biến ENABLE_VERCEL_DEPLOY=true và bí mật VERCEL_TOKEN, workflow CD - Vercel ($0 Free Tier) (Run ID 49458889482 tại commit 71b57d9) thực thi job Test & Build trong 14 giây và job Deploy to Vercel trong 35 giây. Quá trình kiểm chứng thực tế phát hiện dự án mới trên Vercel mặc định bật tính năng bảo vệ đăng nhập (ssoProtection); sau khi tắt tùy chọn này qua cấu hình dự án, toàn bộ ba endpoint công khai trên tên miền production đều phản hồi chuẩn xác:",
    )
    add_bullet(doc, "GET https://cicd-github-actions-demo.vercel.app/: ", "HTTP 200 OK, hiển thị giao diện dashboard data-terminal của ứng dụng Express.")
    add_bullet(doc, "GET https://cicd-github-actions-demo.vercel.app/health: ", "HTTP 200 OK, trả về JSON {\"status\":\"ok\",\"version\":\"1.2.0\",\"cloud\":\"vercel\",\"timestamp\":...}.")
    add_bullet(doc, "GET https://cicd-github-actions-demo.vercel.app/api/sum?a=2&b=3: ", "HTTP 200 OK, trả về JSON {\"a\":2,\"b\":3,\"sum\":5}.")

    add_figure_placeholder(
        doc,
        8,
        "Ảnh chụp màn hình CD Run 49458889482 và kết quả gọi API /health, /api/sum trên Vercel (v1.2.0)",
        "Kết quả thực nghiệm Kịch bản 4 — Triển khai tự động và kiểm chứng REST API trên Vercel",
    )

    add_heading_custom(doc, "6.6. Tổng hợp kết quả thực nghiệm", level=2)
    add_prose(
        doc,
        "Bảng 6 tổng hợp toàn bộ bốn lượt chạy thực nghiệm đã được xác minh trên GitHub Actions và hai môi trường Public Cloud.",
    )

    add_table_block(
        doc,
        "Bảng 6 Tổng hợp các lượt chạy thực nghiệm CI/CD trên kho lưu trữ",
        ["Kịch bản", "Workflow / Run ID", "Commit / Nhánh", "Thời gian", "Kết quả xác minh"],
        [
            ["1. Chặn mã lỗi", "ci.yml / 49450094930", "550d187 (PR #1)", "16 giây", "Thất bại tại Run automated tests; chặn merge mã lỗi."],
            ["2. Sửa lỗi & build", "ci.yml / 49450213930", "3e8423f (PR #1)", "15 giây", "Thành công 4/4 tests; xuất dist-artifact."],
            ["3. Deploy GitHub Pages", "cd-github-pages.yml / 49458889439", "71b57d9 (main)", "14s + 14s", "Thành công; trang tĩnh v1.2.0 HTTP 200 OK."],
            ["4. Deploy Vercel API", "cd-vercel.yml / 49458889482", "71b57d9 (main)", "14s + 35s", "Thành công; v1.2.0, cloud: vercel, /, /health, /api/sum HTTP 200 OK."],
        ],
        col_widths_cm=[3.2, 4.2, 2.8, 1.8, 4.0],
    )

    # 7. ĐÁNH GIÁ VÀ KẾT LUẬN
    add_heading_custom(doc, "7. Đánh giá và kết luận", level=1)
    add_heading_custom(doc, "7.1. Ưu điểm của kiến trúc", level=2)
    add_prose(
        doc,
        "Mô hình CI/CD xây dựng bằng GitHub Actions kết hợp Vercel và GitHub Pages giải quyết triệt để bài toán tự động hóa ở mức chi phí $0. Thứ nhất, mọi thay đổi đều đi qua máy ảo sạch ubuntu-latest nên loại bỏ hoàn toàn sai lệch môi trường. Thứ hai, sự tách bạch giữa CI trên Pull Request và CD trên nhánh main giúp chặn đứng lỗi ngay từ sớm. Thứ ba, việc kết hợp cả GitHub Pages và Vercel chứng minh tính linh hoạt của kiến trúc: cùng một mã nguồn có thể tự động sinh vừa trang tài liệu/dashboard tĩnh, vừa dịch vụ API động.",
    )

    add_heading_custom(doc, "7.2. Hạn chế và đánh đổi", level=2)
    add_prose(
        doc,
        "Do triển khai ở gói miễn phí $0, hệ thống chấp nhận một số giới hạn kỹ thuật: hàm serverless trên Vercel có độ trễ khởi động nguội (cold start) nếu lâu không có truy cập và không giữ trạng thái kết nối lâu dài (như WebSocket) trên gói Hobby; GitHub Pages chỉ phục vụ tệp tĩnh nên không chạy được API phía máy chủ. Ngoài ra, bộ kiểm thử mẫu mới gồm 4 test tích hợp cơ bản, chưa bao gồm kiểm thử tải (load test) hay kiểm thử bảo mật chuyên sâu (SAST/DAST).",
    )

    add_heading_custom(doc, "7.3. Kết luận và hướng phát triển", level=2)
    add_prose(
        doc,
        "Báo cáo đã hoàn thành đầy đủ các mục tiêu đặt ra: hệ thống hóa cơ sở lý thuyết CI/CD, phân tích chi tiết các thành phần YAML trong ba tệp workflow thực tế, mô tả quy trình đẩy code, build, test và deploy zero-touch lên Public Cloud, đồng thời kiểm chứng thành công qua bốn kịch bản thực nghiệm sống trên GitHub Pages và Vercel.",
    )
    add_prose(
        doc,
        "Trong hướng phát triển tiếp theo, pipeline có thể mở rộng thêm bước quét lỗ hổng phụ thuộc (npm audit hoặc Dependabot), tích hợp thông báo kết quả build qua Webhook/Discord, bổ sung môi trường Staging trước khi lên Production và triển khai quy tắc Branch Protection yêu cầu bắt buộc pass CI mới cho phép bấm nút Merge trên GitHub.",
    )

    # TÀI LIỆU THAM KHẢO
    add_heading_custom(doc, "Tài liệu tham khảo", level=1)
    refs = [
        "GitHub. (n.d.-a). Understanding GitHub Actions. GitHub Docs. https://docs.github.com/en/actions/get-started/understand-github-actions",
        "GitHub. (n.d.-b). Workflow syntax for GitHub Actions. GitHub Docs. https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax",
        "GitHub. (n.d.-c). Using GitHub Pages with GitHub Actions. GitHub Docs. https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages",
        "Humble, J., & Farley, D. (2010). Continuous Delivery: Reliable Software Releases through Build, Test, and Deployment Automation. Addison-Wesley Professional.",
        "Mell, P., & Grance, T. (2011). The NIST definition of cloud computing (NIST Special Publication 800-145). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-145",
        "Vercel. (n.d.). Deploying Express apps and Vercel CLI reference. Vercel Documentation. https://vercel.com/docs/frameworks/backend/express",
        "Đề cương thực hiện đề tài – Học phần Điện toán đám mây (COMP1313). (2026). Khoa Công nghệ Thông tin, Trường Đại học Sư phạm Thành phố Hồ Chí Minh.",
    ]
    for ref in refs:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf = p.paragraph_format
        pf.line_spacing = 1.25
        pf.space_before = Pt(0)
        pf.space_after = Pt(6)
        pf.left_indent = Cm(1.0)
        pf.first_line_indent = Cm(-1.0)
        r = p.add_run(ref)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12.5)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    doc.save(OUTPUT_PATH)
    print(f"Generated: {OUTPUT_PATH}")


if __name__ == "__main__":
    build_report()
