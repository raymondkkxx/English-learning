# -*- coding: utf-8 -*-
"""生成《2026-12-07 六级作文预测与 8 道冲刺题单》工作簿。
数据来源：仓库内 Markdown（表达复现池 / 易卡词汇缺口库）由代码解析，不手抄。
"""
import os
import re

try:
    import openpyxl
except ImportError:
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--quiet", "openpyxl>=3.1.0"])
    import openpyxl

from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule

KB = r"C:/Users/raymond/Desktop/English-learning"
POOL_MD = os.path.join(KB, "01-projects/CET6-10天500分/六级写作表达复现池.md")
VOCAB_MD = os.path.join(KB, "02-areas/vocab-chunks/考场易卡词汇缺口库.md")
OUT = os.path.join(KB, "2026-12-07_六级作文预测与8道冲刺题单.xlsx")
TITLE = "2026-12-07 六级作文预测与 8 道冲刺题单"


# ---------------------------------------------------------------- 颜色与样式
def xl_color(css_hex: str) -> str:
    value = css_hex.removeprefix("#").upper()
    if len(value) != 6:
        raise ValueError(f"Expected #RRGGBB, got: {css_hex}")
    return "FF" + value


XL_PRIMARY = xl_color("#4472C4")      # 表头底
XL_PRIMARY_DARK = xl_color("#2F5597")  # 汇总/强调
XL_LIGHT = xl_color("#D9E2F3")        # 浅底
XL_INPUT = xl_color("#FFF7E6")        # 输入区
XL_CALC = xl_color("#F2F2F2")         # 计算区
XL_BORDER = xl_color("#BFBFBF")
XL_GREEN_BG = xl_color("#C6EFCE")
XL_GREEN_FG = xl_color("#006100")
XL_RED_BG = xl_color("#FFC7CE")
XL_RED_FG = xl_color("#9C0006")
XL_YELLOW_BG = xl_color("#FFEB9C")
XL_YELLOW_FG = xl_color("#9C6500")
XL_GREY_BG = xl_color("#EDEDED")
XL_GREY_FG = xl_color("#595959")

thin_side = Side(style="thin", color=XL_BORDER)
BORDER = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)

F_TITLE = Font(name="微软雅黑", size=14, bold=True, color=xl_color("#1F3864"))
F_NOTE = Font(name="微软雅黑", size=9, color=XL_GREY_FG)
F_HEADER = Font(name="微软雅黑", size=10, bold=True, color=xl_color("#FFFFFF"))
F_BODY = Font(name="微软雅黑", size=10)
F_BODY_BOLD = Font(name="微软雅黑", size=10, bold=True)
F_SECTION = Font(name="微软雅黑", size=11, bold=True, color=XL_PRIMARY_DARK)

FILL_HEADER = PatternFill("solid", fgColor=XL_PRIMARY)
FILL_LIGHT = PatternFill("solid", fgColor=XL_LIGHT)
FILL_INPUT = PatternFill("solid", fgColor=XL_INPUT)
FILL_CALC = PatternFill("solid", fgColor=XL_CALC)
FILL_SUM = PatternFill("solid", fgColor=XL_PRIMARY_DARK)
FILL_GREEN = PatternFill("solid", fgColor=XL_GREEN_BG)
FILL_RED = PatternFill("solid", fgColor=XL_RED_BG)
FILL_YELLOW = PatternFill("solid", fgColor=XL_YELLOW_BG)
FILL_GREY = PatternFill("solid", fgColor=XL_GREY_BG)

AL_LEFT = Alignment(horizontal="left", vertical="top", wrap_text=True)
AL_CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
AL_RIGHT = Alignment(horizontal="right", vertical="center")


# ---------------------------------------------------------------- Markdown 解析
def clean_cell(cell: str) -> str:
    c = cell.replace("<br>", " / ").replace("`", "").replace("*", "")
    return " ".join(c.split())


