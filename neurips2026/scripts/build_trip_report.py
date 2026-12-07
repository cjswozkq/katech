"""NeurIPS 2026 국외출장 복명서 — 카메라 HIL 계획서 양식(4:3, KATECH 마스터) 기반."""
import copy, re, sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn
from lxml import etree

SRC, OUT = sys.argv[1], sys.argv[2]
IMG = "/tmp/claude-0/s/383085449531/scratchpad/rep/hi/"
PHOTO = "/root/.claude/uploads/aa8dbdf7-afd6-5d92-a6ad-a4e6608c3786/d95f5915-image.jpg"
FONT = "맑은 고딕"

# 양식(카메라 계획서)에서 쓰인 색
NAVY, BLUE, LBLUE, TEAL = "1F3864", "4472C4", "DCE6F2", "0078A8"
RED, LRED, GREEN, LGREEN = "C00000", "FCE4D6", "548235", "E2EFDA"
ORANGE, YEL, YELD = "ED7D31", "FFF2CC", "BF9000"
DARK, GRAY, MGRAY, LGRAY, BORDER = "000000", "404040", "7F7F7F", "F2F2F2", "A6A6A6"
HDR_TXT, HDR_BU = "000066", "003399"
TBL_STYLE = "{21E4AEA4-8DFA-4A89-87EB-49C32662AFE0}"  # 양식 표 스타일

prs = Presentation(SRC)
LAY_TITLE, LAY_CONTENT, LAY_BLANK = prs.slide_layouts[0], prs.slide_layouts[1], prs.slide_layouts[2]

# ---------- 양식 슬라이드 정리: 표지(1)와 감사합니다(마지막)만 남김 ----------
sldIdLst = prs.slides._sldIdLst
ids = list(sldIdLst)
cover_id, thanks_id = ids[0], ids[-1]
for sid in ids[1:-1]:
    prs.part.drop_rel(sid.rId)
    sldIdLst.remove(sid)
sldIdLst.remove(thanks_id)  # 맨 끝으로 다시 붙임


def rgb(h):
    return RGBColor.from_string(h)


def style_run(run, size, bold=False, color=DARK, italic=False):
    f = run.font
    f.size = Pt(size)
    f.bold = bold
    f.italic = italic
    f.color.rgb = rgb(color)
    f.name = FONT
    rPr = run._r.get_or_add_rPr()
    rPr.set("lang", "ko-KR")
    rPr.set("altLang", "en-US")
    for tag in ("a:ea",):
        old = rPr.find(qn(tag))
        if old is not None:
            rPr.remove(old)
    ea = etree.SubElement(rPr, qn("a:ea"))
    ea.set("typeface", FONT)
    rPr.find(qn("a:latin")).addnext(ea)


def add_runs(p, text, size, color=DARK, bold=False, hl=None):
    """'**굵게**' 구간을 굵게(+hl 색) 처리."""
    parts = re.split(r"(\*\*.+?\*\*)", text)
    for part in parts:
        if not part:
            continue
        b = part.startswith("**")
        t = part[2:-2] if b else part
        r = p.add_run()
        r.text = t
        style_run(r, size, bold or b, (hl or color) if b else color)


def set_ppr(p, marL=0, indent=0, bu=None, bu_color=None, bu_font="Wingdings", ln=None, before=None, algn=None):
    pPr = p._p.get_or_add_pPr()
    for ch in list(pPr):
        pPr.remove(ch)
    pPr.set("marL", str(int(Inches(marL))))
    pPr.set("indent", str(int(Inches(indent))))
    pPr.set("latinLnBrk", "1")
    if algn:
        pPr.set("algn", algn)
    if ln:
        e = etree.SubElement(pPr, qn("a:lnSpc"))
        etree.SubElement(e, qn("a:spcPct")).set("val", str(int(ln * 1000)))
    if before is not None:
        e = etree.SubElement(pPr, qn("a:spcBef"))
        etree.SubElement(e, qn("a:spcPts")).set("val", str(int(before * 100)))
    if bu:
        c = etree.SubElement(pPr, qn("a:buClr"))
        etree.SubElement(c, qn("a:srgbClr")).set("val", bu_color)
        etree.SubElement(pPr, qn("a:buFont")).set("typeface", bu_font)
        etree.SubElement(pPr, qn("a:buChar")).set("char", bu)
    else:
        etree.SubElement(pPr, qn("a:buNone"))


