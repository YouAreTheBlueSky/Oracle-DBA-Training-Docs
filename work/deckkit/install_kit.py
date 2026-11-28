# -*- coding: utf-8 -*-
"""Oracle Database 19c Standard Edition 安裝教學（視覺風格參考第 1 章）。

輸出：deliver_install/Oracle_19c_SE_安裝教學.pptx
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "deckkit"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from base import ZH, MONO, add_runs, SLIDE_W, SLIDE_H

# ---------------------------------------------------------------- tokens
BG = "F1F5F9"
INK = "0F172A"
BODY = "475569"
MUTED = "94A3B8"
WHITE = "FFFFFF"
DARK = "0F172A"
TERM = "111827"
TERM_H = "1E293B"
LINE = "CBD5E1"
ACCENT = "C74634"
BLUE, TEAL, AMBER, VIOLET = "2563EB", "0D9488", "D97706", "7C3AED"
LEFT, RIGHT = 0.75, SLIDE_W - 0.75
CW = RIGHT - LEFT
BODY_TOP, BODY_BOT = 2.30, 8.55
FOOTER_Y = 8.70

TOTAL = 24


def rgb(h):
    return RGBColor.from_string(h)


def box(s, x, y, w, h, fill=None, line=None, radius=None):
    shp = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
                             Inches(x), Inches(y), Inches(w), Inches(h))
    if radius:
        try:
            shp.adjustments[0] = radius
        except Exception:
            pass
    if fill:
        shp.fill.solid()
        shp.fill.fore_color.rgb = rgb(fill)
    else:
        shp.fill.background()
    if line:
        shp.line.color.rgb = rgb(line)
        shp.line.width = Pt(1.25)
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False
    shp.text_frame.text = ""
    return shp


def text(s, x, y, w, h, t, size, color=INK, bold=False, font=ZH,
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line=1.30):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = Pt(size * line)
    add_runs(p, t, size, color, bold, font)
    return tb


def new_slide(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    box(s, 0, 0, SLIDE_W, SLIDE_H, fill=BG)
    return s


def chrome(s, badge, badge_color, title, subtitle, page):
    box(s, 0, 0, SLIDE_W, 0.10, fill=ACCENT)
    w = 0.55 + len(badge) * 0.13 * 1.35
    pill = box(s, LEFT, 0.34, w, 0.44, radius=0.45, fill=badge_color, line=badge_color)
    pill.fill.fore_color.rgb = rgb(badge_color)
    tf = pill.text_frame
    tf.word_wrap = False
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    add_runs(p, badge, 15.0, WHITE, True)
    text(s, LEFT, 0.92, CW, 0.64, title, 33.0, INK, True)
    if subtitle:
        text(s, LEFT, 1.58, CW, 0.40, subtitle, 16.5, BODY)
    box(s, LEFT, 2.08, CW, 0.025, fill=LINE)
    text(s, LEFT, FOOTER_Y, 11.0, 0.30,
         "Oracle Database 19c SE 安裝教學 ｜ 初級 DBA 訓練課程", 16.0, MUTED)
    text(s, RIGHT - 2.4, FOOTER_Y, 2.4, 0.30,
         "Slide %d / %d" % (page, TOTAL), 16.0, MUTED, align=PP_ALIGN.RIGHT)


# ---------------------------------------------------------------- wizard mock
def wizard(s, x, y, w, h, win_title, page_title, rows, picked=None,
           buttons=("Back", "Next", "Cancel"), note=None, mode="radio"):
    """畫一個「安裝精靈」畫面示意。

    mode="radio"：單選清單（每列可帶一行說明）
    mode="form" ：表單（左標籤、右輸入框）
    """
    box(s, x, y, w, h, fill=WHITE, radius=0.03, line="D5DBE3")
    box(s, x, y, w, 0.42, fill="E9EEF4")
    text(s, x + 0.16, y + 0.05, w - 0.4, 0.32, win_title, 13.5, "334155", True)
    inner_y = y + 0.58
    text(s, x + 0.22, inner_y, w - 0.44, 0.34, page_title, 15.0, INK, True)
    inner_y += 0.44
    has_hint = any(hint for _, hint in rows)
    row_h = 0.62 if (mode == "radio" and has_hint) else 0.44
    gap = 0.06
    for i, (label, hint) in enumerate(rows):
        ry = inner_y + i * (row_h + gap)
        if mode == "form":
            text(s, x + 0.24, ry + 0.11, w * 0.42, 0.30, label, 13.5, INK, True)
            vx = x + w * 0.44
            box(s, vx, ry + 0.02, w - (vx - x) - 0.28, row_h - 0.04,
                fill="F8FAFC", line="C7D0DA", radius=0.06)
            text(s, vx + 0.14, ry + 0.09, w - (vx - x) - 0.5, 0.30,
                 hint or "", 13.5, "0F172A")
            continue
        sel = (picked == i)
        box(s, x + 0.22, ry, w - 0.44, row_h,
            fill="EAF2FF" if sel else "FFFFFF",
            line=BLUE if sel else "DDE3EA", radius=0.06)
        box(s, x + 0.34, ry + (0.10 if has_hint else 0.13), 0.16, 0.16,
            radius=0.5, fill=BLUE if sel else WHITE, line=BLUE)
        text(s, x + 0.60, ry + 0.06, w - 1.0, 0.30, label, 13.5,
             INK if sel else BODY, sel)
        if hint:
            text(s, x + 0.60, ry + 0.32, w - 1.0, 0.26, hint, 11.0, MUTED)
    by = y + h - 0.54
    bx = x + w - 0.24
    for label in reversed(buttons):
        bw = 0.34 + len(label) * 0.14
        bx -= bw
        primary = (label in ("Next", "Finish", "Install", "OK"))
        b = box(s, bx, by, bw, 0.40, radius=0.10,
                fill=BLUE if primary else "F1F5F9", line=BLUE if primary else "C7D0DA")
        t = b.text_frame
        t.margin_left = t.margin_right = t.margin_top = t.margin_bottom = 0
        t.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = t.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        add_runs(p, label, 12.5, WHITE if primary else "334155", True)
        bx -= 0.10
    if note:
        text(s, x + 0.22, y + h - 0.44, w - 2.0, 0.30, note, 11.0, MUTED)


# ---------------------------------------------------------------- pages
def cover(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    box(s, 0, 0, SLIDE_W, SLIDE_H, fill=DARK)
    box(s, 0, 0, 0.30, SLIDE_H, fill=ACCENT)
    box(s, 1.12, 1.62, 3.30, 0.50, radius=0.30, fill=ACCENT)
    text(s, 1.12, 1.62, 3.30, 0.50, "INSTALL GUIDE", 17.0, WHITE, True,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 1.12, 2.38, 14.0, 1.05, "Oracle Database 19c", 52.0, WHITE, True, line=1.10)
    text(s, 1.12, 3.62, 14.0, 0.75, "Standard Edition 2 安裝與連線設定", 28.0, "38BDF8", True)
    box(s, 1.12, 4.92, 8.2, 0.035, fill="334155")
    text(s, 1.12, 5.22, 13.6, 1.10,
         "從 Software Only 安裝、DBCA 建 CDB＋PDB，到 TNS 設定與連線驗證："
         "每一步都附精靈畫面示意與常見錯誤。", 20.0, "CBD5E1", line=1.35)
    chips = ["1｜Software Only", "2｜DBCA 建庫", "3｜TNS 設定", "4｜連線驗證"]
    cw, gap = 3.31, 0.36
    for i, name in enumerate(chips):
        x = 1.12 + i * (cw + gap)
        box(s, x, 7.30, cw, 0.72, radius=0.16, fill=TERM_H)
        text(s, x + 0.1, 7.30, cw - 0.2, 0.72, name, 16.0, WHITE, True,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    simple_note(s, "本教材以 Oracle Database 19c（19.3 之後）Linux x86-64 版本為例，"
                   "Standard Edition 2 授權上限為 2 socket／16 執行緒。")


def simple_note(s, t):
    s.notes_slide.notes_text_frame.text = t


def agenda(prs, page):
    s = new_slide(prs)
    chrome(s, "課程地圖", ACCENT, "四段流程與時間配置",
           "安裝不是一路按 Next，每個畫面都在決定後面能不能順利連上。", page)
    rows = [
        ("01  前置檢查與軟體安裝", "OS 套件、核心參數、oracle 帳號、Software Only 安裝 8 個畫面", "P3–P11"),
        ("02  DBCA 建立 CDB ＋ 1 個 PDB", "Advanced 模式、識別碼、記憶體、字元集、SYS 密碼、建立中與完成", "P12–P19"),
        ("03  TNS 與監聽設定", "listener.ora、tnsnames.ora、sqlnet.ora、動態註冊與 PDB 服務", "P20–P22"),
        ("04  連線驗證與疑難排解", "tnsping、sqlplus 本機／遠端、PDB 切換、常見錯誤對照", "P23–P24"),
    ]
    y = BODY_TOP
    colors = [BLUE, TEAL, AMBER, VIOLET]
    for i, (name, desc, pg) in enumerate(rows):
        h = 1.28
        box(s, LEFT, y, CW, h, fill=WHITE, radius=0.10)
        box(s, LEFT, y, 0.15, h, fill=colors[i])
        text(s, LEFT + 0.30, y + 0.16, 7.6, 0.36, name, 20.0, INK, True)
        text(s, LEFT + 0.30, y + 0.58, 12.4, 0.34, desc, 15.0, BODY)
        text(s, RIGHT - 1.7, y + 0.16, 1.5, 0.32, pg, 14.0, MUTED, align=PP_ALIGN.RIGHT)
        y += h + 0.20


def bullets_page(prs, page, badge, color, title, subtitle, bullets, note=None):
    s = new_slide(prs)
    chrome(s, badge, color, title, subtitle, page)
    y = BODY_TOP
    n = len(bullets)
    gap = 0.14
    h = (BODY_BOT - BODY_TOP - 0.80 - gap * (n - 1)) / max(n, 1)
    for i, (lead, desc) in enumerate(bullets):
        box(s, LEFT, y, CW, h, fill=WHITE, radius=0.08)
        box(s, LEFT, y, 0.13, h, fill=color)
        text(s, LEFT + 0.26, y, 5.4, h, lead, 17.0, INK, True,
             anchor=MSO_ANCHOR.MIDDLE)
        text(s, LEFT + 5.9, y, CW - 6.2, h, desc, 14.5, BODY, line=1.24,
             anchor=MSO_ANCHOR.MIDDLE)
        y += h + gap
    if note:
        box(s, LEFT, BODY_BOT - 0.62, CW, 0.62, radius=0.06, fill="FFF7E6", line="F0C36B")
        text(s, LEFT + 0.26, BODY_BOT - 0.54, CW - 0.5, 0.46, note, 13.5, "8A5A00")


def step_page(prs, page, badge, color, title, subtitle, rows, picked,
              steps, note=None, win_title="Oracle Universal Installer",
              buttons=("Back", "Next", "Cancel"), wizard_title=None,
              mode="radio"):
    s = new_slide(prs)
    chrome(s, badge, color, title, subtitle, page)
    lw = 5.5
    y = BODY_TOP
    for i, (lead, desc) in enumerate(steps):
        text(s, LEFT, y, 0.5, 0.36, str(i + 1) + ".", 17.0, color, True)
        text(s, LEFT + 0.42, y, lw - 0.42, 0.34, lead, 17.0, INK, True)
        text(s, LEFT + 0.42, y + 0.34, lw - 0.42, 0.62, desc, 14.0, BODY, line=1.24)
        y += 1.02
    if note:
        box(s, LEFT, BODY_BOT - 0.86, lw, 0.86, radius=0.06, fill="FFF7E6", line="F0C36B")
        text(s, LEFT + 0.20, BODY_BOT - 0.78, lw - 0.4, 0.70, note, 12.5, "8A5A00", line=1.20)
    wx = LEFT + lw + 0.30
    ww = RIGHT - wx
    has_hint = any(h for _, h in rows)
    row_h = 0.62 if (mode == "radio" and has_hint) else 0.44
    wh = BODY_BOT - BODY_TOP
    wizard(s, wx, BODY_TOP, ww, wh, win_title, wizard_title or title, rows, picked,
           buttons=buttons, mode=mode,
           note="畫面示意（可在 PowerPoint 直接貼上實際截圖）")


def concept_page(prs, page, badge, color, title, subtitle, cards, note=None):
    s = new_slide(prs)
    chrome(s, badge, color, title, subtitle, page)
    n = len(cards)
    top = BODY_TOP
    h = (BODY_BOT - top - 0.13 * (n - 1)) / n
    for i, (lead, desc) in enumerate(cards):
        box(s, LEFT, top + i * (h + 0.13), 10.3, h, fill=WHITE, radius=0.10)
        box(s, LEFT, top + i * (h + 0.13), 0.15, h, fill=color)
        tb = s.shapes.add_textbox(Inches(LEFT + 0.26), Inches(top + i * (h + 0.13)),
                                  Inches(9.8), Inches(h))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p1 = tf.paragraphs[0]
        p1.line_spacing = Pt(17.5 * 1.20)
        add_runs(p1, lead, 17.5, INK, True)
        p2 = tf.add_paragraph()
        p2.line_spacing = Pt(14.0 * 1.24)
        p2.space_before = Pt(4)
        add_runs(p2, desc, 14.0, BODY)
    if note:
        box(s, 11.25, top, RIGHT - 11.25, BODY_BOT - top, radius=0.06, fill=DARK)
        box(s, 11.25, top, RIGHT - 11.25, 0.08, fill=color)
        text(s, 11.5, top + 0.30, RIGHT - 11.75, 0.36, "重點提醒", 17.0, WHITE, True)
        text(s, 11.5, top + 0.80, RIGHT - 11.75 - 0.35, BODY_BOT - top - 1.1, note, 14.0, "CBD5E1", line=1.30)


def code_page(prs, page, badge, color, title, subtitle, lines, note_title,
              note_body):
    s = new_slide(prs)
    chrome(s, badge, color, title, subtitle, page)
    w, h = 9.55, BODY_BOT - BODY_TOP
    box(s, LEFT, BODY_TOP, w, h, fill=TERM, radius=0.045)
    box(s, LEFT, BODY_TOP, w, 0.44, fill=TERM_H)
    for i, c in enumerate(("FF5F57", "FEBC2E", "28C840")):
        box(s, LEFT + 0.22 + i * 0.17, BODY_TOP + 0.16, 0.11, 0.11, radius=0.5, fill=c)
    text(s, LEFT + 0.9, BODY_TOP + 0.05, 8.0, 0.34, "$ 以 oracle 身分執行", 17.0, "E2E8F0", True)
    tb = s.shapes.add_textbox(Inches(LEFT + 0.20), Inches(BODY_TOP + 0.62),
                              Inches(w - 0.4), Inches(h - 0.78))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.line_spacing = Pt(20 * 1.05)
        add_runs(p, ln, 20.0, "E2E8F0", False, MONO)
    box(s, 10.55, BODY_TOP, RIGHT - 10.55, h, radius=0.06, fill=DARK)
    box(s, 10.55, BODY_TOP, RIGHT - 10.55, 0.08, fill=color)
    text(s, 10.8, BODY_TOP + 0.30, RIGHT - 10.8, 0.36, note_title, 17.0, WHITE, True)
    text(s, 10.8, BODY_TOP + 0.80, RIGHT - 10.8 - 0.35, h - 1.1, note_body, 14.0, "CBD5E1", line=1.28)


def table_page(prs, page, badge, color, title, subtitle, header, rows, widths):
    s = new_slide(prs)
    chrome(s, badge, color, title, subtitle, page)
    nrow = len(rows) + 1
    top = BODY_TOP + 0.05
    avail = BODY_BOT - top
    row_h = min(0.72, avail / nrow)
    used = row_h * nrow
    top = top + max(0.0, (avail - used) / 2.0)
    frame = s.shapes.add_table(nrow, len(header), Inches(LEFT), Inches(top),
                               Inches(sum(widths)), Inches(row_h * nrow))
    tbl = frame.table
    for j, wv in enumerate(widths):
        tbl.columns[j].width = Inches(wv)
    for i in range(nrow):
        tbl.rows[i].height = Inches(row_h)
    for j, htxt in enumerate(header):
        c = tbl.cell(0, j)
        c.fill.solid()
        c.fill.fore_color.rgb = rgb(color)
        tf = c.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.14)
        tf.margin_top = tf.margin_bottom = Inches(0.04)
        p = tf.paragraphs[0]
        add_runs(p, htxt, 15.5, WHITE, True)
    for i, row in enumerate(rows, start=1):
        for j, val in enumerate(row):
            c = tbl.cell(i, j)
            c.fill.solid()
            c.fill.fore_color.rgb = rgb(WHITE if i % 2 else "F8FAFC")
            tf = c.text_frame
            tf.word_wrap = True
            tf.margin_left = tf.margin_right = Inches(0.14)
            tf.margin_top = tf.margin_bottom = Inches(0.04)
            p = tf.paragraphs[0]
            add_runs(p, str(val), 14.0, INK if j == 0 else BODY, j == 0)
