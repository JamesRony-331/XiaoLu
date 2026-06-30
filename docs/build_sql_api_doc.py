from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUT = "docs/database-and-api-guide.docx"
TABLE_WIDTH_DXA = 9360
TABLE_INDENT_DXA = 120


def set_run_font(run, font="Calibri", east_asia="Microsoft YaHei"):
    run.font.name = font
    run._element.rPr.rFonts.set(qn("w:eastAsia"), east_asia)


def set_cell_margins(cell, top=80, start=120, bottom=80, end=120):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for margin, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{margin}"))
        if node is None:
            node = OxmlElement(f"w:{margin}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.first_child_found_in("w:shd")
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_table_borders(table, color="D9E2EC"):
    tbl_pr = table._tbl.tblPr
    borders = tbl_pr.first_child_found_in("w:tblBorders")
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        tag = f"w:{edge}"
        element = borders.find(qn(tag))
        if element is None:
            element = OxmlElement(tag)
            borders.append(element)
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), "6")
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), color)


def set_table_geometry(table, widths):
    table.autofit = False
    table.allow_autofit = False

    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.first_child_found_in("w:tblW")
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(TABLE_WIDTH_DXA))
    tbl_w.set(qn("w:type"), "dxa")

    tbl_ind = tbl_pr.first_child_found_in("w:tblInd")
    if tbl_ind is None:
        tbl_ind = OxmlElement("w:tblInd")
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn("w:w"), str(TABLE_INDENT_DXA))
    tbl_ind.set(qn("w:type"), "dxa")

    tbl_grid = table._tbl.tblGrid
    for grid_col in list(tbl_grid):
        tbl_grid.remove(grid_col)
    for width in widths:
        col = OxmlElement("w:gridCol")
        col.set(qn("w:w"), str(int(width * 1440)))
        tbl_grid.append(col)

    for row in table.rows:
        for idx, width in enumerate(widths):
            cell = row.cells[idx]
            cell.width = Inches(width)
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_w = tc_pr.first_child_found_in("w:tcW")
            if tc_w is None:
                tc_w = OxmlElement("w:tcW")
                tc_pr.append(tc_w)
            tc_w.set(qn("w:w"), str(int(width * 1440)))
            tc_w.set(qn("w:type"), "dxa")


def set_cell_text(cell, text, bold=False, color=None, size=8.5):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(str(text))
    run.bold = bold
    run.font.size = Pt(size)
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    set_run_font(run)
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    set_cell_margins(cell)


def add_table(doc, headers, rows, widths, font_size=8.5):
    table = doc.add_table(rows=1, cols=len(headers))
    set_table_borders(table)
    for i, header in enumerate(headers):
        set_cell_text(table.rows[0].cells[i], header, bold=True, color="0B2545", size=font_size)
        set_cell_shading(table.rows[0].cells[i], "E8EEF5")
    for row_data in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row_data):
            set_cell_text(cells[i], value, size=font_size)
    set_table_geometry(table, widths)
    doc.add_paragraph()
    return table


def add_kv_table(doc, rows):
    return add_table(doc, ["项目", "说明"], rows, [1.55, 4.95])


