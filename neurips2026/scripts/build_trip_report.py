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
            a = (aligns[c] if aligns else "ctr") if r else "ctr"
            for li, line in enumerate(rows[r][c].split("\n")):
                p = tf.paragraphs[0] if li == 0 else tf.add_paragraph()
                set_ppr(p)
                p.alignment = {"ctr": PP_ALIGN.CENTER, "l": PP_ALIGN.LEFT}[a]
                add_runs(p, line, size, "FFFFFF" if r == 0 else DARK, bold=(r == 0), hl=NAVY if r else None)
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
    "AI 모델 평가 신뢰성(benchmark robustness)과 **Uncertainty Quantification (UQ)** 분야 최신 연구 동향 조사",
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
    ["12.07 (월)", "Tutorials — Robust Evaluation · Uncertainty Quantification · Bandit·RL for Agentic-AI", "3장"],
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
    "Tutorial, Main Conference (Oral · Poster), Workshop, Expo 등으로 구성",
], 0.45, 1.42, 9.1, 1.05, size=12)
# 개최 도시
cities = [("Sydney (Main)", ["본 출장 참석지", "2026.12.06 ~ 12.12"], TEAL),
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
bullets(s, ["Evaluation reliability, Uncertainty Quantification, AI Agents 등 자율주행 인지·검증 연구와 연결되는 세션 위주"],
        0.45, 6.05, 9.1, 0.6, size=12)


# =====================================================================
# 3. 12.07 (월) Day 1 — 하루 최대 4장 : 독특한 발표 4개 (오전 2 · 오후 2)
D1 = "3. 12.07 (월) Tutorials"

# ① 오전 — Robustness Analysis and Evidence Strength (현장 사진)
s = content_slide(D1, "Tutorial: From Scores to Evidence: Robust Evaluation of Foundation Models (Eftimov, Gjorgjevikj, Korošić Seljak). "
                      "원본 슬라이드 미공개 → 현장 사진·발표 초록·관련 논문(arXiv 2605.31142, 2608.24477)으로 정리.")
header(s, "[오전] Robustness Analysis and Evidence Strength", 0.25, 1.02, size=16)
meta(s, "From Scores to Evidence · Ana Gjorgjevikj (Jožef Stefan Institute) · 09:35 – 10:10 · Darling Harbour Theatre", 0.5, 1.4)
chk = [("DS · Dataset-composition Stability", "중복 데이터셋을 빼고 구성을 바꿔도 모델 순위가 유지되는가"),
       ("RS · Ranking-scheme Stability", "Mean · Borda 등 집계 방식(ranking scheme)을 바꿔도 순위가 유지되는가"),
       ("Evidence Strength Score", "데이터셋 수와 다양성으로 결론의 신뢰도를 점수화")]
for i, (h, b) in enumerate(chk):
    head_box(s, 0.45, 1.75 + i * 0.93, 5.0, 0.83, h, [b], body_size=10)
picture(s, PHOTO, 5.65, 1.75, w=3.9, h=2.925, caption="현장 슬라이드 (직접 촬영)")
header(s, "A decision rule that needs no SCT / MCDM knowledge", 0.25, 4.62, size=14)
rules = [("DS ✓ + RS ✓", "**Full robustness** — 데이터셋·집계 방식을 바꿔도 순위 유지 → 순위가 높으면 가장 강한 추천", GREEN, LGREEN),
         ("RS ✓ only", "**Conditional** — 집계 방식끼리는 일치하나 데이터셋 구성 안정성은 검증 불가", YELD, YEL),
         ("Not applicable", "**No recommendation** — 그 태스크·도메인·언어의 벤치마크 데이터가 부족", MGRAY, LGRAY)]
for i, (k, b, c, f) in enumerate(rules):
    y = 5.02 + i * 0.4
    box(s, 0.45, y, 1.35, 0.34, k, fill=c, size=10, color="FFFFFF", bold_first=True,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, name="판정")
    box(s, 1.9, y, 7.65, 0.34, b, fill=f, line=c, size=10, align=PP_ALIGN.LEFT, lw=0.75, hl=DARK)
bullets(s, ["MTEB 분석 (5 languages × 9 tasks, 230+ languages 결과 공개) : 꾸준히 상위권인 모델은 일부뿐이고, 데이터셋이 적은 언어는 "
            "**안정적으로 보이는 순위도 근거가 부족** → Need a single number? 쓰던 ranking scheme을 유지하되 **DS·RS를 함께 보고**"],
        0.45, 6.25, 9.1, 0.7, size=10.5)

# ② 오전 — Uncertainty in AI Agents
s = content_slide(D1, "Tutorial: Uncertainty Quantification: From Detecting LLM Hallucinations to Strengthening Reasoning and AI Agents "
                      "(Shelmanov, Fadeeva, Panov). 원본 : sites.google.com/view/neurips2026-uncertainty")
header(s, "[오전] Uncertainty in AI Agents", 0.25, 1.02, size=16)
meta(s, "Uncertainty Quantification Tutorial · Artem Shelmanov · 11:25 – 11:50 · Grand Ballroom B2 – B3", 0.5, 1.4)
y = two_images(s, "p172.jpg", "p184.jpg", "원본 p.172 : Two decisions about tool use", "원본 p.184 : Bayesian evidence fusion: Results")
header(s, "주요 내용", 0.25, y + 0.02, size=14)
bullets(s, [
    "**Idea 1 · Look it up?** 근거가 충분하면 검색 생략, 불확실하면 재검색 (UALA : tool call 81%↓, EM 32.0 → 38.2%)",
    "**Idea 2 · Ready to act?** 변경 전 대상·인자 확인 (SAGE-Agent : 꼭 필요한 clarification만, 질문 46%↓)",
    "**Idea 3 · Meta-model** : b_t = P(correct | observations)를 LLM uncertainty + tool feedback으로 추적",
    "**Bayesian evidence fusion** : failure detection PRR@0.5 .555 / .338 / .526 (Retrieval / Coding / Interactive, +11 / +15 / +6%)",
    "**Bayesian control** : costly verification + imperfect checks일 때 ‘verify only when it pays’ (6 LLMs × 9 coding benchmarks)",
], 0.45, y + 0.4, 9.1, 6.95 - (y + 0.4), size=10.5)

# ③ 오후 — Part I
RLNOTE = ("Tutorial: From Heuristics to Guarantees: Bandit and RL Blueprint for Reliable Agentic-AI "
          "(Aadirupa Saha, Arun Verma, Djallel Bouneffouf). 슬라이드 미공개 → 프로젝트 페이지(rl-for-agentic-ai.github.io) 프로그램 기반 정리.")
s = content_slide(D1, RLNOTE)
header(s, "[오후] Tool & Model Selection · Self-Improvement as Bandits", 0.25, 1.02, size=16)
meta(s, "From Heuristics to Guarantees: Bandit and RL Blueprint for Reliable Agentic-AI (Part I) · Aadirupa Saha · 14:00 – · Grand Ballroom B2 – B3", 0.5, 1.4)
fb = [("Noisy feedback", "LLM judge·사용자 반응이 일관되지 않음"), ("Delayed feedback", "성공 여부가 작업이 끝나야 드러남"),
      ("Expensive feedback", "평가 한 번에 API 비용·사람 시간이 듦")]
for i, (h, b) in enumerate(fb):
    box(s, 0.45 + i * 2.38, 1.75, 2.25, 0.72, [h, b], fill=LRED, line=RED, size=9.5, bold_first=True,
        first_color=RED, first_size=11)
arrow(s, 7.6, 2.11, 7.95, 2.11, color=GREEN)
box(s, 8.0, 1.75, 1.55, 0.72, ["Heuristics →", "Principled Bandit·RL"], fill=LGREEN, line=GREEN, size=9.5, bold_first=True,
    first_color=GREEN, first_size=10)
header(s, "핵심 주장 : 5 core challenges share a common formal structure", 0.25, 2.62, size=14)
bullets(s, ["Model Selection · Self-Improvement · Adaptation & Personalization · Orchestration · Alignment with Human Feedback → "
            "각각 **explicit bandit / RL formulation**으로 쓰고 regret · sample complexity · safe exploration 같은 **이론적 보장**을 가져옴"],
        0.45, 3.0, 9.1, 0.55, size=10.5)
table(s, [
    ["Challenge", "Bandit · RL Formulation", "Systems"],
    ["Tool & Model Selection\n요청마다 어떤 LLM·도구로?",
     "Routing as a contextual bandit (quality–cost trade-off)\nBandits with knapsacks (budget) · Dueling bandits (pairwise judgments)", "RouteLLM\nFrugalGPT"],
    ["Self-Improvement\n어떤 프롬프트·설정이 최선?",
     "Best-arm identification over prompts & configurations\nLabel-free dueling bandits with LLM judges · Prompt revision as an MDP", "OPRO · ProTeGi\nTRIPLE"],
], 0.45, 3.65, 9.1, [2.35, 5.15, 1.6], rowh=0.62, size=9.5, aligns=["l", "l", "ctr"])
header(s, "Formalism Primer", 0.25, 5.65, size=14)
bullets(s, ["Multi-armed · Contextual · Dueling bandits, MDP · POMDP",
            "평가 기준 : **Regret** (최선 대비 누적 손실) · **Sample complexity** (필요한 시험 횟수) · **Safe exploration**"],
        0.45, 6.03, 9.1, 0.9, size=10.5)

# ④ 오후 — Part II · Demo · Panel
s = content_slide(D1, RLNOTE + " Panel : Jean Kossaifi (NVIDIA), Branislav Kveton (Adobe Research), Bryan Kian Hsiang Low (NUS).")
header(s, "[오후] Adaptation · Orchestration · Alignment with Human Feedback", 0.25, 1.02, size=16)
meta(s, "From Heuristics to Guarantees (Part II · Demo · Panel) · Arun Verma, Djallel Bouneffouf · – 17:00 · Grand Ballroom B2 – B3", 0.5, 1.4)
table(s, [
    ["Challenge", "Bandit · RL Formulation", "Systems"],
    ["Adaptation &\nPersonalization", "Contextual bandits over user/session features · Dueling bandits (relative preferences)\n**Off-policy evaluation** : 과거 상호작용 로그로 새 정책을 안전하게 사전 평가", "FSPO · T-POP"],
    ["Orchestration &\nMulti-Agent", "Step-level contextual bandits (다음 도구·에이전트 선택)\nMDP·POMDP under sparse terminal rewards + credit assignment (MCTS/UCT, actor-critic)", "AFlow\nToolOrchestra"],
    ["Alignment with\nHuman Feedback", "Contextual dueling bandits (Bradley–Terry; conservative·constrained·Nash)\nKL-regularized RLHF (PPO) · DPO · Nash preference games", "InstructGPT\nDPO"],
], 0.45, 1.75, 9.1, [1.75, 5.85, 1.5], rowh=0.6, size=9.5, aligns=["ctr", "l", "ctr"])
header(s, "Hands-on Demo (Djallel Bouneffouf)", 0.25, 4.25, size=14)
demos = [("Model Routing", "contextual bandit으로 요청별 LLM 선택"), ("Prompt Optimization", "best-arm identification"),
         ("Preference Alignment", "RLHF · DPO under BTL preferences")]
for i, (h, b) in enumerate(demos):
    x = 0.45 + i * 3.1
    box(s, x, 4.65, 2.75, 0.62, [h, b], fill=LBLUE, line=NAVY, size=9.5, bold_first=True, first_color=NAVY, first_size=11)
header(s, "Open Problems & Panel : Principled vs. Heuristic Approaches to Agentic AI", 0.25, 5.42, size=14)
bullets(s, [
    "Open problems : **Safe exploration**, long-horizon credit assignment, personalization at scale",
    "패널 쟁점 : 오늘 에이전트가 reliable하게 할 수 있는 일과 한계, **언제 혼자 행동하고 언제 human oversight가 필요한지** 판단하는 법",
], 0.45, 5.8, 9.1, 1.1, size=10.5)

# =====================================================================
# 종합
s = content_slide("종합. 시사점 및 활용 방안", "12.07 기준. 12.08 이후 내용을 추가하면서 갱신.")
header(s, "12.07 공통 메시지", 0.25, 1.02)
box(s, 0.45, 1.45, 9.1, 0.7, ["From Scores / Heuristics to Evidence & Guarantees",
                              "순위든 답이든 결정이든, 숫자 하나를 그대로 믿지 말고 근거의 강도·불확실성·이론적 보장을 함께 따져야 함"],
    fill=TEAL, size=11, color="FFFFFF", bold_first=True, first_size=14)
header(s, "연구 활용 방안 (검토)", 0.25, 2.35)
table(s, [
    ["12.07 발표 내용", "활용 방향"],
    ["Robustness Analysis (DS · RS, Evidence Strength)", "인지 성능 비교 시 시나리오 구성·집계 방식을 바꿔도 결론이 유지되는지 함께 보고"],
    ["Uncertainty in AI Agents (Bayesian fusion · control)", "인지 모델 uncertainty로 위험 구간 표시, 실차·HIL 재시험은 기대 이득이 클 때만"],
    ["Contextual bandit · Best-arm identification", "제한된 HIL 시험 시간 안에서 우선 검증할 모델·설정·시나리오를 순차적으로 선택"],
    ["Off-policy evaluation", "새 알고리즘을 적용하기 전에 기존 주행 로그로 성능을 사전 추정"],
], 0.45, 2.8, 9.1, [3.6, 5.5], rowh=0.55, size=10, aligns=["l", "l"])
header(s, "향후 계획", 0.25, 5.75)
bullets(s, ["12.08 ~ 12.11 참석 세션을 일자별 최대 4장(독특한 발표 4개)으로 추가하고, 활용 방안을 보완"],
        0.45, 6.15, 9.1, 0.4, size=11)

# =====================================================================
# 양식 (숨김) — 일자별 발표 추가용
s = content_slide("N. 12.0X (요일) 세션 구분", "숨김 슬라이드 : 복사해서 새 발표 슬라이드로 사용 (숨기기 해제). 하루 최대 4장.")
header(s, "[오전/오후] 발표 제목 — 한 줄 요약", 0.25, 1.02, size=16)
meta(s, "세션명 · 발표자 · 시간 · 장소", 0.5, 1.4)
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