def parse_md_tables(path: str):
    """返回 [(当前小节标题, header, rows)]，已剔除分隔行。"""
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    tables, cur, section = [], None, ""
    for ln in lines:
        s = ln.strip()
        if s.startswith("## "):
            section = s[3:].strip()
        if s.startswith("|") and s.endswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if set("".join(cells)) <= set(":- "):
                continue
            if cur is None:
                cur = {"section": section, "header": cells, "rows": []}
            else:
                cur["rows"].append(cells)
        else:
            if cur:
                tables.append(cur)
                cur = None
    if cur:
        tables.append(cur)
    return tables


def load_pool():
    rows = []
    for t in parse_md_tables(POOL_MD):
        if t["header"][0] != "ID" or "状态" not in t["header"]:
            continue
        for r in t["rows"]:
            if not r or not re.match(r"^[EG]\d+$", clean_cell(r[0])):
                continue
            cells = [clean_cell(c) for c in r]
            rows.append(cells[:6])
    return rows


def load_vocab():
    rows = []
    for t in parse_md_tables(VOCAB_MD):
        if t["header"][0] != "ID":
            continue
        scene = t["section"].split("：")[0].replace("## ", "").strip()
        for r in t["rows"]:
            if not r or not re.match(r"^[VS]\d+$", clean_cell(r[0])):
                continue
            cells = [clean_cell(c) for c in r]
            if len(cells) >= 5:
                rows.append([cells[0], scene, cells[1], cells[2], cells[3], cells[4]])
            elif len(cells) == 4:
                rows.append([cells[0], scene, cells[1], cells[2], "—", "曾手滑错拼：" + cells[3]])
    return rows


# ---------------------------------------------------------------- 内容
DIRECTIONS = [
    ["D1", "团队协作与集体责任",
     "六级「社交人际 × 教育背景」轮动高频；2026 年更倾向从“个人能力”转向“协作中的个人担当”，"
     "小组作业、社团协作是校园真实场景，易写出细节。",
     "社交底牌：reach out to others with respect / fierce competition；"
     "青年成长底牌：set clear goals / make persistent efforts",
     "1、2"],
    ["D2", "学术诚信与诚实品格",
     "AI 代写、抄袭、数据造假属近年「教育背景」常青命题，与个人发展（能力品质）交叉，"
     "12 月命中的概率高，且与既有 AI 理性使用题角度不同（本轮只谈诚信，不谈工具）。",
     "submit ready-made answers / with the assistance of AI / set clear boundaries",
     "3、4"],
    ["D3", "时间管理与自律",
     "数字化时代“注意力碎片化 + 拖延”是个人发展类稳态题；与 12-06 已有的“深度专注”不同，"
     "本轮落在“拖延行为与时间管理”的行动层面。",
     "spend hours scrolling through their phones / after careful thought / in a rush",
     "5"],
    ["D4", "志愿服务与公共参与",
     "六级「个人与社会」责任类题常以志愿服务、社区参与命题；写作门槛低、区分度高，"
     "可复用社交与成长底牌。",
     "reach out to others with respect / serve as a learning aid / spark new ideas",
     "6、7"],
    ["D5", "跨文化沟通与文化自信",
     "6 月考过宏观文化传承后，12 月更可能落到“跨文化交流中的理解与表达”；"
     "与 12-07 已有的“数字创意赋能传统文化”不重复。",
     "with the assistance of ... / hold such a view / question and verify ...",
     "8"],
]

DIR_SENT = ("For this part, you are allowed 30 minutes to write an essay that begins with the sentence "
            "\"{}\" You will have to write at least 150 words but no more than 200 words.")
SAYING_SENT = ("For this part, you are allowed 30 minutes to write an essay commenting on the saying "
               "\"{}\" You can cite examples to illustrate your point. "
               "You will have to write at least 150 words but no more than 200 words.")
TOPIC_SENT = ("For this part, you are allowed 30 minutes to write an essay on {}. "
              "You can cite examples to illustrate your point. "
              "You will have to write at least 150 words but no more than 200 words.")