def textbox(slide, x, y, w, h, anchor=MSO_ANCHOR.TOP, name=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    tf.margin_left = tf.margin_right = Inches(0.04)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = anchor
    if name:
        tb.name = name
    return tb, tf


def header(slide, text, x, y, w=9.2, size=17):
    """양식의 ❑ 소제목."""
    tb, tf = textbox(slide, x, y, w, 0.4, MSO_ANCHOR.MIDDLE, "소제목")
    p = tf.paragraphs[0]
    set_ppr(p, marL=0.28, indent=-0.28, bu="q", bu_color=HDR_BU)
    add_runs(p, text, size, HDR_TXT, bold=True)
    return tb


def meta(slide, text, x, y, w=9.0):
    tb, tf = textbox(slide, x, y, w, 0.26, MSO_ANCHOR.MIDDLE, "발표 정보")
    p = tf.paragraphs[0]
    set_ppr(p)
    add_runs(p, text, 10, MGRAY)


def bullets(slide, items, x, y, w, h, size=11, ln=115, before=3, color=DARK, hl=NAVY):
    """양식의 ● 글머리. item = str 또는 (str, level). level 1 = 하위 '-'"""
    tb, tf = textbox(slide, x, y, w, h, name="본문")
    first = True
    for it in items:
        txt, lvl = (it, 0) if isinstance(it, str) else it
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        if lvl == 0:
            set_ppr(p, marL=0.22, indent=-0.18, bu="l", bu_color="4678BA", ln=ln, before=before)
            add_runs(p, txt, size, color, hl=hl)
        else:
            set_ppr(p, marL=0.42, indent=-0.15, bu="-", bu_color=GRAY, bu_font="Arial", ln=ln, before=1)
            add_runs(p, txt, size - 1, GRAY, hl=hl)
    return tb


def box(slide, x, y, w, h, lines, fill=None, line=None, size=10, color=DARK, bold_first=False,
        align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, lw=1.0, shape=MSO_SHAPE.RECTANGLE, hl=None, name="상자",
        first_color=None, first_size=None):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.name = name
    if fill:
        s.fill.solid()
        s.fill.fore_color.rgb = rgb(fill)
    else:
        s.fill.background()
    if line:
        s.line.color.rgb = rgb(line)
        s.line.width = Pt(lw)
    else:
        s.line.fill.background()
    st = s._element.find(qn("p:style"))
    if st is not None:
        s._element.remove(st)
    tf = s.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    tf.margin_left = tf.margin_right = Inches(0.06)
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    tf.vertical_anchor = anchor
    if isinstance(lines, str):
        lines = [lines]
    for i, t in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        set_ppr(p, ln=105 if i else None)
        p.alignment = align
        if i == 0 and bold_first:
            add_runs(p, t, first_size or size, first_color or color, bold=True, hl=hl)
        else:
            add_runs(p, t, size, color, hl=hl)
    return s


def head_box(slide, x, y, w, h, head, body, head_fill=NAVY, body_size=10, head_h=0.32, align=PP_ALIGN.LEFT):
    """양식의 '남색 머리띠 + 흰 몸통' 상자."""
    box(slide, x, y + head_h, w, h - head_h, body, fill="FFFFFF", line=head_fill, size=body_size,
        align=align, anchor=MSO_ANCHOR.TOP, name="상자 본문")
    box(slide, x, y, w, head_h, head, fill=head_fill, line=head_fill, size=11, color="FFFFFF",
        bold_first=True, name="상자 머리")


def num_dot(slide, x, y, n, color=NAVY, d=0.25):
    box(slide, x, y, d, d, str(n), fill=color, size=9, color="FFFFFF", bold_first=True,
        shape=MSO_SHAPE.OVAL, name="번호")


def arrow(slide, x1, y1, x2, y2, color=NAVY, w=1.5):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(color)
    c.line.width = Pt(w)
    ln = c.line._get_or_add_ln()
    te = etree.SubElement(ln, qn("a:tailEnd"))
    te.set("type", "triangle")
    c.name = "화살표"
    return c


def table(slide, rows, x, y, w, colw, rowh=0.27, size=10, aligns=None, name="표"):
    nr, nc = len(rows), len(rows[0])
    gs = slide.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(w), Inches(rowh * nr))
    gs.name = name
    tbl = gs.table
    tbl._tbl.tblPr.find(qn("a:tableStyleId")).text = TBL_STYLE
    for i, cw in enumerate(colw):
        tbl.columns[i].width = Inches(cw)
    for r in range(nr):
        tbl.rows[r].height = Inches(rowh)
        for c in range(nc):
            cell = tbl.cell(r, c)
            cell.margin_left = cell.margin_right = Inches(0.06)
            cell.margin_top = cell.margin_bottom = Inches(0.02)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            set_ppr(p)
            a = (aligns[c] if aligns else "ctr") if r else "ctr"
            p.alignment = {"ctr": PP_ALIGN.CENTER, "l": PP_ALIGN.LEFT}[a]
            add_runs(p, rows[r][c], size, "FFFFFF" if r == 0 else DARK, bold=(r == 0), hl=NAVY if r else None)
    return gs


def picture(slide, path, x, y, w=None, h=None, caption=None, cap_h=0.22, name="원본 슬라이드"):
    pic = slide.shapes.add_picture(path, Inches(x), Inches(y), Inches(w) if w else None, Inches(h) if h else None)
    pic.name = name
    pic.line.color.rgb = rgb(BORDER)
    pic.line.width = Pt(0.75)
    if caption:
        pw = pic.width / 914400
        ph = pic.height / 914400
        tb, tf = textbox(slide, x, y + ph + 0.02, pw, cap_h, MSO_ANCHOR.TOP, "그림 설명")
        p = tf.paragraphs[0]
        set_ppr(p, algn="ctr")
        add_runs(p, caption, 9, MGRAY)
    return pic


def content_slide(title, notes=None):
    s = prs.slides.add_slide(LAY_CONTENT)
    s.shapes.title.text_frame.text = title
    for ph in list(s.placeholders):
        if ph.placeholder_format.idx == 1:
            ph._element.getparent().remove(ph._element)
    if notes:
        s.notes_slide.notes_text_frame.text = notes
    return s


def two_images(s, a, b, cap_a, cap_b, y=1.72, w=4.4):
    h = w * 9 / 16
    x1 = (10 - (2 * w + 0.2)) / 2
    picture(s, IMG + a, x1, y, w=w, h=h, caption=cap_a)
    picture(s, IMG + b, x1 + w + 0.2, y, w=w, h=h, caption=cap_b)
    return y + h + 0.26


# =====================================================================
# 표지
cover = prs.slides._sldIdLst  # noqa
sldIdLst.append(cover_id) if cover_id not in list(sldIdLst) else None
cov = prs.slides[0]
for sh in cov.shapes:
    if sh.name == "AutoShape 55":
        tf = sh.text_frame
        paras = tf.paragraphs
        texts = ["NeurIPS 2026 국외출장 결과 보고", "Sydney, Australia · 2026.12.07 ~ 12.11"]
        for p, t in zip(paras, texts):
            runs = p.runs
            runs[0].text = t
            for r in runs[1:]:
                r._r.getparent().remove(r._r)
        if len(paras) > 1:
            for r in paras[1].runs:
                r.font.size = Pt(20)

