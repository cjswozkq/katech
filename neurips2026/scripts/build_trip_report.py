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
    ["12.07 (월)", "튜토리얼 3건 — 평가 강건성 · 불확실성 정량화 (오전) / 에이전트용 밴딧·RL (오후)", "3장"],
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


# =====================================================================
# 3. 12.07 (월) Day 1 — 하루 최대 4장 : 독특한 발표 4개 (오전 2 · 오후 2)
D1 = "3. 12.07 (월) 튜토리얼"

# ① 오전 — 강건성 분석과 근거 강도 (현장 사진)
s = content_slide(D1, "튜토리얼 ① From Scores to Evidence: Robust Evaluation of Foundation Models (Eftimov, Gjorgjevikj, Korošić Seljak). "
                      "원본 슬라이드 미공개 → 현장 사진·발표 초록·관련 논문(arXiv 2605.31142, 2608.24477)으로 정리.")
header(s, "[오전] 강건성 분석과 근거 강도 — 순위는 얼마나 단단한가", 0.25, 1.02, size=16)
meta(s, "튜토리얼 ① From Scores to Evidence · Ana Gjorgjevikj (Jožef Stefan Institute) · 09:35 ~ 10:10 · Darling Harbour Theatre", 0.5, 1.4)
chk = [("DS · 데이터셋 안정성", "중복 데이터셋을 빼고 구성을 바꿔도 모델 순위가 유지되는가"),
       ("RS · 집계 방식 안정성", "평균·순위 투표 등 집계 방식을 바꿔도 순위가 유지되는가"),
       ("근거 강도 점수", "데이터셋 수와 다양성으로 결론의 신뢰도를 점수화 (Evidence Strength Score)")]
for i, (h, b) in enumerate(chk):
    head_box(s, 0.45, 1.75 + i * 0.93, 5.0, 0.83, h, [b], body_size=10)
picture(s, PHOTO, 5.65, 1.75, w=3.9, h=2.925, caption="현장 슬라이드 (직접 촬영)")
header(s, "판단 규칙 : SCT·MCDM 지식 없이 쓰는 순위 해석법", 0.25, 4.62, size=14)
rules = [("DS ✓ + RS ✓", "완전한 강건성 — 데이터셋·집계 방식을 바꿔도 순위 유지 → 순위가 높으면 가장 강한 추천", GREEN, LGREEN),
         ("RS ✓ only", "조건부 추천 — 집계 방식끼리는 일치하나 데이터셋 구성 안정성은 검증 불가", YELD, YEL),
         ("해당 없음", "추천하지 않음 — 그 태스크·도메인·언어의 벤치마크 데이터가 부족", MGRAY, LGRAY)]
for i, (k, b, c, f) in enumerate(rules):
    y = 5.02 + i * 0.4
    box(s, 0.45, y, 1.35, 0.34, k, fill=c, size=10, color="FFFFFF", bold_first=True,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, name="판정")
    box(s, 1.9, y, 7.65, 0.34, b, fill=f, line=c, size=10, align=PP_ALIGN.LEFT, lw=0.75)
bullets(s, ["MTEB 분석(5개 언어 × 9개 태스크, 230개+ 언어 결과 공개) : 꾸준히 상위권에 남는 모델은 일부뿐이고, "
            "데이터셋이 적은 언어는 **안정적으로 보이는 순위도 근거가 부족**함 → 숫자 하나가 필요하면 쓰던 순위에 **DS·RS를 함께 보고**"],
        0.45, 6.25, 9.1, 0.7, size=10.5)

# ② 오전 — AI 에이전트의 불확실성
s = content_slide(D1, "튜토리얼 ② Uncertainty Quantification: From Detecting LLM Hallucinations to Strengthening Reasoning and AI Agents "
                      "(Shelmanov, Fadeeva, Panov). 원본 : sites.google.com/view/neurips2026-uncertainty")