PROMPTS = [
    [1, "给定首句型", "D1", "小组作业中的“搭便车”与个人担当",
     DIR_SENT.format("In group projects, it is not uncommon that a few students shoulder most of the "
                     "work while others contribute little, yet still share the same grade."),
     "社交人际（团队） × 教育背景（the exam-oriented culture）",
     "批驳“小组作业只要有人做完就行，自己挂名拿分不亏”的搭便车心理；紧扣课堂展示、社团分工与未来职场协作。",
     "#err/clause（that 后必带真主语 + 真谓语）；#err/collocation（shoulder responsibility 动宾搭配、单数可数名词不裸奔）",
     "E11、E15、G3", "V1、V2、V20"],
    [2, "名言评述型", "D1", "协作与个人能力：谁更能走远",
     SAYING_SENT.format("No one can be a master of everything, which is why cooperation matters "
                        "more than individual brilliance."),
     "社交人际（团队） × 社会大环境（fierce competition）",
     "批驳“只要自己够强就不需要别人”的单打独斗观；用小组科研、竞赛组队、实习配合做例证。",
     "#err/nonfinite（rather than 两端同用 -ing）；#err/clause（强调句 that + 谓语不可丢）",
     "E13、E14、G6", "V21、V22、V23"],
    [3, "给定首句型", "D2", "学术不端为何屡禁不止",
     DIR_SENT.format("Despite strict rules against cheating, academic dishonesty still finds its way "
                     "onto campus, from copying assignments to fabricating experimental data."),
     "个人发展（能力品质） × 教育背景（the pursuit of short-term gains）",
     "批驳“大家都这么干，不被抓到就不算错”的侥幸心理；落脚点在长期学术信誉与个人能力空心化。",
     "#err/collocation（交作业用 submit 不用 commit；answers 拼写）；#err/clause（is that 后必须是完整句）",
     "E8、E9、G1", "V14、V15、V4"],
    [4, "重要性阐释型", "D2", "学术诚信对大学生的意义",
     TOPIC_SENT.format("the importance of academic integrity for college students"),
     "个人发展（能力品质） × 教育背景（成绩与成果导向）",
     "批驳“结果至上、过程是否诚实无所谓”的功利观；强调诚信是能力被信任的前提。",
     "#err/clause（that 表语从句补 that）；#err/collocation（gain instant gratification 类抽象名词搭配）",
     "E1、E2、G2", "V6、V12、V19"],
    [5, "给定首句型", "D3", "拖延：Deadline 才是第一生产力？",
     DIR_SENT.format("With countless deadlines and distractions competing for their attention, many "
                     "college students postpone important tasks until the last minute."),
     "个人发展（能力品质） × 数字化时代（an era of information overload）",
     "批驳“拖到最后效率更高”的拖延借口；揭示仓促赶工对深度学习与心理状态的代价。",
     "#err/nonfinite（spend + 时间 + doing 不加 on）；#err/collocation（in a rush 必带 a）",
     "E5、E6、E3", "V7、V5、V19"],
    [6, "给定首句型", "D4", "志愿服务：值不值得花时间",
     DIR_SENT.format("More and more college students are stepping out of campus to serve the "
                     "community, yet some question whether such volunteer work is really worth "
                     "their time."),
     "社交人际（个人与社会） × 社会大环境（公共服务缺口）",
     "批驳“志愿活动就是刷时长、凑综测分”的功利化看法；用社区支教、敬老服务、赛事引导等真实场景回应。",
     "#err/clause（whether 从句必须有真主谓）；#err/clause（is, in reality, that + 真主语）",
     "E12、E4、G5", "V23、V16、V20"],
    [7, "行动建议型", "D4", "如何让志愿服务更有意义",
     TOPIC_SENT.format("what college students can do to make their volunteer service more meaningful "
                       "and sustainable"),
     "社交人际（个人与社会） × 教育背景（实践育人与学分认定）",
     "批驳“志愿服务就是走形式、拍照打卡”；给出“长期定点、结合专业、复盘反馈”三条可执行建议。",
     "#err/nonfinite（介词后动词必 -ing）；#err/clause（强调句动名词主语谓语用三单 makes）",
     "E7、E10、G4", "V17、V18、V13"],
    [8, "名言评述型", "D5", "跨文化沟通：自信与谦逊缺一不可",
     SAYING_SENT.format("To know another culture is to understand oneself better, yet genuine "
                        "understanding requires both confidence and humility."),
     "个人发展（文化视野） × 数字化时代（a globalized world）",
     "批驳“跨文化交流就是迎合对方，或一味强调自身优越”两种极端；结合交换项目、国际竞赛与网络交流场景。",
     "#err/clause（that 从句真主谓）；#err/collocation（with the assistance of 的介词与冠词）",
     "E9、E12、G6", "V15、V21、V9"],
]