# ---------------------------------------------------------------------
# 1. 출장 개요
s = content_slide("1. 출장 개요")
header(s, "출장 목적", 0.25, 1.02)
bullets(s, [
    "AI 모델 평가의 신뢰성(벤치마크 강건성·근거 강도)과 **불확실성 정량화(UQ)** 분야 최신 연구 동향 조사",
    "자율주행 인지 모델 검증(카메라 HIL 장시간 주행시험 등)에 활용할 평가·검증 기법 정보 수집",
], 0.45, 1.42, 9.1, 0.75, size=12)
header(s, "출장지", 0.25, 2.22)
bullets(s, [
    "**NeurIPS 2026** (The 40th Annual Conference on Neural Information Processing Systems)",
    "ICC Sydney (International Convention Centre Sydney), Sydney, Australia",
], 0.45, 2.62, 9.1, 0.7, size=12)
header(s, "출장자", 0.25, 3.37)
bullets(s, ["박종기 (한국자동차연구원)"], 0.45, 3.77, 9.1, 0.35, size=12)
header(s, "학회 참석 일정 (2026.12.07 ~ 12.11)", 0.25, 4.2)
table(s, [
    ["일자", "주요 내용", "보고서"],
    ["12.07 (월)", "튜토리얼 ① From Scores to Evidence · 튜토리얼 ② Uncertainty Quantification", "3 ~ 4장"],
    ["12.08 (화)", "(추가 예정)", ""],
    ["12.09 (수)", "(추가 예정)", ""],
    ["12.10 (목)", "(추가 예정)", ""],
    ["12.11 (금)", "(추가 예정)", ""],
], 0.65, 4.65, 8.7, [1.3, 6.2, 1.2], rowh=0.33, size=10, aligns=["ctr", "l", "ctr"])
s.notes_slide.notes_text_frame.text = "12.08 이후 일정은 참석 후 표에 채워 넣음. 일자별 상세는 '일자 구분' 슬라이드부터 이어짐."

# ---------------------------------------------------------------------
# 2. NeurIPS 2026 소개
s = content_slide("2. NeurIPS 2026 소개")
header(s, "NeurIPS 2026 (Conference on Neural Information Processing Systems)", 0.25, 1.02)
bullets(s, [
    "기계학습·인공지능 분야의 대표 국제 학술대회로, 올해 **40회째** 개최",
    "2026년에는 **시드니(메인)·애틀랜타·파리** 3개 도시에서 분산 개최",
    "튜토리얼, 본 학회 논문 발표(구두·포스터), 워크숍, 기업 전시(Expo) 등으로 구성",
], 0.45, 1.42, 9.1, 1.05, size=12)
# 개최 도시
cities = [("Sydney (메인)", ["본 출장 참석지", "2026.12.06 ~ 12.12"], TEAL),
          ("Atlanta", ["분산 개최지"], NAVY), ("Paris", ["분산 개최지"], NAVY)]
for i, (c, body, col) in enumerate(cities):
    x = 0.65 + i * 2.95
    head_box(s, x, 2.65, 2.75, 1.05, c, body, head_fill=col, body_size=10, align=PP_ALIGN.CENTER)
hl = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(2.6), Inches(2.85), Inches(1.15))
hl.fill.background(); hl.line.color.rgb = rgb(ORANGE); hl.line.width = Pt(2); hl.name = "참석지 강조"
hl._element.remove(hl._element.find(qn("p:style")))
header(s, "개최장소", 0.25, 3.95)
bullets(s, ["ICC Sydney (Darling Harbour), Sydney, Australia"], 0.45, 4.35, 9.1, 0.35, size=12)
header(s, "개최일정", 0.25, 4.8)
bullets(s, ["2026.12.06 ~ 12.12 (시드니 메인) · 본 출장 참석 12.07 ~ 12.11"], 0.45, 5.2, 9.1, 0.35, size=12)
header(s, "참석 세션 선정 기준", 0.25, 5.65)
bullets(s, ["모델 평가의 신뢰성, 불확실성 정량화, AI 에이전트 등 자율주행 인지·검증 연구와 연결되는 세션 위주"],
        0.45, 6.05, 9.1, 0.6, size=12)


# ---------------------------------------------------------------------
def day_divider(day, title, sessions):
    s = prs.slides.add_slide(LAY_BLANK)
    band = box(s, 0, 1.6, 10, 2.1, [day, title], fill=TEAL, size=26, color="FFFFFF", bold_first=True,
               first_size=32, name="일자 띠")
    header(s, "참석 세션", 0.5, 4.15)
    y = 4.6
    for i, (nm, info) in enumerate(sessions):
        num_dot(s, 0.75, y + 0.16, i + 1)
        box(s, 1.15, y, 8.2, 0.58, [nm, info], fill=LBLUE, line=None, size=9.5, color=GRAY, bold_first=True,
            first_color=DARK, first_size=11, align=PP_ALIGN.LEFT, name="세션")
        y += 0.72
    return s


day_divider("12.07 (월) · Day 1", "튜토리얼 (Tutorials)", [
    ("From Scores to Evidence: Robust Evaluation of Foundation Models",
     "09:00 ~ 12:00 · Darling Harbour Theatre · Eftimov, Gjorgjevikj, Korošić Seljak (Jožef Stefan Institute)"),
    ("Uncertainty Quantification: From Detecting LLM Hallucinations to Strengthening Reasoning and AI Agents",
     "09:00 ~ 12:00 · Grand Ballroom B2 – B3 · Shelmanov, Fadeeva, Panov"),
])

# =====================================================================
# 3. 튜토리얼 ① — 원본 슬라이드 미공개 (현장 사진만 사용)
T1 = "3. 12.07 튜토리얼 ① : 근거 기반 모델 평가"