header(s, "[오전] AI 에이전트의 불확실성 — 언제 찾아보고, 언제 검증할까", 0.25, 1.02, size=16)
meta(s, "튜토리얼 ② Uncertainty Quantification · Artem Shelmanov · 11:25 ~ 11:50 · Grand Ballroom B2 – B3", 0.5, 1.4)
y = two_images(s, "p172.jpg", "p184.jpg", "원본 p.172 : 도구 사용의 두 가지 결정", "원본 p.184 : 베이지안 증거 융합 결과")
header(s, "주요 내용", 0.25, y + 0.02, size=14)
bullets(s, [
    "① 찾아볼까 : 확신하면 바로 답, 불확실하면 검색 — UALA 도구 호출 81%↓·EM 32.0 → 38.2%, FLARE는 문장마다 판단",
    "② 실행해도 될까 : SAGE-Agent는 정보 가치가 큰 질문만(질문 46%↓), 함수 호출 UQ는 구조(인자 순서·의미 토큰)를 반영",
    "③ 지금 해답이 맞을 확률은 : 메타모델이 b_t = P(정답 | 관측)을 추적하고 LLM 불확실성 + 도구 결과로 갱신",
    "**베이지안 증거 융합** : 실패 탐지 PRR@0.5 검색 .555 · 코딩 .338 · 인터랙티브 .526 (최고 기존 대비 +11 / +15 / +6%)",
    "**베이지안 제어** : 어려운 문제 + 비싼 검증 + 불완전한 확인 수단일 때 ‘검증은 이득일 때만’ (6 LLM × 9 코딩 벤치마크)",
], 0.45, y + 0.4, 9.1, 6.95 - (y + 0.4), size=11)

# ③ 오후 — Bandit·RL Part I
RLNOTE = ("튜토리얼 ③ From Heuristics to Guarantees: Bandit and RL Blueprint for Reliable Agentic-AI "
          "(Aadirupa Saha, Arun Verma, Djallel Bouneffouf). 슬라이드 미공개 → 프로젝트 페이지(rl-for-agentic-ai.github.io) 프로그램 기반 정리.")
s = content_slide(D1, RLNOTE)
header(s, "[오후] 에이전트의 결정을 밴딧으로 — 모델·도구 선택과 자기 개선", 0.25, 1.02, size=16)
meta(s, "튜토리얼 ③ From Heuristics to Guarantees (Part I) · Aadirupa Saha · 14:00 ~ · Grand Ballroom B2 – B3", 0.5, 1.4)
fb = [("잡음 섞인 피드백", "LLM 판정·사용자 반응이 일관되지 않음"), ("지연된 피드백", "성공 여부가 작업이 끝나야 드러남"),
      ("비싼 피드백", "평가 한 번에 API 비용·사람 시간이 듦")]
for i, (h, b) in enumerate(fb):
    box(s, 0.45 + i * 2.38, 1.75, 2.25, 0.72, [h, b], fill=LRED, line=RED, size=9.5, bold_first=True,
        first_color=RED, first_size=11)
arrow(s, 7.6, 2.11, 7.95, 2.11, color=GREEN)
box(s, 8.0, 1.75, 1.55, 0.72, ["휴리스틱 대신", "Bandit·RL 정식화"], fill=LGREEN, line=GREEN, size=10, bold_first=True,
    first_color=GREEN, first_size=10)
header(s, "핵심 주장 : 에이전트의 5대 과제는 같은 형식 구조(순차적 의사결정)를 공유", 0.25, 2.62, size=14)
bullets(s, ["모델 선택 · 자기 개선 · 적응/개인화 · 오케스트레이션 · 인간 피드백 정렬 → 각각 **명시적인 밴딧/RL 문제**로 쓰고, "
            "regret·샘플 복잡도·안전 탐색 같은 **이론적 보장**을 가져옴"], 0.45, 3.0, 9.1, 0.55, size=10.5)
table(s, [
    ["결정 문제", "Bandit · RL 정식화", "대표 시스템"],
    ["모델·도구 선택\n요청마다 어떤 LLM·도구로?",
     "문맥 밴딧 (품질–비용 트레이드오프)\n예산 제약 밴딧 (knapsack) · 듀얼링 밴딧 (쌍대 품질 판단)", "RouteLLM\nFrugalGPT"],
    ["자기 개선\n어떤 프롬프트·설정이 최선?",
     "Best-arm identification (프롬프트·설정 탐색)\nLLM 판정자 기반 label-free 듀얼링 밴딧 · 프롬프트 수정 = MDP", "OPRO · ProTeGi\nTRIPLE"],
], 0.45, 3.65, 9.1, [2.45, 5.0, 1.65], rowh=0.62, size=9.5, aligns=["l", "l", "ctr"])
header(s, "기초 개념 (Primer)", 0.25, 5.65, size=14)
bullets(s, ["다중 팔(multi-armed)·문맥(contextual)·듀얼링(dueling) 밴딧, MDP·POMDP",
            "평가 기준 : **regret**(최선 대비 누적 손실) · **샘플 복잡도**(필요한 시험 횟수) · **안전 탐색**"],
        0.45, 6.03, 9.1, 0.9, size=10.5)