HOOKS = [
    [1, "V2", "室友明天就要交课程论文，却还在追剧。你吐槽他“敷衍应付作业”——动词块怎么说？"],
    [2, "V7", "早高峰地铁上人人低头刷手机，你想说“他们花好几个小时刷手机”——spend 后面该怎么接？"],
    [3, "V13", "平台天天给你推同类内容，你提醒朋友“别被平台牵着走、别让它影响我们”——动词和名词分别用哪个词？"],
    [4, "V22", "实习群里大家互相防着，你想形容“竞争激烈又充满戒备”——两个并列形容词怎么说？"],
    [5, "S6", "写作里要写“竞争激烈的环境”，这个词你上次手滑拼错了——正确拼写是？"],
]

FLOW = [
    ["1", "先挑题", "从《冲刺题单》选 1 题，把状态改成“进行中”，记录练习日期"],
    ["2", "再拆题", "看该题的审题坐标与假想敌，先用中文想好 2 个论点再动笔"],
    ["3", "写完清仓", "把该题的可清仓表达 ID 逐条用对，在《表达清仓打卡》把完成次数 +1"],
    ["4", "回扫三遍", "对照《使用说明》的考场 20 秒三扫，再把卡壳词记到《易卡词汇速查》"],
]

SCAN = [
    ["一扫拼写", "对照题干原词与双写字母（integrated / answers / assistance / environment）",
     "err-中式动宾与介宾搭配"],
    ["二扫冠词代词", "泛指抽象概念不加 the；单数可数名词补 a；修饰名词用 their 不用 they",
     "err-中式动宾与介宾搭配"],
    ["三扫动词", "that / when 后必须有真主语 + 真谓语；强调句 that + 谓语收尾且注意三单",
     "err-从句主谓残缺 / err-非谓语动词错位"],
]


# ---------------------------------------------------------------- 通用绘制
def style_title(ws, row, last_col, text, note=None):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=last_col)
    c = ws.cell(row=row, column=1, value=text)
    c.font = F_TITLE
    c.alignment = Alignment(horizontal="left", vertical="center")
    ws.row_dimensions[row].height = 26
    if note:
        ws.merge_cells(start_row=row + 1, start_column=1, end_row=row + 1, end_column=last_col)
        n = ws.cell(row=row + 1, column=1, value=note)
        n.font = F_NOTE
        n.alignment = AL_LEFT
        ws.row_dimensions[row + 1].height = 30


def write_header(ws, row, headers, widths):
    for i, h in enumerate(headers, start=1):
        c = ws.cell(row=row, column=i, value=h)
        c.font = F_HEADER
        c.fill = FILL_HEADER
        c.alignment = AL_CENTER
        c.border = BORDER
    ws.row_dimensions[row].height = 32
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w


def put(ws, row, col, value, *, align=AL_LEFT, font=F_BODY, fill=None, fmt=None, border=True):
    c = ws.cell(row=row, column=col, value=value)
    c.font = font
    c.alignment = align
    if fill:
        c.fill = fill
    if fmt:
        c.number_format = fmt
    if border:
        c.border = BORDER
    return c


def stat_block(ws, start_row, items, label_col=1, value_col=2, pct_last=False):
    """items: [(label, formula, number_format)]"""
    r = start_row
    for label, formula, fmt in items:
        put(ws, r, label_col, label, font=F_BODY_BOLD, fill=FILL_LIGHT, align=AL_LEFT)
        put(ws, r, value_col, formula, font=F_BODY_BOLD, fill=FILL_CALC,
            align=AL_CENTER, fmt=fmt)
        r += 1
    return r