s = content_slide(T1, "원본 슬라이드는 공개되지 않아(autollmselect.eu 확인) 발표 초록·현장 사진·관련 논문으로 정리함.")
header(s, "From Scores to Evidence: Robust Evaluation of Foundation Models", 0.25, 1.02, size=15)
meta(s, "Tome Eftimov · Ana Gjorgjevikj · Barbara Korošić Seljak (Jožef Stefan Institute) · 09:00 ~ 12:00 · Darling Harbour Theatre", 0.5, 1.4)
table(s, [
    ["시간", "발표", "발표자"],
    ["09:00", "도입 — 리더보드는 언제 믿을 수 있나", "T. Eftimov"],
    ["09:10", "벤치마크 압축 (LLM 벤치마크 사례)", "T. Eftimov"],
    ["09:35", "강건성 분석과 근거 강도", "A. Gjorgjevikj"],
    ["10:25", "상황별 LLM 선택 (xLLMBench)", "B. Korošić Seljak"],
    ["11:00", "패널 : 남은 과제와 향후 방향", "사회 E. Tuba"],
], 0.65, 1.75, 8.7, [1.0, 5.4, 2.3], rowh=0.28, size=10, aligns=["ctr", "l", "ctr"])
header(s, "도입 : ‘모델 A가 B보다 낫다’는 주장은 평가 설계에 달려 있음", 0.25, 3.55, size=15)
qs = [("무엇을 넣었나", "어떤 데이터셋과 프롬프트를 포함했는가"),
      ("어떻게 합쳤나", "평균·순위 투표 등 어떤 방식으로 집계했는가"),
      ("근거는 충분한가", "결론을 받칠 데이터가 얼마나 많고 다양한가"),
      ("무엇을 중시하나", "정확도·비용·크기 사이의 트레이드오프")]
for i, (h, b) in enumerate(qs):
    head_box(s, 0.45 + i * 2.32, 4.0, 2.18, 1.05, h, [b], body_size=10)
box(s, 0.45, 5.25, 9.1, 0.45, "핵심 질문 : **데이터셋과 집계 방식을 바꿔도 살아남는 결론만 믿을 수 있다**",
    fill=LBLUE, size=11, hl=NAVY)
bullets(s, ["사례 연구 : 텍스트 임베딩 모델(MTEB) · 대규모 언어모델 벤치마크 · 테이블 파운데이션 모델"],
        0.45, 5.85, 9.1, 0.35, size=11)

# 벤치마크 압축
s = content_slide(T1)
header(s, "벤치마크 압축 — LLM 벤치마크 사례", 0.25, 1.02)
meta(s, "Tome Eftimov · 09:10 ~ 09:35", 0.5, 1.4)
probs = [("비용", "문항 수백~수천 개를 모델마다 돌려야 하고, 모델이 늘수록 비용도 그대로 늘어남"),
         ("중복", "의미가 거의 같은 문항이 여러 번 들어 있어 같은 내용을 여러 번 채점하는 셈"),
         ("숨은 편향", "반복된 주제에 강한 모델이 점수를 더 받아 순위가 실력보다 구성을 반영")]
for i, (h, b) in enumerate(probs):
    box(s, 0.45 + i * 3.07, 1.75, 2.95, 0.85, [h, b], fill=LRED, line=RED, size=9.5, bold_first=True,
        first_color=RED, first_size=11)
header(s, "압축 방법 : 의미 공간에서 겹치는 문항을 걸러냄", 0.25, 2.8, size=15)
steps = [("① 임베딩", "각 문항을 의미 공간의 한 점으로 표현"), ("② 연결", "의미가 너무 가까운 문항끼리 선으로 잇기"),
         ("③ 선택", "서로 연결이 없는 가장 큰 문항 집합 고르기"), ("④ 평가", "축소된 벤치마크로 모델 평가")]
for i, (h, b) in enumerate(steps):
    x = 0.45 + i * 2.35
    box(s, x, 3.25, 1.95, 0.8, [h, b], fill=LGREEN, line=GREEN, size=9.5, bold_first=True, first_color=GREEN,
        first_size=11)
    if i < 3:
        arrow(s, x + 1.97, 3.65, x + 2.33, 3.65, color=GREEN)
bullets(s, ["모델 출력이 필요 없음 : 문항 텍스트만으로 선택하므로 **어떤 모델도 실행하기 전에** 벤치마크를 미리 줄여 둘 수 있음"],
        0.45, 4.12, 9.1, 0.4, size=10.5)
header(s, "결과", 0.25, 4.6)
stats = [("4개", "인기 LLM 벤치마크에 적용"), ("66개", "평가한 모델 수"), ("25 ~ 50%", "축소 후 남은 문항 비율")]
for i, (v, l) in enumerate(stats):
    box(s, 0.65 + i * 2.95, 5.02, 2.7, 0.8, [v, l], fill="FFFFFF", line=NAVY, size=10, bold_first=True,
        first_color=NAVY, first_size=20)
bullets(s, [
    "문항 선택을 반복해도 **모델 순위가 일관되게 유지**됨 → 절반 이하 문항으로도 순위 평가 가능",
    "축소본과 원본 순위가 달라지는 경우는 원본 벤치마크의 **편향 신호**인 경우가 많음",
], 0.45, 5.95, 9.1, 0.8, size=11)

# 강건성 분석 (1/2)
s = content_slide(T1, "관련 논문: On the robustness of multilingual text embedding rankings across learning tasks, languages, and benchmark datasets (arXiv 2605.31142); Dataset Scarcity Limits Robust Evaluation of Multilingual Embedding Models: A Case Study of Slavic Languages (arXiv 2608.24477).")
header(s, "강건성 분석과 근거 강도 (Robustness Analysis and Evidence Strength)", 0.25, 1.02, size=15)
meta(s, "Ana Gjorgjevikj · 09:35 ~ 10:10 · 사례 : 다국어 텍스트 임베딩 리더보드(MTEB)", 0.5, 1.4)
box(s, 0.45, 1.75, 4.45, 0.95, ["문제 1 · 순위가 흔들림", "어떤 데이터셋을 넣고 점수를 어떻게 합치느냐에 따라 순위가 바뀜"],
    fill=LRED, line=RED, size=10, bold_first=True, first_color=RED, first_size=11, align=PP_ALIGN.LEFT)