def add_bullets(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.left_indent = Inches(0.375)
        p.paragraph_format.first_line_indent = Inches(-0.188)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.25
        run = p.add_run(item)
        set_run_font(run)


def configure_styles(doc):
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.header_distance = Inches(0.492)
    section.footer_distance = Inches(0.492)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.25

    title = styles["Title"]
    title.font.name = "Calibri"
    title._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    title.font.size = Pt(22)
    title.font.bold = True
    title.font.color.rgb = RGBColor(11, 37, 69)
    title.paragraph_format.space_after = Pt(10)

    for name, size, before, after, color in [
        ("Heading 1", 16, 18, 10, "2E74B5"),
        ("Heading 2", 13, 14, 7, "2E74B5"),
        ("Heading 3", 12, 10, 5, "1F4D78"),
    ]:
        style = styles[name]
        style.font.name = "Calibri"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(color)
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.line_spacing = 1.25


def add_doc_header_footer(doc):
    header = doc.sections[0].header.paragraphs[0]
    header.text = "小鹿智慧社区数据库表与接口说明"
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for run in header.runs:
        set_run_font(run)
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(85, 85, 85)

    footer = doc.sections[0].footer.paragraphs[0]
    footer.text = "Database & API Reference | Spring Boot + 微信小程序"
    footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for run in footer.runs:
        set_run_font(run)
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(85, 85, 85)


def add_table_schema(doc, table_name, purpose, row_count, indexes, rows, notes):
    doc.add_heading(table_name, level=2)
    add_kv_table(doc, [["用途", purpose], ["当前行数", row_count], ["主要索引", indexes]])
    add_table(doc, ["字段", "类型", "约束/默认值", "业务含义"], rows, [1.55, 1.25, 1.8, 1.9], font_size=8)
    add_bullets(doc, notes)


def add_endpoint(doc, title, meta, params, logic):
    doc.add_heading(title, level=2)
    add_kv_table(doc, meta)
    if params:
        add_table(doc, ["字段", "位置", "规则", "说明"], params, [1.15, 0.8, 2.0, 2.55], font_size=8)
    add_bullets(doc, logic)


def main():
    doc = Document()
    configure_styles(doc)
    add_doc_header_footer(doc)

    doc.add_heading("小鹿智慧社区数据库表与接口说明", level=0)
    p = doc.add_paragraph()
    run = p.add_run("本文件按当前 social 数据库中已经存在的表结构，说明各表字段含义、索引约束、接口清单、鉴权方式以及每个接口背后的核心业务逻辑。")
    set_run_font(run)
    p = doc.add_paragraph()
    run = p.add_run("本地服务基址：http://localhost:5050；数据库：social；统一响应对象：ResponseVO。")
    set_run_font(run)

    doc.add_heading("一、总体关系", level=1)
    add_table(
        doc,
        ["模块", "主要表", "主要接口", "说明"],
        [
            ["首页", "app_banner, app_notice, app_activity", "/home/banners, /home/notices, /activity/list", "首页轮播、公告和推荐活动都从数据库动态读取。"],
            ["用户", "app_user", "/user/register, /user/login", "用户注册后写入 app_user，登录成功生成 token。"],
            ["活动", "app_activity", "/activity/list, /activity/detail", "活动表控制活动列表、详情、报名时间窗和人数上限。"],
            ["报名", "activity_registration, app_activity", "/activity/register, /activity/cancel, /activity/registrations", "报名表记录用户报名状态，同时维护活动报名人数。"],
        ],
        [0.8, 1.65, 2.25, 1.8],
        font_size=8,
    )
    add_bullets(
        doc,
        [
            "所有接口统一返回 ResponseVO：status、code、info、data。",
            "需要登录的接口通过 @GlobalInterceptor(checkLogin = true) 触发 TokenInterceptor。",
            "Token 放在 Authorization 请求头，支持 token 或 Bearer token 两种写法。",
            "当前数据库共有 5 张业务表：app_user、app_activity、activity_registration、app_banner、app_notice。",
        ],
    )

    doc.add_heading("二、当前数据库表结构", level=1)
    add_table_schema(
        doc,
        "app_user",
        "保存居民账号、手机号、社区房号、加盐密码和账号状态。",
        "1",
        "PRIMARY(id)；唯一索引 uk_app_user_phone(phone)",
        [
            ["id", "int unsigned", "主键，自增", "用户 ID"],
            ["name", "varchar(30)", "not null", "用户姓名"],
            ["phone", "varchar(11)", "not null，唯一索引", "登录手机号，也是注册查重字段"],
            ["password", "varchar(64)", "not null", "password + salt 后的 MD5 密文"],
            ["salt", "varchar(16)", "not null", "密码盐值"],
            ["community", "varchar(50)", "not null", "所属社区"],
            ["room", "varchar(50)", "not null", "房号"],
            ["status", "tinyint", "默认 1", "1 正常，0 停用"],
            ["create_time", "datetime", "默认当前时间", "创建时间"],
            ["update_time", "datetime", "自动更新时间", "更新时间"],
        ],
        [
            "注册接口按 phone 判断是否已经注册。",
            "登录接口只允许 status=1 的用户登录。",
            "返回 UserVO 时不会返回 password 和 salt。",
        ],
    )

    add_table_schema(
        doc,
        "app_activity",
        "保存活动基础信息、活动时间、报名时间窗、金额、人数、详情和前端展示样式。",
        "4",
        "PRIMARY(id)；唯一索引 uk_app_activity_activity_id(activity_id)；普通索引 idx_app_activity_status_sort(status, sort)",
        [
            ["id", "int unsigned", "主键，自增", "活动主键"],
            ["activity_id", "varchar(64)", "not null，唯一索引", "活动业务 ID，前端跳转和报名都使用它"],
            ["title", "varchar(100)", "not null", "活动标题"],
            ["cover_image", "varchar(255)", "not null", "活动封面图"],
            ["start_time", "datetime", "not null", "活动开始时间"],
            ["end_time", "datetime", "not null", "活动结束时间"],
            ["signup_start_time", "datetime", "not null", "报名开始时间"],
            ["signup_end_time", "datetime", "not null", "报名结束时间"],
            ["address", "varchar(150)", "not null", "活动地址"],
            ["target_user", "varchar(50)", "not null", "活动对象"],
            ["contact_name", "varchar(30)", "not null", "联系人"],
            ["contact_phone", "varchar(20)", "not null", "联系电话"],
            ["amount", "decimal(10,2)", "默认 0.00", "报名金额，报名保存以后端该字段为准"],
            ["signup_count", "int unsigned", "默认 0", "已报名人数"],
            ["signup_limit", "int unsigned", "默认 0", "报名人数上限"],
            ["description", "text", "not null", "活动介绍"],
            ["rule", "text", "not null", "活动规则"],
            ["variant", "varchar(20)", "默认 orange", "小程序展示样式"],
            ["status", "tinyint", "默认 1", "1 上架，0 下架"],
            ["sort", "int", "默认 0", "排序值"],
        ],
        [
            "活动列表只查询 status=1 的活动。",
            "活动详情会根据 activity_id 查询，并计算 full、ended、buttonText 等前端按钮字段。",
            "报名成功时 signup_count 加 1，取消报名时减 1。",
            "当前数据库已包含 signup_start_time 和 signup_end_time，后端可以直接校验报名时间窗。",
        ],
    )

    doc.add_page_break()
    add_table_schema(
        doc,
        "activity_registration",
        "保存用户对活动的报名记录，支持取消后再次恢复报名。",
        "1",
        "PRIMARY(id)；唯一索引 uk_activity_registration_user_activity(user_id, activity_id)；普通索引 activity_id、user_id",
        [
            ["id", "int unsigned", "主键，自增", "报名记录 ID"],
            ["user_id", "int unsigned", "not null，普通索引", "报名用户 ID"],
            ["activity_id", "varchar(64)", "not null，联合唯一", "活动业务 ID"],
            ["activity_title", "varchar(100)", "not null", "报名时保存的活动标题"],
            ["attendee_name", "varchar(30)", "not null", "报名人姓名"],
            ["attendee_phone", "varchar(11)", "not null", "报名人手机号"],
            ["payment_method", "varchar(30)", "not null", "支付方式"],
            ["amount", "decimal(10,2)", "默认 0.00", "报名金额"],
            ["remark", "varchar(200)", "可空", "报名备注"],
            ["status", "tinyint", "默认 1", "1 已报名，0 已取消"],
            ["create_time", "datetime", "默认当前时间", "报名创建时间"],
            ["update_time", "datetime", "自动更新时间", "记录更新时间"],
            ["cancel_time", "datetime", "可空", "取消报名时间"],
        ],
        [
            "user_id + activity_id 建唯一索引，用于避免同一用户重复报名同一活动。",
            "重复报名时，如果已有 status=1 记录，则返回“请勿重复报名”。",
            "如果旧记录 status=0，重新报名会更新原记录并恢复为 status=1。",
            "我的报名记录接口会关联 app_activity 补充活动时间和活动地址。",
        ],
    )

    doc.add_page_break()
    add_table_schema(
        doc,
        "app_banner",
        "保存首页轮播图，并配置点击后跳转到活动、公告或不跳转。",
        "3",
        "PRIMARY(id)",
        [
            ["id", "int unsigned", "主键，自增", "轮播图 ID"],
            ["title", "varchar(100)", "not null", "轮播标题"],
            ["image_url", "varchar(255)", "not null", "图片地址"],
            ["link_type", "varchar(20)", "默认 activity", "activity 活动，notice 公告，none 不跳转"],
            ["link_id", "varchar(64)", "可空", "跳转目标业务 ID"],
            ["status", "tinyint", "默认 1", "1 启用，0 停用"],
            ["sort", "int", "默认 0", "排序值"],
            ["create_time", "datetime", "默认当前时间", "创建时间"],
            ["update_time", "datetime", "自动更新时间", "更新时间"],
        ],
        [
            "首页轮播图接口只返回 status=1 的数据。",
            "小程序点击轮播时根据 link_type 和 link_id 决定跳转页面。",
        ],
    )

    doc.add_page_break()
    add_table_schema(
        doc,
        "app_notice",
        "保存社区公告，首页列表和公告详情共用这张表。",
        "3",
        "PRIMARY(id)；唯一索引 uk_app_notice_notice_id(notice_id)",
        [
            ["id", "int unsigned", "主键，自增", "公告 ID"],
            ["notice_id", "varchar(64)", "not null，唯一索引", "公告业务 ID"],
            ["title", "varchar(100)", "not null", "公告标题"],
            ["content", "text", "not null", "公告正文"],
            ["publish_time", "datetime", "not null", "发布时间"],
            ["status", "tinyint", "默认 1", "1 发布，0 下架"],
            ["sort", "int", "默认 0", "排序值"],
            ["create_time", "datetime", "默认当前时间", "创建时间"],
            ["update_time", "datetime", "自动更新时间", "更新时间"],
        ],
        [
            "公告列表接口不返回正文 content，减少首页数据量。",
            "公告详情按 notice_id 查询，并返回完整 content。",
        ],
    )

    doc.add_heading("三、当前数据库表概览", level=1)
    add_table(
        doc,
        ["表名", "当前行数", "在系统中的作用"],
        [
            ["app_user", "1", "保存用户账号信息，支撑注册和登录。"],
            ["app_activity", "4", "保存活动信息，支撑活动列表、详情、报名时间窗和人数限制。"],
            ["activity_registration", "1", "保存报名记录，支撑报名、取消报名和我的报名记录。"],
            ["app_banner", "3", "保存首页轮播图，控制小程序首页动态展示和跳转。"],
            ["app_notice", "3", "保存社区公告，支撑公告列表和公告详情。"],
        ],
        [1.65, 0.9, 3.95],
        font_size=8,
    )
    add_bullets(
        doc,
        [
            "当前数据库已经包含活动报名需要的 signup_start_time、signup_end_time 和 remark 字段。",
            "如果后续接口报 Unknown column，说明实际数据库表结构和 Mapper 查询字段再次不一致。",
            "本文档中的字段和行数来自当前 social 数据库结构查询结果，不是只按文件名推断。",
        ],
    )

    doc.add_heading("四、接口说明", level=1)
    add_endpoint(
        doc,
        "1. POST /user/register 用户注册",
        [["是否登录", "否"], ["使用表", "app_user"], ["返回", "UserVO"]],
        [
            ["name", "Body", "必填，最多30字符", "姓名"],
            ["phone", "Body", "必填，手机号格式", "注册手机号，唯一"],
            ["community", "Body", "必填", "社区"],
            ["room", "Body", "必填", "房号"],
            ["password", "Body", "必填，6-20位", "登录密码"],
            ["confirmPassword", "Body", "可选", "传入时必须和 password 一致"],
        ],
        [
            "先执行 DTO 参数校验。",
            "查询 app_user.phone，已存在则返回“手机号已注册”。",
            "生成 8 位 salt，将 password + salt 做 MD5 后保存。",
            "插入 app_user，默认 status=1，返回不含密码和盐值的 UserVO。",
        ],
    )
    add_endpoint(
        doc,
        "2. POST /user/login 用户登录",
        [["是否登录", "否"], ["使用表", "app_user"], ["返回", "LoginVO：token, user"]],
        [["phone", "Body", "必填，手机号格式", "登录手机号"], ["password", "Body", "必填", "登录密码"]],
        [
            "按 phone 查询 app_user，不存在或 status != 1 时拒绝登录。",
            "用数据库 salt 重新计算 MD5，与 password 字段比对。",
            "登录成功后生成 24 小时 token，data 中返回 token 和 UserVO。",
        ],
    )
    add_endpoint(
        doc,
        "3. GET /home/banners 首页轮播",
        [["是否登录", "否"], ["使用表", "app_banner"], ["返回", "BannerVO 数组"]],
        [],
        [
            "查询 status=1 的轮播图。",
            "按 sort desc、id desc 排序。",
            "返回 title、imageUrl、linkType、linkId，供小程序首页展示和跳转。",
        ],
    )
    add_endpoint(
        doc,
        "4. GET /home/notices 首页公告列表",
        [["是否登录", "否"], ["使用表", "app_notice"], ["返回", "NoticeVO 数组，不含 content"]],
        [["limit", "Query", "可选，正整数", "限制返回数量"]],
        [
            "查询 status=1 的公告。",
            "按 publish_time desc、sort desc、id desc 排序。",
            "列表只返回标题和发布时间，不返回正文。",
        ],
    )
    add_endpoint(
        doc,
        "5. GET /home/notice/detail 公告详情",
        [["是否登录", "否"], ["使用表", "app_notice"], ["返回", "NoticeVO，包含 content"]],
        [["noticeId", "Query", "必填", "公告业务 ID"]],
        [
            "校验 noticeId 非空。",
            "按 notice_id 查询 status=1 的公告。",
            "未找到时返回“公告不存在或已下架”。",
        ],
    )

    doc.add_page_break()
    add_endpoint(
        doc,
        "6. GET /activity/list 活动列表",
        [["是否登录", "否"], ["使用表", "app_activity"], ["返回", "ActivityVO 数组"]],
        [
            ["limit", "Query", "可选，正整数", "限制返回数量"],
            ["keyword", "Query", "可选", "按标题模糊搜索"],
            ["status", "Query", "可选，all/not_started/ongoing/ended", "按实时活动状态过滤"],
        ],
        [
            "查询 app_activity 中 status=1 的活动。",
            "将 start_time、end_time、signup_start_time、signup_end_time 格式化为前端展示文本。",
            "根据当前时间计算未开始、进行中、已结束。",
            "按 status 参数过滤，再按 limit 截断返回数量。",
        ],
    )
    add_endpoint(
        doc,
        "7. GET /activity/detail 活动详情",
        [["是否登录", "可选 token"], ["使用表", "app_activity, activity_registration"], ["返回", "ActivityVO"]],
        [
            ["activityId", "Query", "必填", "活动业务 ID"],
            ["Authorization", "Header", "可选", "传入后可识别当前用户是否已报名"],
        ],
        [
            "按 activity_id 查询 status=1 的活动，未找到则返回“活动不存在或已下架”。",
            "如果传入 token，解析 userId 后查询 activity_registration。",
            "存在 status=1 报名记录时 userRegistered=true。",
            "后端计算 canRegister、canCancel、buttonText，前端直接据此展示按钮。",
        ],
    )
    add_endpoint(
        doc,
        "8. POST /activity/register 提交报名",
        [["是否登录", "是"], ["使用表", "app_activity, activity_registration"], ["返回", "ActivityRegistrationVO"]],
        [
            ["activityId", "Body", "必填", "活动业务 ID"],
            ["activityTitle", "Body", "必填", "前端传入，但最终以后端活动标题为准"],
            ["attendeeName", "Body", "必填", "报名人姓名"],
            ["attendeePhone", "Body", "必填，手机号格式", "报名人手机号"],
            ["paymentMethod", "Body", "必填", "支付方式"],
            ["amount", "Body", "必填，>=0", "前端传入，但最终以后端活动金额为准"],
            ["remark", "Body", "可选，最多200字符", "报名备注"],
        ],
        [
            "TokenInterceptor 解析 Authorization 得到当前 userId。",
            "查询 app_activity，活动不存在或下架则拒绝报名。",
            "校验活动未结束、报名已开始、报名未截止。",
            "查询 user_id + activity_id；已有 status=1 时拒绝重复报名。",
            "检查 signup_count 未达到 signup_limit。",
            "插入新报名或恢复已取消报名；报名标题和金额以后端活动表为准。",
            "事务内将 app_activity.signup_count 加 1，失败则回滚报名。",
        ],
    )
    add_endpoint(
        doc,
        "9. POST /activity/cancel 取消报名",
        [["是否登录", "是"], ["使用表", "activity_registration, app_activity"], ["返回", "ActivityRegistrationVO"]],
        [["activityId", "Body", "必填", "活动业务 ID"]],
        [
            "TokenInterceptor 解析当前 userId。",
            "按 user_id + activity_id 查询报名记录。",
            "记录不存在或 status=0 时返回“未找到可取消的报名记录”。",
            "活动已结束时不能取消报名。",
            "将报名记录 status 改为 0，写入 cancel_time。",
            "事务内将 app_activity.signup_count 减 1。",
        ],
    )
    add_endpoint(
        doc,
        "10. GET /activity/registrations 我的报名记录",
        [["是否登录", "是"], ["使用表", "activity_registration left join app_activity"], ["返回", "ActivityRegistrationVO 数组"]],
        [],
        [
            "TokenInterceptor 解析当前 userId。",
            "按 user_id 查询报名记录，关联 app_activity 获取活动时间和地址。",
            "按 create_time desc、id desc 排序。",
            "将 status=1 显示为“已报名”，status=0 显示为“已取消”。",
            "小程序报名记录页可在记录里调用取消报名接口。",
        ],
    )

    doc.add_heading("五、PO 与表字段对应关系", level=1)
    add_table(
        doc,
        ["PO", "对应表", "关键映射"],
        [
            ["UserPO", "app_user", "phone/password/salt/community/room/status 对应用户登录注册。"],
            ["ActivityPO", "app_activity", "signupStartTime -> signup_start_time；signupEndTime -> signup_end_time；signupCount/signupLimit 控制人数。"],
            ["ActivityRegistrationPO", "activity_registration", "remark -> remark；activityStartTime/activityEndTime/activityAddress 来自关联查询别名。"],
            ["BannerPO", "app_banner", "imageUrl -> image_url；linkType/linkId 控制轮播跳转。"],
            ["NoticePO", "app_notice", "noticeId -> notice_id；publishTime -> publish_time。"],
        ],
        [1.45, 1.7, 3.35],
        font_size=8,
    )
    add_bullets(
        doc,
        [
            "如果数据库报 Unknown column，优先检查 Mapper 的 select 字段和实际表结构是否一致。",
            "本项目最近的关键字段是 app_activity.signup_start_time、app_activity.signup_end_time、activity_registration.remark。",
            "当前数据库已经包含这些字段，说明后端活动列表、活动详情、报名备注相关查询可以与表结构对上。",
        ],
    )

    doc.save(OUT)


if __name__ == "__main__":
    main()