# ---------------------------------------------------------------- Sheet 1 预测方向
def build_directions(wb):
    ws = wb.create_sheet("预测方向")
    last_col = 6
    style_title(ws, 1, last_col,
                "2026 年 12 月六级作文预测方向（本轮 5 大方向 · 8 道题）",
                "说明：本轮方向已避开 12-05 / 12-06 / 12-07 既有 12 道题；"
                "「关联题数」为公式统计，自动引用《冲刺题单》。")
    headers = ["方向ID", "预测方向", "命题理由（今年趋势）", "可复用底牌 / 语块", "关联题号", "关联题数"]
    widths = [10, 24, 52, 46, 12, 10]
    hdr_row = 3
    write_header(ws, hdr_row, headers, widths)

    first = hdr_row + 1
    for i, d in enumerate(DIRECTIONS):
        r = first + i
        put(ws, r, 1, d[0], align=AL_CENTER, font=F_BODY_BOLD)
        put(ws, r, 2, d[1], align=AL_LEFT, font=F_BODY_BOLD)
        put(ws, r, 3, d[2])
        put(ws, r, 4, d[3])
        put(ws, r, 5, d[4], align=AL_CENTER)
        put(ws, r, 6, f"=COUNTIF('冲刺题单'!$C$4:$C$11,$A{r})", align=AL_CENTER,
            fill=FILL_CALC, fmt="0")
    last = first + len(DIRECTIONS) - 1
    total = last + 1
    put(ws, total, 1, "合计", align=AL_CENTER, font=F_HEADER, fill=FILL_SUM)
    for col in (2, 3, 4, 5):
        put(ws, total, col, None, fill=FILL_SUM)
    put(ws, total, 5, "共 8 题", align=AL_CENTER, font=F_HEADER, fill=FILL_SUM)
    put(ws, total, 6, f"=SUM(F{first}:F{last})", align=AL_CENTER, font=F_HEADER,
        fill=FILL_SUM, fmt="0")

    ws.freeze_panes = "A4"
    return ws


# ---------------------------------------------------------------- Sheet 2 冲刺题单
def build_prompts(wb):
    ws = wb.create_sheet("冲刺题单")
    last_col = 14
    style_title(ws, 1, last_col, "8 道高仿真冲刺题（30 分钟 / 150–200 词）",
                "用法：先挑题 → 把「状态」改为进行中 → 写完把「完成轮次」+1；"
                "「可清仓表达 ID」与「易卡词汇 ID」对应《表达清仓打卡》《易卡词汇速查》。")
    headers = ["题号", "题型", "方向ID", "题目主题", "Directions（英文原题）", "审题坐标",
               "假想敌（破题提示）", "狙击弱点（错题防线）", "可清仓表达 ID", "易卡词汇 ID",
               "状态", "完成轮次", "练习日期", "备注"]
    widths = [7, 13, 9, 26, 62, 30, 44, 44, 16, 16, 11, 10, 13, 26]
    hdr_row = 3
    write_header(ws, hdr_row, headers, widths)

    first = hdr_row + 1
    for i, p in enumerate(PROMPTS):
        r = first + i
        put(ws, r, 1, p[0], align=AL_CENTER, font=F_BODY_BOLD, fmt="0")
        put(ws, r, 2, p[1], align=AL_CENTER)
        put(ws, r, 3, p[2], align=AL_CENTER)
        put(ws, r, 4, p[3], font=F_BODY_BOLD)
        put(ws, r, 5, p[4])
        put(ws, r, 6, p[5])
        put(ws, r, 7, p[6])
        put(ws, r, 8, p[7])
        put(ws, r, 9, p[8], align=AL_CENTER)
        put(ws, r, 10, p[9], align=AL_CENTER)
        put(ws, r, 11, "未开始", align=AL_CENTER, fill=FILL_INPUT)
        put(ws, r, 12, 0, align=AL_CENTER, fill=FILL_INPUT, fmt="0")
        put(ws, r, 13, None, align=AL_CENTER, fill=FILL_INPUT, fmt="yyyy-mm-dd")
        put(ws, r, 14, None, fill=FILL_INPUT)
    last = first + len(PROMPTS) - 1

    dv = DataValidation(type="list", formula1='"未开始,进行中,已定稿"', allow_blank=True,
                        showDropDown=False)
    dv.error = "只能选择：未开始 / 进行中 / 已定稿"
    ws.add_data_validation(dv)
    dv.add(f"K{first}:K{last}")

    ws.conditional_formatting.add(
        f"K{first}:K{last}",
        CellIsRule(operator="equal", formula=['"已定稿"'], fill=FILL_GREEN,
                   font=Font(name="微软雅黑", size=10, bold=True, color=XL_GREEN_FG)))
    ws.conditional_formatting.add(
        f"K{first}:K{last}",
        CellIsRule(operator="equal", formula=['"进行中"'], fill=FILL_YELLOW,
                   font=Font(name="微软雅黑", size=10, bold=True, color=XL_YELLOW_FG)))
    ws.conditional_formatting.add(
        f"K{first}:K{last}",
        CellIsRule(operator="equal", formula=['"未开始"'], fill=FILL_GREY,
                   font=Font(name="微软雅黑", size=10, color=XL_GREY_FG)))

    stat_start = last + 2
    put(ws, stat_start - 1, 1, "本轮统计", font=F_SECTION, border=False)
    stat_block(ws, stat_start, [
        ("题目总数", f"=COUNTA($A${first}:$A${last})", "0"),
        ("已定稿题数", f'=COUNTIF($K${first}:$K${last},"已定稿")', "0"),
        ("累计完成轮次", f"=SUM($L${first}:$L${last})", "0"),
        ("平均完成轮次", f'=IF(OR(B{stat_start}="",B{stat_start}=0),"",'
                         f'B{stat_start + 2}/B{stat_start})', "0.00"),
    ])

    ws.auto_filter.ref = f"A{hdr_row}:N{last}"
    ws.freeze_panes = "B4"
    return ws