box(s, 5.1, 1.75, 4.45, 0.95, ["문제 2 · 근거가 부족함", "많은 언어는 데이터셋이 너무 적어 확실한 결론을 내릴 수 없음"],
    fill=LRED, line=RED, size=10, bold_first=True, first_color=RED, first_size=11, align=PP_ALIGN.LEFT)
bullets(s, ["MTEB 평균 점수 하나로는 이 두 문제가 보이지 않음"], 0.45, 2.75, 9.1, 0.32, size=10.5)
header(s, "두 가지 안정성 검사와 근거 강도 점수", 0.25, 3.1, size=15)
chk = [("DS · 데이터셋 안정성", ["중복 데이터셋을 빼고 구성을 바꿔도 순위가 유지되는가"]),
       ("RS · 집계 방식 안정성", ["평균·순위 투표 등 집계 방식을 바꿔도 순위가 유지되는가"]),
       ("근거 강도 점수", ["데이터셋 수와 다양성으로 결론의 신뢰도를 평가 (Evidence Strength Score)"])]
for i, (h, b) in enumerate(chk):
    head_box(s, 0.45 + i * 3.07, 3.55, 2.95, 1.05, h, b, body_size=10)
header(s, "분석 결과", 0.25, 4.8)
bullets(s, [
    "5개 언어 × 9개 태스크를 분석하고 **230개 이상 언어**의 결과를 공개 (COSEAL 2026)",
    "대형 LLM 기반 임베더가 대체로 강하고 강건하지만, **꾸준히 상위권에 남는 모델은 일부**뿐",
    "슬라브어 적용 결과 : 많은 언어·태스크가 데이터셋 1개 또는 비슷한 몇 개에 의존 → **안정적으로 보이는 순위도 근거는 부족**할 수 있음",
], 0.45, 5.2, 9.1, 1.6, size=11)

# 강건성 분석 (2/2) — 현장 사진
s = content_slide(T1, "오른쪽 사진은 현장에서 촬영한 발표 슬라이드 (A decision rule that needs no SCT / MCDM knowledge).")
header(s, "판단 규칙 : SCT·MCDM 지식 없이 쓰는 순위 해석법", 0.25, 1.02)
meta(s, "Ana Gjorgjevikj · 현장 슬라이드 기반", 0.5, 1.4)
rules = [("DS ✓ + RS ✓", "완전한 강건성", "데이터셋과 집계 방식을 바꿔도 순위 유지 → 순위가 높으면 가장 강한 추천", GREEN, LGREEN),
         ("RS ✓ only", "조건부 추천", "집계 방식끼리는 일치하나 데이터셋 구성 안정성은 검증 불가", YELD, YEL),
         ("해당 없음", "추천하지 않음", "그 태스크·도메인·언어의 벤치마크 데이터가 부족", MGRAY, LGRAY)]
for i, (k, h, b, c, f) in enumerate(rules):
    y = 1.78 + i * 0.98
    box(s, 0.45, y, 1.45, 0.82, k, fill=c, size=11, color="FFFFFF", bold_first=True, shape=MSO_SHAPE.ROUNDED_RECTANGLE,
        name="판정")
    box(s, 2.0, y, 3.55, 0.82, [h, b], fill=f, line=c, size=9.5, bold_first=True, first_size=11,
        align=PP_ALIGN.LEFT)
picture(s, PHOTO, 5.8, 1.78, w=3.75, h=2.81, caption="현장 슬라이드 (직접 촬영)")
box(s, 0.45, 4.95, 9.1, 0.5, "숫자 하나가 필요하면 : **쓰던 집계 방식 그대로 순위를 쓰되, DS·RS 결과를 함께 보고**",
    fill=LBLUE, size=11, hl=NAVY)
header(s, "의미", 0.25, 5.6)
bullets(s, [
    "리더보드 순위를 ‘누가 1등인가’가 아니라 **‘그 순위가 얼마나 단단한가’**와 함께 읽어야 함",
    "평가 데이터가 적은 영역(언어·도메인)에서는 순위를 근거로 한 모델 선택을 보류하는 것이 맞음",
], 0.45, 6.0, 9.1, 0.85, size=11)

# xLLMBench
s = content_slide(T1, "관련 논문: User-Defined Trade-Offs in LLM Benchmarking: Balancing Accuracy, Scale, and Sustainability (Knowledge-Based Systems, 2025).")
header(s, "상황별 LLM 선택 — xLLMBench", 0.25, 1.02)
meta(s, "Barbara Korošić Seljak · 10:25 ~ 10:50", 0.5, 1.4)
teams = [("작은 모델이 필요한 팀", "폰·엣지 기기에서 돌아가야 함"), ("환경 비용을 따지는 팀", "에너지 사용량과 CO₂ 배출이 우선"),
         ("정확도가 최우선인 팀", "특정 도메인에서 최고 성능")]
for i, (h, b) in enumerate(teams):
    head_box(s, 0.45 + i * 3.07, 1.75, 2.95, 0.85, h, [b], body_size=10, align=PP_ALIGN.CENTER)
bullets(s, ["정확도 하나로는 모델을 고를 수 없음 : 목표끼리 충돌하고, 사람 피드백으로 순위를 정하면 비용이 크고 실제 요구와 어긋날 수 있음"],
        0.45, 2.68, 9.1, 0.55, size=10.5)
header(s, "xLLMBench 절차 : 내 기준으로 만드는 모델 순위", 0.25, 3.25, size=15)
st = [("① 기준 고르기", "성능(정확도) + 실용(크기·에너지·배출량)"), ("② 가중치 정하기", "내 상황에서 무엇이 더 중요한가"),
      ("③ MCDM 순위", "충돌하는 기준을 해석 가능한 순위 하나로")]
for i, (h, b) in enumerate(st):
    x = 0.45 + i * 3.1
    box(s, x, 3.7, 2.7, 0.8, [h, b], fill=LBLUE, line=NAVY, size=9.5, bold_first=True, first_color=NAVY,
        first_size=11)
    if i < 2:
        arrow(s, x + 2.72, 4.1, x + 3.08, 4.1)