# ④ 오후 — Bandit·RL Part II · 데모 · 패널
s = content_slide(D1, RLNOTE + " 패널 : Jean Kossaifi (NVIDIA), Branislav Kveton (Adobe Research), Bryan Kian Hsiang Low (NUS).")
header(s, "[오후] 개인화·다중 에이전트 조정·인간 피드백 정렬", 0.25, 1.02, size=16)
meta(s, "튜토리얼 ③ From Heuristics to Guarantees (Part II · 데모 · 패널) · Arun Verma, Djallel Bouneffouf · ~ 17:00 · Grand Ballroom B2 – B3", 0.5, 1.4)
table(s, [
    ["결정 문제", "Bandit · RL 정식화", "대표 시스템"],
    ["적응·개인화", "사용자·세션 특징 문맥 밴딧, 상대 선호 듀얼링 밴딧\n**Off-policy 평가** : 과거 상호작용으로 새 정책을 안전하게 사전 평가", "FSPO · T-POP"],
    ["오케스트레이션·\n다중 에이전트", "다음 도구·에이전트 선택 = 단계별 문맥 밴딧\n최종 보상만 있을 때 MDP·POMDP + 장기 credit assignment (MCTS/UCT, actor-critic)", "AFlow\nToolOrchestra"],
    ["인간 피드백 정렬", "Bradley–Terry 문맥 듀얼링 밴딧 (보수·제약·Nash 변형)\nKL 정규화 RLHF (PPO) · DPO · Nash 선호 게임", "InstructGPT\nDPO"],
], 0.45, 1.75, 9.1, [1.75, 5.85, 1.5], rowh=0.6, size=9.5, aligns=["ctr", "l", "ctr"])
header(s, "실습 데모 (Djallel Bouneffouf)", 0.25, 4.25, size=14)
demos = [("모델 라우팅", "문맥 밴딧으로 요청별 LLM 선택"), ("프롬프트 최적화", "best-arm identification"),
         ("선호 기반 정렬", "BTL 선호 하에서 RLHF·DPO")]
for i, (h, b) in enumerate(demos):
    x = 0.45 + i * 3.1
    box(s, x, 4.65, 2.75, 0.62, [h, b], fill=LBLUE, line=NAVY, size=9.5, bold_first=True, first_color=NAVY, first_size=11)
header(s, "열린 문제와 패널 : Principled vs. Heuristic Approaches to Agentic AI", 0.25, 5.42, size=14)
bullets(s, [
    "열린 문제 : **안전 탐색**, 긴 작업에서의 credit assignment, 대규모 개인화",
    "패널 쟁점 : 오늘 에이전트가 믿을 만하게 할 수 있는 일과 한계, **언제 혼자 행동하고 언제 사람 감독이 필요한지** 판단하는 법",
], 0.45, 5.8, 9.1, 1.1, size=10.5)

# =====================================================================
# 종합
s = content_slide("종합. 시사점 및 활용 방안", "12.07 기준. 12.08 이후 내용을 추가하면서 갱신.")
header(s, "12.07 공통 메시지", 0.25, 1.02)
box(s, 0.45, 1.45, 9.1, 0.7, ["숫자 하나·휴리스틱 하나를 그대로 믿지 말 것",
                              "순위든 답이든 결정이든, 근거의 강도·불확실성·이론적 보장을 함께 따져야 함"],
    fill=TEAL, size=11, color="FFFFFF", bold_first=True, first_size=14)
header(s, "연구 활용 방안 (검토)", 0.25, 2.35)
table(s, [
    ["12.07 발표 내용", "활용 방향"],
    ["강건성 분석 (DS·RS, 근거 강도)", "인지 성능 비교 시 시나리오 구성·집계 방식을 바꿔도 결론이 유지되는지 함께 보고"],
    ["에이전트 불확실성 (베이지안 융합·제어)", "인지 모델 불확실성으로 위험 구간 표시, 실차·HIL 재시험은 기대 이득이 클 때만"],
    ["모델·도구 선택 = 문맥 밴딧, best-arm 탐색", "제한된 HIL 시험 시간 안에서 우선 검증할 모델·설정·시나리오를 순차적으로 선택"],
    ["Off-policy 평가", "새 알고리즘을 적용하기 전에 기존 주행 로그로 성능을 사전 추정"],
], 0.45, 2.8, 9.1, [3.4, 5.7], rowh=0.55, size=10, aligns=["l", "l"])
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