# ---------------------------------------------------------------- Sheet 3 表达清仓打卡
def build_pool(wb, pool_rows):
    ws = wb.create_sheet("表达清仓打卡")
    last_col = 10
    style_title(ws, 1, last_col, "六级写作表达复现池 · 清仓打卡（2 次过关移出）",
                "规则：答对 1 次记 1/2，累计 2 次记 2/2 即移出池子；"
                "「完成次数」由你填，「完成率」「状态」为公式自动判断。")
    headers = ["ID", "痛点 / 触发词", "我的错误表达", "地道 / 稳妥表达", "核心区别（为什么错）",
               "目标次数", "完成次数", "完成率", "状态", "备注"]
    widths = [8, 26, 40, 44, 46, 10, 10, 11, 11, 24]
    hdr_row = 3
    write_header(ws, hdr_row, headers, widths)

    first = hdr_row + 1
    for i, row in enumerate(pool_rows):
        r = first + i
        put(ws, r, 1, row[0], align=AL_CENTER, font=F_BODY_BOLD)
        put(ws, r, 2, row[1])
        put(ws, r, 3, row[2])
        put(ws, r, 4, row[3], font=F_BODY_BOLD)
        put(ws, r, 5, row[4])
        put(ws, r, 6, 2, align=AL_CENTER, fmt="0")
        done = 0
        m = re.match(r"^(\d+)\s*/\s*(\d+)$", row[5])
        if m:
            done = int(m.group(1))
        put(ws, r, 7, done, align=AL_CENTER, fill=FILL_INPUT, fmt="0")
        put(ws, r, 8, f'=IF(OR($F{r}="",$F{r}=0,$G{r}=""),"",$G{r}/$F{r})',
            align=AL_CENTER, fill=FILL_CALC, fmt="0%")
        put(ws, r, 9, f'=IF(OR($F{r}="",$G{r}=""),"",IF($G{r}>=$F{r},"已清仓",'
                      f'IF($G{r}>0,"清仓中","待清仓")))',
            align=AL_CENTER, fill=FILL_CALC)
        put(ws, r, 10, None, fill=FILL_INPUT)
    last = first + len(pool_rows) - 1

    total = last + 1
    put(ws, total, 1, "合计", align=AL_CENTER, font=F_HEADER, fill=FILL_SUM)
    for col in (2, 3, 4, 5):
        put(ws, total, col, None, fill=FILL_SUM)
    put(ws, total, 6, f"=SUM(F{first}:F{last})", align=AL_CENTER, font=F_HEADER,
        fill=FILL_SUM, fmt="0")
    put(ws, total, 7, f"=SUM(G{first}:G{last})", align=AL_CENTER, font=F_HEADER,
        fill=FILL_SUM, fmt="0")
    put(ws, total, 8, f'=IF(OR(F{total}="",F{total}=0),"",G{total}/F{total})',
        align=AL_CENTER, font=F_HEADER, fill=FILL_SUM, fmt="0%")
    put(ws, total, 9, None, fill=FILL_SUM)
    put(ws, total, 10, None, fill=FILL_SUM)

    ws.conditional_formatting.add(
        f"H{first}:H{last}",
        CellIsRule(operator="greaterThanOrEqual", formula=["1"], fill=FILL_GREEN,
                   font=Font(name="微软雅黑", size=10, color=XL_GREEN_FG)))
    ws.conditional_formatting.add(
        f"H{first}:H{last}",
        CellIsRule(operator="lessThan", formula=["0.5"], fill=FILL_RED,
                   font=Font(name="微软雅黑", size=10, color=XL_RED_FG)))
    ws.conditional_formatting.add(
        f"I{first}:I{last}",
        CellIsRule(operator="equal", formula=['"已清仓"'], fill=FILL_GREEN,
                   font=Font(name="微软雅黑", size=10, bold=True, color=XL_GREEN_FG)))
    ws.conditional_formatting.add(
        f"I{first}:I{last}",
        CellIsRule(operator="equal", formula=['"清仓中"'], fill=FILL_YELLOW,
                   font=Font(name="微软雅黑", size=10, bold=True, color=XL_YELLOW_FG)))

    stat_start = total + 2
    put(ws, stat_start - 1, 1, "清仓统计", font=F_SECTION, border=False)
    stat_block(ws, stat_start, [
        ("待清仓（0/2）条数", f'=COUNTIF($G${first}:$G${last},0)', "0"),
        ("清仓中（1/2）条数", f'=COUNTIF($G${first}:$G${last},1)', "0"),
        ("已清仓（2/2）条数", f'=COUNTIF($G${first}:$G${last},2)', "0"),
        ("池内总条数", f"=COUNTA($A${first}:$A${last})", "0"),
    ])

    ws.auto_filter.ref = f"A{hdr_row}:J{last}"
    ws.freeze_panes = "B4"
    return ws