header(s, "적용 결과", 0.25, 4.7)
bullets(s, [
    "적용 설정 : ① 여러 벤치마크 결과 결합 ② 한 데이터셋의 여러 지표 결합",
    "HuggingFace 리더보드와 HELM Classic v0.4.0에 적용 → **상관된 데이터셋이나 공정성 지표를 반영하면 순위가 바뀜**",
    "우선순위를 바꿔 보면 모델 성격이 드러남 : 기준과 무관하게 자리를 지키는 모델 ↔ 기준에 따라 크게 오르내리는 모델",
], 0.45, 5.1, 9.1, 1.7, size=11)

# 패널 + 정리
s = content_slide(T1)
header(s, "패널 : 신뢰할 수 있는 평가를 위한 남은 과제", 0.25, 1.02)
meta(s, "11:00 ~ 12:00 · Open Challenges and Future Directions", 0.5, 1.4)
panel = [("Eva Tuba", "사회 · Jožef Stefan Inst."), ("Razvan Pascanu", "Google DeepMind · Mila"),
         ("Lennart Purucker", "Prior Labs · Freiburg"), ("Sašo Džeroski", "Jožef Stefan Inst."),
         ("Joaquin Vanschoren", "TU Eindhoven")]
for i, (n, a) in enumerate(panel):
    box(s, 0.45 + i * 1.84, 1.75, 1.74, 0.6, [n, a], fill=TEAL if i == 0 else LBLUE, size=8.5,
        color="FFFFFF" if i == 0 else GRAY, bold_first=True, first_color="FFFFFF" if i == 0 else DARK, first_size=10)
topics = ["순위를 뒷받침하려면 근거가 얼마나 다양해야 하나", "벤치마크가 갱신될 때 강건성을 어떻게 추적하나",
          "에이전트·멀티모달 태스크에서 ‘중복’의 의미", "평가 설계를 사전 등록해야 하나",
          "리더보드 가중치는 누가 정해야 하나", "에너지 비용을 고려한 인스턴스별 모델 라우팅"]
