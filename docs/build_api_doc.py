from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUT = "docs/api-interface-summary.docx"
TABLE_WIDTH_DXA = 9360
TABLE_INDENT_DXA = 120


def set_run_font(run, font="Calibri", east_asia="Microsoft YaHei"):
    run.font.name = font
    run._element.rPr.rFonts.set(qn("w:eastAsia"), east_asia)


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.first_child_found_in("w:shd")
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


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


def set_table_indent(table, indent_dxa=TABLE_INDENT_DXA):
    tbl_pr = table._tbl.tblPr
    tbl_ind = tbl_pr.first_child_found_in("w:tblInd")
    if tbl_ind is None:
        tbl_ind = OxmlElement("w:tblInd")
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn("w:w"), str(indent_dxa))
    tbl_ind.set(qn("w:type"), "dxa")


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


def set_cell_text(cell, text, bold=False, color=None, size=9, align=WD_ALIGN_PARAGRAPH.LEFT):
    cell.text = ""
    p = cell.paragraphs[0]
    p.alignment = align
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


def add_table(doc, headers, rows, widths, font_size=9):
    table = doc.add_table(rows=1, cols=len(headers))
    set_table_borders(table)
    set_table_indent(table)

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


def add_numbered(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Number")
        p.paragraph_format.left_indent = Inches(0.375)
        p.paragraph_format.first_line_indent = Inches(-0.188)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.25
        run = p.add_run(item)
        set_run_font(run)


def add_code(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.font.name = "Consolas"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(31, 77, 120)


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
    section = doc.sections[0]
    header = section.header
    p = header.paragraphs[0]
    p.text = "小鹿智慧社区接口说明"
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for run in p.runs:
        set_run_font(run)
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(85, 85, 85)

    footer = section.footer
    p = footer.paragraphs[0]
    p.text = "API Reference | Spring Boot + 微信小程序"
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for run in p.runs:
        set_run_font(run)
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(85, 85, 85)


def add_endpoint(doc, number, title, meta_rows, request_rows, logic_items, example=None):
    doc.add_heading(f"{number}. {title}", level=2)
    add_kv_table(doc, meta_rows)
    if request_rows:
        add_table(doc, ["字段", "位置", "规则", "说明"], request_rows, [1.2, 0.85, 2.2, 2.25])
    add_bullets(doc, logic_items)
    if example:
        add_code(doc, example)


def main():
    doc = Document()
    configure_styles(doc)
    add_doc_header_footer(doc)

    doc.add_heading("小鹿智慧社区接口说明文档", level=0)
    p = doc.add_paragraph()
    run = p.add_run("范围：当前 Spring Boot 后端已实现的首页、用户、活动、报名相关接口，以及微信小程序端的主要调用关系。")
    set_run_font(run)
    p = doc.add_paragraph()
    run = p.add_run("本地基址：http://localhost:5050；统一响应对象为 ResponseVO；数据库名为 social。")
    set_run_font(run)

    doc.add_heading("一、接口总览", level=1)
    add_table(
        doc,
        ["模块", "方法", "路径", "登录", "用途"],
        [
            ["首页", "GET", "/home/banners", "否", "查询首页轮播图列表"],
            ["首页", "GET", "/home/notices", "否", "查询首页公告列表，可按 limit 限制数量"],
            ["首页", "GET", "/home/notice/detail", "否", "查询单条公告详情"],
            ["用户", "POST", "/user/register", "否", "注册居民账号"],
            ["用户", "POST", "/user/login", "否", "手机号密码登录，返回 token 和用户信息"],
            ["活动", "GET", "/activity/list", "否", "查询上架活动列表，支持 keyword/status/limit"],
            ["活动", "GET", "/activity/detail", "可选", "查询活动详情；带 token 时补充当前用户报名状态"],
            ["报名", "POST", "/activity/register", "是", "当前登录用户提交活动报名"],
            ["报名", "POST", "/activity/cancel", "是", "当前登录用户取消指定活动报名"],
            ["报名", "GET", "/activity/registrations", "是", "查询当前登录用户的报名记录"],
        ],
        [0.7, 0.72, 1.85, 0.65, 2.58],
        font_size=8.5,
    )

    doc.add_heading("二、统一约定与鉴权", level=1)
    add_kv_table(
        doc,
        [
            ["请求格式", "POST 接口统一使用 JSON 请求体；GET 接口使用 query 参数。"],
            ["成功响应", 'status="success"，code=200，info="请求成功"，data 为实际业务数据。'],
            ["业务错误", "业务异常由 BusinessException 抛出，常见 code 包括 600 参数错误、601 信息已存在、901 登录超时、500 服务端错误。"],
            ["登录凭证", "需要登录的接口在请求头传 Authorization: <token>；也兼容 Authorization: Bearer <token>。"],
            ["Token 判断", "Controller 方法标注 @GlobalInterceptor(checkLogin = true) 时必须登录；未标注则公开访问；活动详情单独做可选 token 解析。"],
            ["Token 内容", "TokenUserDTO 生成 JWT，有效期 24 小时；主体包含 userId，claim 中包含 admin 标识。"],
        ],
    )
    add_bullets(
        doc,
        [
            "TokenInterceptor 使用 AOP 拦截 @GlobalInterceptor 注解的方法或类。",
            "拦截器读取 Authorization 请求头，去掉 Bearer 前缀后调用 TokenUserDTO.parseToken 解析 userId。",
            "解析成功后将 userId 放入 UserContext，业务层通过 ABaseController.getLoginUserId() 获取当前用户 ID。",
            "方法执行完成后清理 UserContext，避免线程复用时串用户。",
            "checkAdmin=true 时还会读取 token 中的 admin 标识，不满足则返回“无管理员权限”。",
        ],
    )

    doc.add_heading("三、首页接口", level=1)
    add_endpoint(
        doc,
        1,
        "首页轮播图列表",
        [
            ["接口", "GET /home/banners"],
            ["返回 data", "BannerVO 数组：id, title, imageUrl, linkType, linkId"],
            ["小程序用途", "pages/index/index.js 首页 swiper 展示；点击时根据 linkType 跳转活动详情或公告详情。"],
        ],
        [],
        [
            "查询 app_banner 中 status=1 的上架轮播图。",
            "按 sort desc、id desc 排序，保证后台配置顺序优先生效。",
            "只返回前端需要展示和跳转的字段，不暴露状态、排序等管理字段。",
        ],
    )
    add_endpoint(
        doc,
        2,
        "首页公告列表",
        [
            ["接口", "GET /home/notices"],
            ["Query 参数", "limit 可选；示例：/home/notices?limit=3"],
            ["返回 data", "NoticeVO 数组：id, noticeId, title, publishTime, publishTimeText；列表不返回 content。"],
        ],
        [["limit", "Query", "可选，正整数", "限制公告返回数量，首页默认传 3"]],
        [
            "查询 app_notice 中 status=1 的公告。",
            "按 publish_time desc、sort desc、id desc 排序。",
            "列表接口不返回 content，减少首页数据体积。",
        ],
    )
    add_endpoint(
        doc,
        3,
        "公告详情",
        [
            ["接口", "GET /home/notice/detail"],
            ["Query 参数", "noticeId 必填"],
            ["返回 data", "NoticeVO：id, noticeId, title, content, publishTime, publishTimeText"],
        ],
        [["noticeId", "Query", "必填", "公告业务 ID；为空返回“公告ID不能为空”"]],
        [
            "校验 noticeId 非空。",
            "按 noticeId 查询 status=1 的公告。",
            "公告不存在或下架时返回“公告不存在或已下架”。",
            "详情接口返回完整 content，供小程序公告详情页展示。",
        ],
    )

    doc.add_heading("四、用户接口", level=1)
    add_endpoint(
        doc,
        4,
        "用户注册",
        [
            ["接口", "POST /user/register"],
            ["请求体", "UserRegisterDTO"],
            ["返回 data", "UserVO：id, name, phone, community, room"],
        ],
        [
            ["name", "Body", "必填，最多30字符", "姓名"],
            ["phone", "Body", "必填，手机号正则 ^1[3-9]\\d{9}$", "登录手机号，唯一"],
            ["community", "Body", "必填，最多50字符", "社区名称"],
            ["room", "Body", "必填，最多50字符", "房号"],
            ["password", "Body", "必填，6到20位", "登录密码"],
            ["confirmPassword", "Body", "可选", "传入时需与 password 一致"],
        ],
        [
            "先执行 DTO 参数校验，不满足规则时返回参数错误。",
            "如果 confirmPassword 不为空且与 password 不一致，返回“两次密码不一致”。",
            "根据手机号查询 app_user，已存在则返回“手机号已注册”。",
            "使用 StringTools.getRandomString(8) 生成盐值，用 StringTools.encodeByMD5(password + salt) 保存密码。",
            "插入用户记录，默认 status=1；返回时过滤 password 和 salt。",
        ],
        '{"name":"张三","phone":"13800138000","community":"集新社区","room":"2-201","password":"123456","confirmPassword":"123456"}',
    )
    add_endpoint(
        doc,
        5,
        "用户登录",
        [
            ["接口", "POST /user/login"],
            ["请求体", "UserLoginDTO"],
            ["返回 data", "LoginVO：token, user"],
        ],
        [
            ["phone", "Body", "必填，手机号正则 ^1[3-9]\\d{9}$", "登录手机号"],
            ["password", "Body", "必填", "登录密码"],
        ],
        [
            "按手机号查询 app_user，不存在或 status 不为 1 时返回“账号不存在或已停用”。",
            "取用户盐值重新计算 MD5 密码，与数据库 password 比对。",
            "密码不一致时返回“手机号或密码错误”。",
            "登录成功后调用 TokenUserDTO.generateToken(userId, false) 生成 token。",
            "返回 token 和 UserVO，小程序保存 token 后用于报名、取消报名、我的报名等接口。",
        ],
        '{"phone":"13800138000","password":"123456"}',
    )

    doc.add_heading("五、活动接口", level=1)
    add_endpoint(
        doc,
        6,
        "活动列表",
        [
            ["接口", "GET /activity/list"],
            ["Query 参数", "limit, keyword, status 均可选"],
            ["返回 data", "ActivityVO 数组"],
            ["小程序用途", "首页传 limit=4 展示热门活动；活动中心页传 keyword/status 做搜索筛选。"],
        ],
        [
            ["limit", "Query", "可选，正整数", "限制返回数量"],
            ["keyword", "Query", "可选", "按标题等信息模糊搜索，实际查询逻辑在 ActivityMapper"],
            ["status", "Query", "可选，all/not_started/ongoing/ended", "按后端实时计算的活动状态过滤"],
        ],
        [
            "查询 app_activity 中 status=1 的上架活动。",
            "Mapper 层按 create_time desc、id desc 排序。",
            "Service 将 PO 转为 ActivityVO，格式化活动时间、报名时间、价格、人数文本。",
            "根据当前时间与 startTime/endTime 计算 statusCode 和 statusText。",
            "status 不是 all 时，按计算后的 statusCode 过滤；limit 大于 0 时截断返回数量。",
            "列表接口不绑定用户报名状态，因此 userRegistered 通常为空。",
        ],
    )
    doc.add_page_break()
    add_endpoint(
        doc,
        7,
        "活动详情",
        [
            ["接口", "GET /activity/detail"],
            ["Query 参数", "activityId 必填"],
            ["请求头", "Authorization 可选；传入后可返回当前用户是否已报名"],
            ["返回 data", "ActivityVO"],
        ],
        [
            ["activityId", "Query", "必填", "活动业务 ID；为空返回“活动ID不能为空”"],
            ["Authorization", "Header", "可选", "支持 token 或 Bearer token，用于识别当前用户报名状态"],
        ],
        [
            "校验 activityId 非空。",
            "按 activityId 查询 status=1 的 app_activity，未找到返回“活动不存在或已下架”。",
            "如果请求头传了 token，则解析 userId 并查询 activity_registration。",
            "当前用户存在 status=1 的报名记录时，userRegistered=true。",
            "后端计算 full、ended、canRegister、canCancel、buttonText，前端直接根据这些字段展示按钮。",
        ],
    )

    doc.add_page_break()
    doc.add_heading("六、报名接口", level=1)
    add_endpoint(
        doc,
        8,
        "提交报名",
        [
            ["接口", "POST /activity/register"],
            ["请求头", "Authorization 必填"],
            ["请求体", "ActivityRegisterDTO"],
            ["返回 data", "ActivityRegistrationVO"],
        ],
        [
            ["activityId", "Body", "必填，最多64字符", "活动业务 ID"],
            ["activityTitle", "Body", "必填，最多100字符", "前端传入，但保存以后端活动表标题为准"],
            ["attendeeName", "Body", "必填，最多30字符", "报名人姓名"],
            ["attendeePhone", "Body", "必填，手机号格式", "报名人手机号"],
            ["paymentMethod", "Body", "必填，最多30字符", "支付方式"],
            ["amount", "Body", "必填，不能小于0", "前端传入，但保存以后端活动表金额为准"],
            ["remark", "Body", "可选，最多200字符", "备注"],
        ],
        [
            "TokenInterceptor 先解析登录用户 ID，缺 token 或 token 过期返回 901。",
            "按 activityId 查询活动，活动不存在或下架则返回“活动不存在或已下架”。",
            "校验活动报名时间窗：活动已结束不能报名，报名未开始或报名已结束也不能报名。",
            "查询 userId + activityId 的报名记录；若已有 status=1 记录，返回“请勿重复报名”。",
            "检查 signup_count 是否达到 signup_limit，达到则返回“活动名额已满”。",
            "没有历史记录时插入 activity_registration；存在已取消记录时恢复为已报名。",
            "活动标题和金额以后端 app_activity 为准，避免前端篡改价格或标题。",
            "事务内同步 app_activity.signup_count + 1；人数更新失败时回滚报名。",
        ],
        '{"activityId":"thanks-20260713","activityTitle":"感恩邻里活动","attendeeName":"张三","attendeePhone":"13800138000","paymentMethod":"微信支付","amount":0,"remark":"希望安排靠前座位"}',
    )
    add_endpoint(
        doc,
        9,
        "取消报名",
        [
            ["接口", "POST /activity/cancel"],
            ["请求头", "Authorization 必填"],
            ["请求体", "ActivityCancelDTO"],
            ["返回 data", "ActivityRegistrationVO"],
        ],
        [["activityId", "Body", "必填，最多64字符", "活动业务 ID"]],
        [
            "TokenInterceptor 解析当前用户 ID。",
            "按 userId + activityId 查询报名记录。",
            "记录不存在或已经取消时返回“未找到可取消的报名记录”。",
            "如果活动已结束，返回“活动已结束，不能取消报名”。",
            "将报名记录 status 更新为 0，并写入 cancel_time。",
            "事务内同步 app_activity.signup_count - 1；更新失败时回滚取消操作。",
            "返回状态为“已取消”的 ActivityRegistrationVO。",
        ],
        '{"activityId":"thanks-20260713"}',
    )
    add_endpoint(
        doc,
        10,
        "我的报名记录",
        [
            ["接口", "GET /activity/registrations"],
            ["请求头", "Authorization 必填"],
            ["返回 data", "ActivityRegistrationVO 数组"],
            ["小程序用途", "pages/registrationRecords/registrationRecords.js 展示当前用户报名记录，并支持在记录里取消。"],
        ],
        [],
        [
            "TokenInterceptor 解析当前登录用户 ID。",
            "按 user_id 查询 activity_registration，并关联活动表补充活动时间和地址。",
            "按 create_time desc、id desc 排序。",
            "将 status=1 转成“已报名”，status=0 转成“已取消”。",
            "返回活动标题、报名人、手机号、支付方式、金额、备注、报名时间、取消时间、活动时间、活动地址等字段。",
        ],
    )

    doc.add_heading("七、主要返回对象", level=1)
    add_table(
        doc,
        ["对象", "字段"],
        [
            ["ResponseVO", "status, code, info, data"],
            ["UserVO", "id, name, phone, community, room"],
            ["LoginVO", "token, user"],
            ["BannerVO", "id, title, imageUrl, linkType, linkId"],
            ["NoticeVO", "id, noticeId, title, content, publishTime, publishTimeText"],
            ["ActivityVO", "id, activityId, title, coverImage, startTime, endTime, signupStartTime, signupEndTime, dateText, signupDateText, address, targetUser, contactName, contactPhone, amount, priceText, signupCount, signupLimit, countText, statusText, statusCode, remainingCount, full, ended, userRegistered, canRegister, canCancel, buttonText, description, rule, variant"],
            ["ActivityRegistrationVO", "id, userId, activityId, activityTitle, attendeeName, attendeePhone, paymentMethod, amount, remark, status, statusName, createTime, updateTime, cancelTime, activityDateText, activityAddress"],
        ],
        [1.45, 5.05],
        font_size=8.5,
    )

    doc.add_heading("八、数据库表与 SQL 文件", level=1)
    add_table(
        doc,
        ["表名", "用途", "SQL 文件"],
        [
            ["app_user", "用户账号、手机号、社区房号、加盐密码、状态", "demo/src/main/resources/sql/app_user.sql"],
            ["app_banner", "首页轮播图，支持跳转活动或公告", "demo/src/main/resources/sql/app_banner.sql"],
            ["app_notice", "社区公告，列表和详情共用", "demo/src/main/resources/sql/app_notice.sql"],
            ["app_activity", "活动基础信息、封面、时间、报名时间窗、地址、金额、报名人数、详情规则", "demo/src/main/resources/sql/app_activity.sql"],
            ["activity_registration", "用户报名记录，user_id + activity_id 唯一，支持取消后恢复报名", "demo/src/main/resources/sql/activity_registration.sql"],
        ],
        [1.45, 3.2, 1.85],
        font_size=8.5,
    )

    doc.add_heading("九、小程序调用关系", level=1)
    add_bullets(
        doc,
        [
            "pages/index/index.js 调用 /home/banners、/home/notices?limit=3、/activity/list?limit=4，首页内容由数据库动态控制。",
            "pages/activity/activity.js 调用 /activity/list，并通过 keyword/status 实现活动搜索和状态筛选。",
            "pages/activity-detail/activity-detail.js 使用 activityId 调用 /activity/detail，带 token 时可展示当前用户是否已报名，并可直接取消报名。",
            "pages/register/register.js 使用 activityId 调用 /activity/detail 初始化活动信息，提交 /activity/register；报名成功后跳转首页。",
            "pages/registrationRecords/registrationRecords.js 调用 /activity/registrations 展示自己的报名记录，并通过 /activity/cancel 取消报名。",
            "pages/login/login.js 调用 /user/login；pages/user-register/user-register.js 调用 /user/register。",
            "code/utils/request.js 统一添加 Authorization 请求头，并在 code=901 时清理本地 token 后跳转登录页。",
        ],
    )

    doc.add_heading("十、补充注意事项", level=1)
    add_bullets(
        doc,
        [
            "需要登录的接口以 @GlobalInterceptor(checkLogin = true) 为准，目前包括提交报名、取消报名、我的报名记录。",
            "活动详情是公开接口，但会尝试读取 Authorization；如果 token 有效，则额外返回当前用户报名状态。",
            "重复报名由业务查询和 activity_registration 唯一索引共同兜底。",
            "当前密码方案为加盐 MD5，适合作业或练习项目；正式系统建议换成 BCrypt。",
            "新增首页轮播、公告、活动时只需要向对应表插入 status=1 的记录，小程序会自动展示。",
        ],
    )

    doc.save(OUT)


if __name__ == "__main__":
    main()