# ---------------------------------------------------------------- Sheet 4 易卡词汇速查
def build_vocab(wb, vocab_rows):
    ws = wb.create_sheet("易卡词汇速查")
    last_col = 7
    style_title(ws, 1, last_col, "考场易卡词汇缺口库 · 双形态速查与自测",
                "每条成对记「① 动作 / 介词等形式」与「② 名词形式」；"
                "「自测状态」由你填：未自测 / 已说出 / 需复习。")
    headers = ["ID", "场景", "中文场景 / 提问钩子", "① 动作 / 介词等形式（+ 短例句）",
               "② 名词形式（+ 短例句）", "避坑提醒", "自测状态"]
    widths = [8, 12, 30, 52, 46, 42, 12]
    hdr_row = 3
    write_header(ws, hdr_row, headers, widths)

    first = hdr_row + 1
    for i, row in enumerate(vocab_rows):
        r = first + i
        put(ws, r, 1, row[0], align=AL_CENTER, font=F_BODY_BOLD)
        put(ws, r, 2, row[1], align=AL_CENTER)
        put(ws, r, 3, row[2])
        put(ws, r, 4, row[3])
        put(ws, r, 5, row[4])
        put(ws, r, 6, row[5])
        put(ws, r, 7, "未自测", align=AL_CENTER, fill=FILL_INPUT)
    last = first + len(vocab_rows) - 1

    dv = DataValidation(type="list", formula1='"未自测,已说出,需复习"', allow_blank=True,
                        showDropDown=False)
    dv.error = "只能选择：未自测 / 已说出 / 需复习"
    ws.add_data_validation(dv)
    dv.add(f"G{first}:G{last}")

    ws.conditional_formatting.add(
        f"G{first}:G{last}",
        CellIsRule(operator="equal", formula=['"已说出"'], fill=FILL_GREEN,
                   font=Font(name="微软雅黑", size=10, bold=True, color=XL_GREEN_FG)))
    ws.conditional_formatting.add(
        f"G{first}:G{last}",
        CellIsRule(operator="equal", formula=['"需复习"'], fill=FILL_RED,
                   font=Font(name="微软雅黑", size=10, bold=True, color=XL_RED_FG)))

    stat_start = last + 2
    put(ws, stat_start - 1, 1, "自测统计", font=F_SECTION, border=False)
    stat_block(ws, stat_start, [
        ("已说出条数", f'=COUNTIF($G${first}:$G${last},"已说出")', "0"),
        ("需复习条数", f'=COUNTIF($G${first}:$G${last},"需复习")', "0"),
        ("未自测条数", f'=COUNTIF($G${first}:$G${last},"未自测")', "0"),
        ("词条总数", f"=COUNTA($A${first}:$A${last})", "0"),
    ])

    ws.auto_filter.ref = f"A{hdr_row}:G{last}"
    ws.freeze_panes = "B4"
    return ws