for i, t in enumerate(topics):
    x = 0.45 + (i % 3) * 3.07
    y = 2.55 + (i // 3) * 0.72
    num_dot(s, x + 0.08, y + 0.17, i + 1)
    box(s, x + 0.4, y, 2.55, 0.6, t, fill=LGRAY, size=9.5, align=PP_ALIGN.LEFT)
header(s, "튜토리얼 ① 정리 : 점수가 아니라 근거를 보고하라", 0.25, 4.15, size=15)
sumr = [("중복을 걸러내라", "의미가 겹치는 문항을 빼면 비용과 편향이 함께 줄어듦"),
        ("흔들어 보라", "데이터셋 구성(DS)과 집계 방식(RS)을 바꿔도 순위가 유지되는지 확인"),
        ("근거의 양을 밝혀라", "데이터셋 수와 다양성이 부족하면 안정적인 순위도 믿기 어려움"),
        ("내 기준으로 골라라", "크기·에너지·정확도 등 상황에 맞는 다기준 순위")]
for i, (h, b) in enumerate(sumr):
    x = 0.45 + (i % 2) * 4.6
    y = 4.6 + (i // 2) * 1.08
    head_box(s, x, y, 4.5, 0.95, f"{i + 1}. {h}", [b], body_size=10)

# =====================================================================
# 4. 튜토리얼 ②
T2 = "4. 12.07 튜토리얼 ② : 불확실성 정량화 (UQ)"
SRC2 = "원본 : 튜토리얼 공개 슬라이드 (sites.google.com/view/neurips2026-uncertainty)"

s = content_slide(T2, SRC2)
header(s, "Uncertainty Quantification : LLM 환각 탐지부터 추론·AI 에이전트까지", 0.25, 1.02, size=15)
meta(s, "Artem Shelmanov · Ekaterina Fadeeva · Maxim Panov · 09:00 ~ 12:00 · Grand Ballroom B2 – B3", 0.5, 1.4)
table(s, [
    ["시간", "발표", "발표자"],
    ["09:00", "도입 — LLM은 여전히 환각한다", "A. Shelmanov"],
    ["09:15", "불확실성 정량화의 기초", "M. Panov"],
    ["09:30", "LLM 환각 탐지", "M. Panov · E. Fadeeva"],
    ["10:30", "내부 상태 탐침과 LM-Polygraph", "E. Fadeeva"],
    ["10:55", "더 강하고 효율적인 추론", "A. Shelmanov"],
    ["11:25", "AI 에이전트의 불확실성", "A. Shelmanov"],
    ["11:50", "결론 · 데모 · Q&A", "공동"],
], 0.65, 1.75, 8.7, [1.0, 5.2, 2.5], rowh=0.27, size=10, aligns=["ctr", "l", "ctr"])
header(s, "불확실성으로 푸는 세 가지 신뢰성 문제", 0.25, 4.05, size=15)
tasks = [("선택적 생성", ["불확실성이 기준보다 낮을 때만 답하고 아니면 ‘모르겠다’", "의료·금융·법률처럼 오류 비용이 큰 곳"]),
         ("주장 단위 환각 탐지", ["긴 답변 속에서 의심스러운 주장만 골라 표시"]),
         ("과잉 사고 방지", ["추론 중 확신이 들면 생각을 멈추고 답함"])]
for i, (h, b) in enumerate(tasks):
    head_box(s, 0.45 + i * 3.07, 4.5, 2.95, 1.2, h, b, body_size=10)
box(s, 0.45, 5.88, 9.1, 0.75, ["평가 지표 PRR (Prediction-Rejection Ratio)",
                               "불확실한 답부터 거절할 때 남은 답의 품질이 얼마나 오르는지 (랜덤 0 ~ 오라클 1)"],
    fill=LBLUE, size=10, bold_first=True, first_color=NAVY, first_size=11, align=PP_ALIGN.LEFT)

sections = [
    ("도입 — LLM은 여전히, 꽤 많이 환각한다", "Artem Shelmanov · 09:00 ~ 09:15",
     ("p7.jpg", "원본 p.7 : 모를 때 오답을 내는 비율 (AA-Omniscience)"),
     ("p17.jpg", "원본 p.17 : 외부 검증기와 UQ는 상호 보완"),
     ["최신 LLM도 모를 때 ‘모른다’ 대신 오답을 냄 : **Nemotron 3 Nano 4B 89.1%, Gemma 4 31B 85.5%**",
      "원인 : 사후학습 보상이 ‘모르겠다’보다 추측을 유리하게 만들고, 보정된 확률 모델은 본질적으로 환각을 피할 수 없음",
      "실제 사례 : Apple Intelligence가 BBC 뉴스 알림을 잘못 요약(2024.12) → 기능 일시 중단",
      "외부 검증기(팩트체커·RAG)는 외부 지식을, **UQ는 모델 내부 신호(로짓·샘플·hidden state·attention)**를 쓰므로 서로 보완적"]),
    ("불확실성 정량화의 기초", "Maxim Panov · 09:15 ~ 09:30",
     ("p33.jpg", "원본 p.33 : 우연적 vs 인식적 불확실성"),
     ("p52.jpg", "원본 p.52 : 비지도 UQ 방법의 분류"),
     ["**우연적(aleatoric)** : 데이터 자체의 노이즈·모호함, 데이터를 더 모아도 줄지 않음 (= Bayes risk)",
      "**인식적(epistemic)** : 모델의 지식 부족, 데이터를 더 모으면 줄어듦 (= excess risk)",
      "LLM이 어려운 이유 : 출력이 긴 시퀀스, 학습 데이터 비공개, 앙상블 학습 비현실적 → Minimum Bayes Risk 관점에서 시퀀스 확률·일관성 측정을 유도",
      "방법 지도 : 블랙박스(Verbalized·Consistency) ↔ 화이트박스(Information-theoretic·Introspective), 둘을 섞은 하이브리드"]),
    ("LLM 환각 탐지", "Maxim Panov · Ekaterina Fadeeva · 09:30 ~",
     ("p80.jpg", "원본 p.80 : CoCoA (정보이론 × 일관성)"),
     ("p81.jpg", "원본 p.81 : 방법별 평균 PRR 비교"),
     ["토큰 확률 기반 : 시퀀스 확률·perplexity·평균 토큰 엔트로피 (짧은 답 편향은 길이 정규화로 완화)",
      "함정 : 동의어처럼 사실과 무관한 대안도 불확실성으로 셈 → **CCP**는 의미가 다른 대안만 셈, TokenSAR·Focus는 의미 토큰에 가중",
      "샘플 간 일관성 : 의미 엔트로피, 그래프 기반(EigVal) 등 여러 샘플 답변이 얼마나 갈라지는지 측정",
      "**CoCoA = 정보이론 점수 × (1 − 샘플 유사도)** → 평균 PRR 0.446으로 비교 방법 중 최고",
      "빔 서치 기반 일관성은 샘플링보다 오차가 작고, 확산 LLM용 D-CoCoA는 재샘플링 없이 최대 100배 저렴"]),
    ("내부 상태 탐침과 LM-Polygraph", "Ekaterina Fadeeva · 10:30 ~ 10:55",
     ("p113.jpg", "원본 p.113 : 불확실성 헤드 (UHead)"),
     ("p121.jpg", "원본 p.121 : 실전 UQ 방법 선택 흐름도"),
     ["**RAUQ** (ICML 2026) : 환각 순간 일부 attention head의 ‘직전 토큰’ 주의가 떨어짐 → 학습 없이 forward pass 1번으로 점수화",
      "지도형 탐지기 : GPT-4o 판정으로 주장 단위 참/거짓 라벨 → 고정된 LLM의 hidden state·attention → 작은 탐지기(선형 프로브·MLP·UQ head ≤ 100M)",
      "**UHead** : 전기 도메인 PR-AUC 0.660 (기존 지도형 0.530, 비지도 CCP 0.490), 도메인·언어를 넘어서도 성능 유지",
      "**LM-Polygraph** : 40개 이상 UQ 방법을 통합 API로 제공 (HuggingFace·vLLM·API 모델) → 접근 수준·샘플링 예산·라벨 유무로 방법 선택"]),
    ("더 강하고 효율적인 추론", "Artem Shelmanov · 10:55 ~ 11:25",
     ("p133.jpg", "원본 p.133 : BELT — 더 생각하다 맞던 답이 틀어짐"),
     ("p139.jpg", "원본 p.139 : ReDAct 성공률과 비용 (ALFWorld)"),
     ["확신이 들면 생각을 멈춤 : 체크포인트마다 답을 시험 제안해 불확실성 추정 → MATH-500 추론 토큰 29~44.5% 절감",
      "**BELT** : hidden state 프로브로 ‘지금 멈춰도 맞나’ 예측 → 52% 절감·정확도 손실 없음 (에이전트 작업 85% 절감)",
      "**ReDAct** : 불확실할 때만 큰 모델에 위임 → 성공률 80.8% (GPT-5.2 단독 78.3%), 위임 15%, 비용 −64%",
      "단계 채점·선택적 분기 : ReProbe로 PRM 대체, 불확실한 단계에서만 분기 → ThinkBooster 툴킷으로 공개"]),
    ("AI 에이전트의 불확실성", "Artem Shelmanov · 11:25 ~ 11:50",
     ("p172.jpg", "원본 p.172 : 도구 사용의 두 가지 결정"),
     ("p184.jpg", "원본 p.184 : 베이지안 증거 융합 결과"),
     ["① 찾아볼까 : 확신하면 바로 답, 불확실하면 검색 — UALA 도구 호출 81%↓·EM 32.0 → 38.2%, FLARE는 문장마다 판단",
      "② 실행해도 될까 : SAGE-Agent는 정보 가치가 큰 질문만(질문 46%↓), 함수 호출 UQ는 구조(인자 순서·의미 토큰)를 반영",
      "③ 지금 해답이 맞을 확률은 : 메타모델이 b_t = P(정답 | 관측)을 추적하고 LLM 불확실성 + 도구 결과로 갱신",
      "**베이지안 증거 융합** : 실패 탐지 PRR@0.5 검색 .555 · 코딩 .338 · 인터랙티브 .526 (최고 기존 대비 +11 / +15 / +6%)",
      "**베이지안 제어** : 어려운 문제 + 비싼 검증 + 불완전한 확인 수단일 때 ‘검증은 이득일 때만’ (6 LLM × 9 코딩 벤치마크)"]),
    ("결론과 열린 질문", "Shelmanov · Fadeeva · Panov · 11:50 ~ 12:00",
     ("p192.jpg", "원본 p.192 : 열린 연구 질문"),
     ("p196.jpg", "원본 p.196 : 최종 요약"),
     ["**오류 탐지** : 하이브리드(CoCoA)와 내부 신호(RAUQ, UHead)가 강함",
      "**계산 안내** : 더 생각할지·도구를 쓸지·큰 모델에 넘길지·멈출지를 불확실성으로 결정",
      "**증거 결합** : 모델 불확실성은 외부 검증과 도구 피드백을 보완 (베이지안 융합)",
      "열린 질문 : 새 아키텍처(확산·flow-matching·looped LLM)의 UQ, 추론 기법 조합, 불확실성 인지 에이전트 하네스",
      "공개 도구 : LM-Polygraph (UQ 40개 이상) · ThinkBooster (추론 TTC 확장) · UHead (지도형 UQ head)"]),
]
for name, who, a, b, items in sections:
    s = content_slide(T2, SRC2)
    header(s, name, 0.25, 1.02)
    meta(s, who, 0.5, 1.4)
    y = two_images(s, a[0], b[0], a[1], b[1])
    header(s, "주요 내용", 0.25, y + 0.02, size=14)
    bullets(s, items, 0.45, y + 0.4, 9.1, 6.95 - (y + 0.4), size=11, ln=115, before=3)

# =====================================================================
# 종합
s = content_slide("종합. 시사점 및 활용 방안", "12.07 튜토리얼 기준. 12.08 이후 내용을 추가하면서 갱신.")
header(s, "12.07 튜토리얼 공통 메시지", 0.25, 1.02)
box(s, 0.45, 1.45, 9.1, 0.7, ["숫자 하나를 그대로 믿지 말 것",
                              "순위든 답이든, 그 근거가 얼마나 단단한지(강건성·불확실성)를 함께 보고해야 함"],
    fill=TEAL, size=11, color="FFFFFF", bold_first=True, first_size=14)
header(s, "연구 활용 방안 (검토)", 0.25, 2.35)
table(s, [
    ["튜토리얼 내용", "활용 방향"],
    ["벤치마크 압축 (중복 문항 제거)", "의미가 겹치는 주행 시나리오를 걸러 HIL 시험 시간·비용 단축"],
    ["강건성 분석 (DS·RS, 근거 강도)", "인지 성능 비교 시 시나리오 구성·집계 방식을 바꿔도 결론이 유지되는지 함께 보고"],
    ["xLLMBench (다기준 순위)", "정확도·연산량·전력 등 목적별 가중치로 모델·하드웨어 구성 선택"],
    ["UQ (CoCoA · RAUQ · UHead)", "인지 모델 불확실성으로 위험 구간 표시, 영상 이벤트 저장 기준 보완"],
    ["베이지안 제어 (검증은 이득일 때만)", "실차·HIL 재시험 같은 비싼 검증을 기대 이득이 클 때만 수행하는 시험 계획"],
], 0.45, 2.8, 9.1, [3.2, 5.9], rowh=0.48, size=10, aligns=["l", "l"])
header(s, "향후 계획", 0.25, 5.8)
bullets(s, ["12.08 ~ 12.11 참석 세션 내용을 일자별로 추가하고, 활용 방안을 보완"], 0.45, 6.2, 9.1, 0.4, size=11)

# =====================================================================
# 양식 (숨김) — 일자별 발표 추가용
s = content_slide("N. 12.0X 세션명", "숨김 슬라이드 : 복사해서 새 발표 슬라이드로 사용 (숨기기 해제).")
header(s, "발표 제목", 0.25, 1.02)
meta(s, "발표자 · 시간 · 장소", 0.5, 1.4)
for i in range(2):
    box(s, 0.65 + i * 4.5, 1.72, 4.2, 2.36, "원본 슬라이드 이미지 (없으면 삭제)", fill=LGRAY, line=BORDER, size=10,
        color=MGRAY, name="그림 자리")
header(s, "주요 내용", 0.25, 4.36, size=14)
bullets(s, ["주요 내용 1", "주요 내용 2", "주요 내용 3"], 0.45, 4.74, 9.1, 2.0, size=10.5)
s._element.set("show", "0")

# 감사합니다
thanks_id.set('id', str(max(int(e.get('id')) for e in sldIdLst) + 1))
sldIdLst.append(thanks_id)
from pptx.opc.packuri import PackURI
for i, sl in enumerate(prs.slides):
    sl.part.partname = PackURI('/ppt/slides/tmp%d.xml' % (i + 1))
    if sl.has_notes_slide:
        sl.notes_slide.part.partname = PackURI('/ppt/notesSlides/tmpn%d.xml' % (i + 1))
for i, sl in enumerate(prs.slides):
    sl.part.partname = PackURI('/ppt/slides/slide%d.xml' % (i + 1))
    if sl.has_notes_slide:
        sl.notes_slide.part.partname = PackURI('/ppt/notesSlides/notesSlide%d.xml' % (i + 1))
prs.save(OUT)
print("saved", OUT, len(prs.slides))