# ---------------------------------------------------------------- Sheet 5 使用说明
def build_guide(wb):
    ws = wb.create_sheet("使用说明")
    last_col = 4
    style_title(ws, 1, last_col, "使用说明 · 练习流程 / 考场三扫 / 本轮回忆钩子")
    for col, w in zip("ABCD", [10, 46, 56, 22]):
        ws.column_dimensions[col].width = w

    r = 3
    put(ws, r, 1, "一、四步练习流程", font=F_SECTION, border=False)
    r += 1
    write_header(ws, r, ["步骤", "做什么", "对应表", "备注"], [10, 46, 56, 22])
    for row in FLOW:
        r += 1
        put(ws, r, 1, row[0], align=AL_CENTER, font=F_BODY_BOLD)
        put(ws, r, 2, row[1])
        put(ws, r, 3, row[2])
        put(ws, r, 4, None, fill=FILL_INPUT)

    r += 2
    put(ws, r, 1, "二、考场最后 20 秒三扫", font=F_SECTION, border=False)
    r += 1
    write_header(ws, r, ["扫描", "检查什么", "对应错题卡", "备注"], [10, 46, 56, 22])
    for row in SCAN:
        r += 1
        put(ws, r, 1, row[0], align=AL_CENTER, font=F_BODY_BOLD)
        put(ws, r, 2, row[1])
        put(ws, r, 3, row[2])
        put(ws, r, 4, None, fill=FILL_INPUT)

    r += 2
    put(ws, r, 1, "三、本轮 5 个回忆钩子（来自《考场易卡词汇缺口库》，不剧透英文答案）",
        font=F_SECTION, border=False)
    r += 1
    hook_hdr = r
    write_header(ws, r, ["序号", "情境提问（中文 · 鼓励直接张嘴说出来）", "易卡词汇 ID", "开口提示"],
                 [10, 46, 56, 22])
    for h in HOOKS:
        r += 1
        put(ws, r, 1, h[0], align=AL_CENTER, font=F_BODY_BOLD, fmt="0")
        put(ws, r, 2, h[2])
        put(ws, r, 3, h[1], align=AL_CENTER, font=F_BODY_BOLD)
        put(ws, r, 4, "先说动作形式，再说名词形式", align=AL_CENTER)
    last = r

    dv = DataValidation(type="list", formula1='"☐,☑"', allow_blank=True, showDropDown=False)
    ws.add_data_validation(dv)
    dv.add(f"D{hook_hdr + 1}:D{last}")
    for rr in range(hook_hdr + 1, last + 1):
        ws.cell(row=rr, column=4).fill = FILL_INPUT

    ws.freeze_panes = "A3"
    return ws


# ---------------------------------------------------------------- main
def main():
    pool_rows = load_pool()
    vocab_rows = load_vocab()
    assert pool_rows, "复现池解析为空"
    assert vocab_rows, "易卡词汇库解析为空"

    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    wb.properties.title = TITLE

    build_directions(wb)
    build_prompts(wb)
    build_pool(wb, pool_rows)
    build_vocab(wb, vocab_rows)
    build_guide(wb)

    wb.save(OUT)
    print(f"saved: {OUT}")
    print(f"pool rows: {len(pool_rows)}, vocab rows: {len(vocab_rows)}")


if __name__ == "__main__":
    main()
