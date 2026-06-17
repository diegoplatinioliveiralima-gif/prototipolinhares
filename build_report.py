#!/usr/bin/env python3
"""
Relatório Executivo - Matriz de Requisitos | Grupo Linhares
PDF para Diretoria com logo Solfy + ilustrações
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib.colors import HexColor, white, black, Color
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY, TA_RIGHT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
    KeepTogether, HRFlowable, Flowable
)
from reportlab.pdfgen import canvas
from reportlab.graphics import renderPDF
from reportlab.graphics.shapes import (
    Drawing, Rect, Circle, String, Line, Polygon, Group
)
from svglib.svglib import svg2rlg
import os, math

# ── Colors ──
NAVY = HexColor('#010030')
RED = HexColor('#E31B23')
BLUE = HexColor('#2563eb')
GREEN = HexColor('#16a34a')
PURPLE = HexColor('#7c3aed')
YELLOW = HexColor('#ca8a04')
GRAY = HexColor('#64748b')
LIGHT_GRAY = HexColor('#f1f5f9')
BORDER_GRAY = HexColor('#e2e8f0')
BG_FAINT = HexColor('#f8fafc')
WHITE = white
ORANGE_BG = HexColor('#fff7ed')
GREEN_BG = HexColor('#f0fdf4')
GRAY_BG = HexColor('#fafafa')

W, H = A4
LOGO_PATH = 'solfy-logo.svg'

# ── Styles ──
styles = {}
styles['cover_title'] = ParagraphStyle('cover_title', fontName='Helvetica-Bold', fontSize=28, leading=34, textColor=NAVY, alignment=TA_LEFT)
styles['cover_sub'] = ParagraphStyle('cover_sub', fontName='Helvetica', fontSize=14, leading=20, textColor=GRAY, alignment=TA_LEFT)
styles['h1'] = ParagraphStyle('h1', fontName='Helvetica-Bold', fontSize=18, leading=24, textColor=NAVY, spaceBefore=24, spaceAfter=12)
styles['h2'] = ParagraphStyle('h2', fontName='Helvetica-Bold', fontSize=14, leading=18, textColor=NAVY, spaceBefore=18, spaceAfter=8)
styles['h3'] = ParagraphStyle('h3', fontName='Helvetica-Bold', fontSize=11, leading=15, textColor=NAVY, spaceBefore=12, spaceAfter=6)
styles['body'] = ParagraphStyle('body', fontName='Helvetica', fontSize=10, leading=15, textColor=NAVY, alignment=TA_JUSTIFY, spaceAfter=6)
styles['body_bold'] = ParagraphStyle('body_bold', fontName='Helvetica-Bold', fontSize=10, leading=15, textColor=NAVY, spaceAfter=6)
styles['bullet'] = ParagraphStyle('bullet', fontName='Helvetica', fontSize=10, leading=14, textColor=NAVY, leftIndent=18, bulletIndent=6, spaceAfter=3)
styles['small'] = ParagraphStyle('small', fontName='Helvetica', fontSize=9, leading=12, textColor=GRAY, spaceAfter=4)
styles['caption'] = ParagraphStyle('caption', fontName='Helvetica-Oblique', fontSize=9, leading=12, textColor=GRAY, alignment=TA_CENTER, spaceBefore=6, spaceAfter=12)
styles['toc_item'] = ParagraphStyle('toc_item', fontName='Helvetica', fontSize=11, leading=18, textColor=NAVY, leftIndent=12)
styles['note'] = ParagraphStyle('note', fontName='Helvetica', fontSize=9, leading=13, textColor=HexColor('#475569'), leftIndent=12, borderPadding=8, spaceAfter=8)


# ═══════════════════════════════════════════
# CUSTOM FLOWABLES — ILLUSTRATIONS
# ═══════════════════════════════════════════

class TimelineFlowable(Flowable):
    """Esteira de faturamento: 10 steps with dots, labels and phase bars."""
    def __init__(self, width=495, height=120):
        Flowable.__init__(self)
        self.width = width
        self.height = height

    def draw(self):
        c = self.canv
        w, h = self.width, self.height

        steps = [
            ('Captura de\ndocumentos', 'OCR'),
            ('Cadastro\nautomático', 'Linx'),
            ('Meios de\nrecebimento', ''),
            ('Proposta\ncomercial', ''),
            ('Aprovação\ngerencial', ''),
            ('Faturamento', 'NF-e'),
            ('Estoque /\ntrânsito', ''),
            ('Pagamento\nCNH/CDC', ''),
            ('Emplacamento', ''),
            ('Finalização', ''),
        ]

        n = len(steps)
        pad_x = 30
        track_y = h - 55
        usable = w - 2 * pad_x
        gap = usable / (n - 1)

        # Track line
        c.setStrokeColor(BORDER_GRAY)
        c.setLineWidth(2)
        c.line(pad_x, track_y, w - pad_x, track_y)

        # Phase bars — tight below the track
        phases = [
            ('Processo Comercial', 0, 4, RED),
            ('Faturamento', 5, 5, HexColor('#ca8a04')),
            ('Logística e Entrega', 6, 8, BLUE),
            ('Finalização', 9, 9, GREEN),
        ]
        bar_y = track_y - 38  # close to the dots
        bar_h = 18
        for label, start, end, color in phases:
            x0 = pad_x + start * gap - gap * 0.42
            x1 = pad_x + end * gap + gap * 0.42
            bw = x1 - x0
            # ensure minimum width for single-step bars
            min_w = c.stringWidth(label, 'Helvetica-Bold', 7) + 16
            if bw < min_w:
                center = (x0 + x1) / 2
                x0 = center - min_w / 2
                bw = min_w
            c.setFillColor(color)
            c.roundRect(x0, bar_y, bw, bar_h, 4, fill=True, stroke=False)
            c.setFillColor(WHITE)
            c.setFont('Helvetica-Bold', 7)
            c.drawCentredString(x0 + bw / 2, bar_y + 5.5, label)

        # Steps
        for i, (label, sub) in enumerate(steps):
            cx = pad_x + i * gap

            # Dot
            is_main = (i == 5)  # Faturamento
            r = 7 if is_main else 5
            dot_color = RED if is_main else NAVY
            c.setFillColor(dot_color)
            c.circle(cx, track_y, r, fill=True, stroke=False)

            # Outer glow for main
            if is_main:
                c.setFillColor(Color(RED.red, RED.green, RED.blue, alpha=0.15))
                c.circle(cx, track_y, 12, fill=True, stroke=False)
                c.setFillColor(RED)
                c.circle(cx, track_y, 7, fill=True, stroke=False)

            # White dot center
            c.setFillColor(WHITE)
            c.circle(cx, track_y, 2, fill=True, stroke=False)

            # Label above
            c.setFillColor(NAVY)
            c.setFont('Helvetica-Bold' if is_main else 'Helvetica', 7)
            lines = label.split('\n')
            for j, line in enumerate(lines):
                ly = track_y + 18 + (len(lines) - 1 - j) * 9
                c.drawCentredString(cx, ly, line)

            # Sub below
            if sub:
                c.setFillColor(GRAY)
                c.setFont('Helvetica', 6)
                c.drawCentredString(cx, track_y - 16, sub)


class ArchitectureFlowable(Flowable):
    """Diagrama de arquitetura: Interface Única ↔ ERP/Workflows + Integrações."""
    def __init__(self, width=495, height=280):
        Flowable.__init__(self)
        self.width = width
        self.height = height

    def draw(self):
        c = self.canv
        w, h = self.width, self.height

        # ── Main row: Interface Única | Arrows | ERP + Workflows ──
        # Interface Única box
        iu_x, iu_y, iu_w, iu_h = 20, h - 170, 180, 155
        c.setFillColor(BG_FAINT)
        c.setStrokeColor(BORDER_GRAY)
        c.setLineWidth(0.5)
        c.roundRect(iu_x, iu_y, iu_w, iu_h, 6, fill=True, stroke=True)
        # Red left accent
        c.setFillColor(RED)
        c.rect(iu_x, iu_y + 4, 3, iu_h - 8, fill=True, stroke=False)

        # Title
        c.setFillColor(NAVY)
        c.setFont('Helvetica-Bold', 12)
        c.drawString(iu_x + 14, iu_y + iu_h - 22, 'Interface Única')
        c.setFont('Helvetica', 8)
        c.setFillColor(GRAY)
        c.drawString(iu_x + 14, iu_y + iu_h - 34, 'Ponto de trabalho de vendas')

        # Sub-items
        items_iu = ['Captura de documentos (OCR)', 'Cadastro do lead / cliente', 'Visão de estoque',
                     'Geração da proposta', 'Aprovação gerencial', 'Acompanhamento de pedidos',
                     'Meios de recebimento']
        c.setFont('Helvetica', 7)
        c.setFillColor(NAVY)
        for idx, item in enumerate(items_iu):
            iy = iu_y + iu_h - 50 - idx * 13
            c.setFillColor(RED)
            c.circle(iu_x + 18, iy + 2.5, 1.5, fill=True, stroke=False)
            c.setFillColor(NAVY)
            c.drawString(iu_x + 24, iy, item)

        # ── Arrows ──
        arrow_x = iu_x + iu_w + 10
        arrow_mid_y = iu_y + iu_h / 2
        arrow_w = 50

        # Right arrow
        c.setStrokeColor(NAVY)
        c.setLineWidth(1.2)
        c.line(arrow_x, arrow_mid_y + 8, arrow_x + arrow_w - 8, arrow_mid_y + 8)
        # Arrow head
        c.setFillColor(NAVY)
        p = c.beginPath()
        p.moveTo(arrow_x + arrow_w - 8, arrow_mid_y + 12)
        p.lineTo(arrow_x + arrow_w, arrow_mid_y + 8)
        p.lineTo(arrow_x + arrow_w - 8, arrow_mid_y + 4)
        p.close()
        c.drawPath(p, fill=True, stroke=False)

        # Left arrow
        c.line(arrow_x + arrow_w, arrow_mid_y - 8, arrow_x + 8, arrow_mid_y - 8)
        p = c.beginPath()
        p.moveTo(arrow_x + 8, arrow_mid_y - 4)
        p.lineTo(arrow_x, arrow_mid_y - 8)
        p.lineTo(arrow_x + 8, arrow_mid_y - 12)
        p.close()
        c.drawPath(p, fill=True, stroke=False)

        # API label
        c.setFont('Helvetica-Bold', 7)
        c.setFillColor(RED)
        c.drawCentredString(arrow_x + arrow_w / 2, arrow_mid_y + 18, 'API REST')

        # ── ERP box ──
        erp_x = arrow_x + arrow_w + 10
        erp_w = w - erp_x - 20
        erp_h = 70
        erp_y = iu_y + iu_h - erp_h

        c.setFillColor(BG_FAINT)
        c.setStrokeColor(BORDER_GRAY)
        c.roundRect(erp_x, erp_y, erp_w, erp_h, 6, fill=True, stroke=True)
        c.setFillColor(RED)
        c.rect(erp_x, erp_y + 4, 3, erp_h - 8, fill=True, stroke=False)

        c.setFillColor(NAVY)
        c.setFont('Helvetica-Bold', 11)
        c.drawString(erp_x + 14, erp_y + erp_h - 20, 'ERP (LINX)')
        c.setFont('Helvetica', 7)
        erp_items = ['Cadastro automático', 'Emissão de NF', 'Controle de estoque', 'Financeiro']
        for idx, item in enumerate(erp_items):
            c.setFillColor(RED)
            c.circle(erp_x + 18, erp_y + erp_h - 36 - idx * 11 + 2.5, 1.5, fill=True, stroke=False)
            c.setFillColor(NAVY)
            c.drawString(erp_x + 24, erp_y + erp_h - 36 - idx * 11, item)

        # ── Workflows box ──
        wf_y = erp_y - erp_h - 12
        c.setFillColor(BG_FAINT)
        c.setStrokeColor(BORDER_GRAY)
        c.roundRect(erp_x, wf_y, erp_w, erp_h, 6, fill=True, stroke=True)
        c.setFillColor(RED)
        c.rect(erp_x, wf_y + 4, 3, erp_h - 8, fill=True, stroke=False)

        c.setFillColor(NAVY)
        c.setFont('Helvetica-Bold', 11)
        c.drawString(erp_x + 14, wf_y + erp_h - 20, 'Workflows (HOLMES)')
        c.setFont('Helvetica', 7)
        wf_items = ['Aprovações gerenciais', 'Pedido de pagamento', 'Emplacamento', 'Finalização']
        for idx, item in enumerate(wf_items):
            c.setFillColor(RED)
            c.circle(erp_x + 18, wf_y + erp_h - 36 - idx * 11 + 2.5, 1.5, fill=True, stroke=False)
            c.setFillColor(NAVY)
            c.drawString(erp_x + 24, wf_y + erp_h - 36 - idx * 11, item)

        # ── Integrações bar ──
        int_y = 10
        int_h = 58
        int_w = w - 40

        c.setFillColor(BG_FAINT)
        c.setStrokeColor(BORDER_GRAY)
        c.roundRect(20, int_y, int_w, int_h, 6, fill=True, stroke=True)

        c.setFillColor(NAVY)
        c.setFont('Helvetica-Bold', 9)
        c.drawString(32, int_y + int_h - 15, 'Integrações')

        integrations = [
            ('FANDI', 'Financiamentos', RED),
            ('Usados', 'Avaliação', YELLOW),
            ('IHS', 'Consórcio', GREEN),
            ('SIGMA', 'CRM Consórcio', BLUE),
            ('Rastreamento', 'Logística', PURPLE),
        ]
        card_w = 80
        card_h = 32
        start_x = 36
        card_gap = (int_w - 40 - len(integrations) * card_w) / (len(integrations) - 1) if len(integrations) > 1 else 0

        for idx, (name, desc, color) in enumerate(integrations):
            cx = start_x + idx * (card_w + card_gap)
            cy = int_y + 6

            c.setFillColor(WHITE)
            c.setStrokeColor(BORDER_GRAY)
            c.roundRect(cx, cy, card_w, card_h, 4, fill=True, stroke=True)
            # Left accent
            c.setFillColor(color)
            c.rect(cx, cy + 3, 2.5, card_h - 6, fill=True, stroke=False)

            c.setFont('Helvetica-Bold', 8)
            c.setFillColor(NAVY)
            c.drawString(cx + 8, cy + card_h - 12, name)
            c.setFont('Helvetica', 6.5)
            c.setFillColor(GRAY)
            c.drawString(cx + 8, cy + 5, desc)


class QuadrantFlowable(Flowable):
    """Quadrante mágico: 4 quadrants with system bubbles."""
    def __init__(self, width=495, height=340):
        Flowable.__init__(self)
        self.width = width
        self.height = height

    def draw(self):
        c = self.canv
        w, h = self.width, self.height

        legend_space = 30  # room for legend below
        pad = 30
        qw = (w - 2 * pad - 10) / 2
        qh = (h - legend_space - 10) / 2  # quadrants fill available space

        # Quadrant backgrounds — top edge at h, bottom edge at legend_space
        top = h
        quads = [
            (pad, top - qh, qw, qh, GRAY_BG, 'INTERFACE ÚNICA', NAVY),
            (pad + qw + 10, top - qh, qw, qh, GREEN_BG, 'ERP', NAVY),
            (pad, top - 2 * qh - 10, qw, qh, ORANGE_BG, 'INTEGRAÇÕES', NAVY),
            (pad + qw + 10, top - 2 * qh - 10, qw, qh, GRAY_BG, 'WORKFLOWS', NAVY),
        ]

        for qx, qy, qwi, qhi, bg, label, lc in quads:
            c.setFillColor(bg)
            c.setStrokeColor(BORDER_GRAY)
            c.setLineWidth(0.5)
            c.roundRect(qx, qy, qwi, qhi, 4, fill=True, stroke=True)

            # Label badge
            c.setFillColor(NAVY)
            tw = c.stringWidth(label, 'Helvetica-Bold', 8) + 12
            c.roundRect(qx + 6, qy + qhi - 22, tw, 16, 3, fill=True, stroke=False)
            c.setFillColor(WHITE)
            c.setFont('Helvetica-Bold', 8)
            c.drawString(qx + 12, qy + qhi - 16, label)

        # Dashed dividers
        c.setStrokeColor(HexColor('#dddddd'))
        c.setLineWidth(0.5)
        c.setDash(4, 4)
        mid_x = pad + qw + 5
        mid_y = top - qh - 5
        c.line(mid_x, top, mid_x, top - 2 * qh - 10)
        c.line(pad, mid_y, w - pad, mid_y)
        c.setDash()

        # Systems as bubbles
        def bubble(cx, cy, r, color, label, opacity=0.85):
            # Outer glow
            c.setFillColor(Color(color.red, color.green, color.blue, alpha=0.12))
            c.circle(cx, cy, r + 8, fill=True, stroke=False)
            # Main circle
            c.setFillColor(Color(color.red, color.green, color.blue, alpha=opacity))
            c.circle(cx, cy, r, fill=True, stroke=False)
            # Label
            c.setFillColor(WHITE)
            fs = 7 if len(label) <= 7 else 6
            c.setFont('Helvetica-Bold', fs)
            c.drawCentredString(cx, cy - 2.5, label)

        # Q1: Interface Única (top-left)
        q1x, q1y = pad, top - qh
        bubble(q1x + qw * 0.3, q1y + qh * 0.65, 16, GRAY, 'SYONET')
        bubble(q1x + qw * 0.7, q1y + qh * 0.4, 14, GRAY, 'PITOM')
        bubble(q1x + qw * 0.45, q1y + qh * 0.25, 15, GRAY, 'BÚSSOLA')
        bubble(q1x + qw * 0.85, q1y + qh * 0.7, 12, GRAY, 'SIGMA')

        # Q2: ERP (top-right)
        q2x = pad + qw + 10
        bubble(q2x + qw * 0.5, q1y + qh * 0.45, 22, GREEN, 'LINX')

        # Q3: Integrações (bottom-left)
        q3y = top - 2 * qh - 10
        bubble(q1x + qw * 0.3, q3y + qh * 0.5, 16, YELLOW, 'FANDI')
        bubble(q1x + qw * 0.7, q3y + qh * 0.45, 14, GREEN, 'IHS')

        # Q4: Workflows (bottom-right)
        bubble(q2x + qw * 0.5, q3y + qh * 0.5, 16, YELLOW, 'HOLMES')

        # Legend — below the quadrants
        legend_y = 6
        legends = [
            (GREEN, 'Protagonista'),
            (YELLOW, 'Relevante'),
            (GRAY, 'A analisar / Eliminar'),
        ]
        lx = w / 2 - 120
        for color, label in legends:
            c.setFillColor(color)
            c.circle(lx, legend_y + 5, 5, fill=True, stroke=False)
            c.setFillColor(NAVY)
            c.setFont('Helvetica', 8)
            c.drawString(lx + 10, legend_y + 1, label)
            lx += 100


class AdherenceBarFlowable(Flowable):
    """Horizontal bar chart of adherence scores."""
    def __init__(self, width=495, height=140):
        Flowable.__init__(self)
        self.width = width
        self.height = height

    def draw(self):
        c = self.canv
        w, h = self.width, self.height

        systems = [
            ('BÚSSOLA', 48, YELLOW),
            ('SYONET', 21, RED),
            ('SIGMA', 10, RED),
            ('PITOM', 10, RED),
        ]

        bar_h = 22
        gap = 10
        max_bar = w - 140
        start_y = h - 10

        for i, (name, pct, color) in enumerate(systems):
            by = start_y - i * (bar_h + gap)

            # Label
            c.setFont('Helvetica-Bold', 10)
            c.setFillColor(NAVY)
            c.drawString(10, by - 15, name)

            # Background bar
            bx = 90
            c.setFillColor(LIGHT_GRAY)
            c.roundRect(bx, by - 20, max_bar, bar_h, 4, fill=True, stroke=False)

            # Filled bar
            fill_w = max_bar * pct / 100
            c.setFillColor(color)
            c.roundRect(bx, by - 20, max(fill_w, 8), bar_h, 4, fill=True, stroke=False)

            # Percentage
            c.setFillColor(WHITE if fill_w > 30 else NAVY)
            c.setFont('Helvetica-Bold', 10)
            text_x = bx + fill_w - 28 if fill_w > 40 else bx + fill_w + 8
            if fill_w <= 40:
                c.setFillColor(NAVY)
            c.drawString(text_x, by - 15, f'{pct}%')


class RoadmapTimelineFlowable(Flowable):
    """Visual timeline of 4 releases across 24 weeks."""
    def __init__(self, width=495, height=120):
        Flowable.__init__(self)
        self.width = width
        self.height = height

    def draw(self):
        c = self.canv
        w, h = self.width, self.height

        releases = [
            ('R1 — MVP', 'Sem 1–6', RED, 1, 6),
            ('R2 — Pipeline', 'Sem 7–12', BLUE, 7, 12),
            ('R3 — Integrações', 'Sem 13–18', PURPLE, 13, 18),
            ('R4 — Escala', 'Sem 19–24', GREEN, 19, 24),
        ]

        pad = 20
        track_w = w - 2 * pad
        track_y = h - 40
        bar_h = 30

        # Main track
        c.setFillColor(LIGHT_GRAY)
        c.roundRect(pad, track_y - bar_h, track_w, bar_h, 6, fill=True, stroke=False)

        total_weeks = 24
        for name, period, color, ws, we in releases:
            x0 = pad + (ws - 1) / total_weeks * track_w
            x1 = pad + we / total_weeks * track_w
            bw = x1 - x0

            c.setFillColor(color)
            c.roundRect(x0, track_y - bar_h, bw, bar_h, 6, fill=True, stroke=False)

            c.setFillColor(WHITE)
            c.setFont('Helvetica-Bold', 8)
            c.drawCentredString(x0 + bw / 2, track_y - bar_h + 17, name)
            c.setFont('Helvetica', 7)
            c.drawCentredString(x0 + bw / 2, track_y - bar_h + 6, period)

        # Week markers
        c.setFont('Helvetica', 6)
        c.setFillColor(GRAY)
        for wk in [1, 6, 12, 18, 24]:
            x = pad + (wk - 0.5) / total_weeks * track_w
            c.drawCentredString(x, track_y - bar_h - 12, f'Sem {wk}')

        # Sprint dots below
        c.setFont('Helvetica', 6)
        dot_y = track_y - bar_h - 30
        for s in range(1, 13):
            sx = pad + (s - 0.5) * 2 / total_weeks * track_w
            color = releases[min(3, (s - 1) // 3)][3 - 1]
            # Determine release color
            if s <= 3: clr = RED
            elif s <= 6: clr = BLUE
            elif s <= 9: clr = PURPLE
            else: clr = GREEN

            c.setFillColor(clr)
            c.circle(sx, dot_y, 4, fill=True, stroke=False)
            c.setFillColor(WHITE)
            c.setFont('Helvetica-Bold', 5)
            c.drawCentredString(sx, dot_y - 1.5, str(s))

        c.setFillColor(GRAY)
        c.setFont('Helvetica', 7)
        c.drawCentredString(w / 2, dot_y - 14, '12 sprints quinzenais')


# ═══════════════════════════════════════════
# PAGE CALLBACKS
# ═══════════════════════════════════════════

def draw_logo_header(canvas_obj, doc):
    canvas_obj.saveState()
    canvas_obj.setStrokeColor(BORDER_GRAY)
    canvas_obj.setLineWidth(0.5)
    canvas_obj.line(40, H - 42, W - 40, H - 42)

    try:
        drawing = svg2rlg(LOGO_PATH)
        if drawing:
            scale = 16 / drawing.height
            drawing.width *= scale
            drawing.height *= scale
            drawing.scale(scale, scale)
            renderPDF.draw(drawing, canvas_obj, 40, H - 38)
    except:
        canvas_obj.setFont('Helvetica-Bold', 9)
        canvas_obj.setFillColor(NAVY)
        canvas_obj.drawString(40, H - 36, 'Solfy')

    canvas_obj.setFont('Helvetica', 7)
    canvas_obj.setFillColor(GRAY)
    canvas_obj.drawRightString(W - 40, H - 36, 'Matriz de Requisitos | Grupo Linhares')

    canvas_obj.setStrokeColor(BORDER_GRAY)
    canvas_obj.line(40, 36, W - 40, 36)
    canvas_obj.setFont('Helvetica', 7)
    canvas_obj.setFillColor(GRAY)
    canvas_obj.drawString(40, 24, 'Solfy  ·  Confidencial')
    canvas_obj.drawRightString(W - 40, 24, f'Página {doc.page}')
    canvas_obj.restoreState()


def draw_cover(canvas_obj, doc):
    canvas_obj.saveState()
    canvas_obj.setFillColor(RED)
    canvas_obj.rect(0, H - 8, W, 8, fill=True, stroke=False)

    try:
        drawing = svg2rlg(LOGO_PATH)
        if drawing:
            scale = 32 / drawing.height
            drawing.width *= scale
            drawing.height *= scale
            drawing.scale(scale, scale)
            renderPDF.draw(drawing, canvas_obj, 50, H - 80)
    except:
        canvas_obj.setFont('Helvetica-Bold', 18)
        canvas_obj.setFillColor(NAVY)
        canvas_obj.drawString(50, H - 70, 'Solfy')

    canvas_obj.setFillColor(NAVY)
    canvas_obj.rect(0, 0, W, 50, fill=True, stroke=False)
    canvas_obj.setFont('Helvetica', 9)
    canvas_obj.setFillColor(WHITE)
    canvas_obj.drawString(50, 22, 'solfy.tech  |  Tecnologia para concessionárias')
    canvas_obj.drawRightString(W - 50, 22, 'Junho 2026')
    canvas_obj.restoreState()


def hr():
    return HRFlowable(width='100%', thickness=0.5, color=BORDER_GRAY, spaceAfter=12, spaceBefore=6)


def stat_card(num, label, color=RED):
    s_num = ParagraphStyle('sn', fontName='Helvetica-Bold', fontSize=20, leading=24, textColor=color, alignment=TA_CENTER)
    s_lbl = ParagraphStyle('sl', fontName='Helvetica', fontSize=8, leading=11, textColor=GRAY, alignment=TA_CENTER)
    t = Table([[Paragraph(str(num), s_num)], [Paragraph(label, s_lbl)]], colWidths=[105], rowHeights=[28, 16])
    t.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('BOX', (0, 0), (-1, -1), 0.5, BORDER_GRAY),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    return t


# ═══════════════════════════════════════════
# BUILD REPORT
# ═══════════════════════════════════════════

def build_report():
    outpath = 'relatorio-matriz-requisitos-grupo-linhares.pdf'
    doc = SimpleDocTemplate(outpath, pagesize=A4, leftMargin=50, rightMargin=50, topMargin=60, bottomMargin=55)
    story = []

    # ═══ CAPA ═══
    story.append(Spacer(1, 160))
    story.append(Paragraph('Relatório Executivo', styles['cover_title']))
    story.append(Spacer(1, 8))
    title2 = ParagraphStyle('t2', fontName='Helvetica-Bold', fontSize=22, leading=28, textColor=RED)
    story.append(Paragraph('Matriz de Requisitos', title2))
    story.append(Spacer(1, 4))
    story.append(Paragraph('Grupo Linhares — Esteira de Faturamento', styles['cover_sub']))
    story.append(Spacer(1, 40))
    story.append(HRFlowable(width=80, thickness=3, color=RED, spaceAfter=20))
    story.append(Paragraph('Análise completa dos sistemas, processos e requisitos para automação<br/>da esteira de faturamento das concessionárias Honda do Grupo Linhares.', styles['body']))
    story.append(Spacer(1, 30))

    meta_style = ParagraphStyle('meta', fontName='Helvetica', fontSize=10, leading=14, textColor=GRAY)
    meta_bold = ParagraphStyle('metab', fontName='Helvetica-Bold', fontSize=10, leading=14, textColor=NAVY)
    meta_data = [['Preparado por:', 'Solfy Tecnologia'], ['Para:', 'Diretoria do Grupo Linhares'], ['Data:', 'Junho 2026'], ['Versão:', '1.0']]
    meta_table = Table([[Paragraph(r[0], meta_style), Paragraph(r[1], meta_bold)] for r in meta_data], colWidths=[100, 300])
    meta_table.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3)]))
    story.append(meta_table)
    story.append(PageBreak())

    # ═══ SUMÁRIO ═══
    story.append(Paragraph('Sumário', styles['h1']))
    story.append(hr())
    toc_items = [
        '1. Contexto e Objetivo', '2. Metodologia', '3. Panorama dos Sistemas Atuais',
        '4. Matriz de Requisitos — Visão Consolidada', '5. Resultado da Análise de Aderência',
        '6. Arquitetura Proposta — Interface Única de Vendas', '7. Recomendação Estratégica',
        '8. Roadmap de Desenvolvimento', '9. Próximos Passos',
    ]
    for item in toc_items:
        story.append(Paragraph(item, styles['toc_item']))
    story.append(PageBreak())

    # ═══ 1. CONTEXTO ═══
    story.append(Paragraph('1. Contexto e Objetivo', styles['h1']))
    story.append(hr())
    story.append(Paragraph(
        'O Grupo Linhares opera concessionárias Honda em <b>três estados</b> (CE, BA e MA), com um ecossistema de '
        '<b>8 sistemas</b> que sustentam a esteira de faturamento — do cadastro do lead até a entrega da moto. '
        'A operação atual sofre com retrabalho, redigitação de dados e fragmentação de informação entre sistemas que não se comunicam.',
        styles['body']))
    story.append(Paragraph(
        'A Solfy foi contratada para realizar um <b>diagnóstico completo</b> da operação, mapear requisitos funcionais '
        'e não-funcionais, avaliar a aderência dos sistemas atuais e propor uma arquitetura de solução que elimine '
        'os gargalos identificados.', styles['body']))
    story.append(Spacer(1, 8))

    # ★ ILUSTRAÇÃO 1: Timeline da esteira
    story.append(Paragraph('Esteira de Faturamento — Fluxo Completo', styles['h3']))
    story.append(TimelineFlowable(width=495, height=120))
    story.append(Paragraph('Figura 1 — Etapas da esteira de faturamento, do cadastro do lead à finalização da venda.', styles['caption']))

    story.append(Spacer(1, 8))
    stats_row = Table(
        [[stat_card('8', 'Sistemas analisados', RED), stat_card('48', 'Requisitos levantados', NAVY),
          stat_card('5', 'Fluxos de venda', BLUE), stat_card('6', 'Reuniões realizadas', GREEN)]],
        colWidths=[125, 125, 125, 125])
    stats_row.setStyle(TableStyle([('ALIGN', (0, 0), (-1, -1), 'CENTER')]))
    story.append(stats_row)
    story.append(PageBreak())

    # ═══ 2. METODOLOGIA ═══
    story.append(Paragraph('2. Metodologia', styles['h1']))
    story.append(hr())
    story.append(Paragraph(
        'O trabalho foi conduzido em 4 fases ao longo de junho/2026, com participação direta das equipes operacionais do Grupo Linhares:',
        styles['body']))
    story.append(Spacer(1, 8))

    ph = ParagraphStyle('ph', fontName='Helvetica-Bold', fontSize=10, leading=14, textColor=WHITE)
    pt = ParagraphStyle('pt', fontName='Helvetica-Bold', fontSize=10, leading=14, textColor=NAVY)
    pb = ParagraphStyle('pb', fontName='Helvetica', fontSize=9, leading=13, textColor=NAVY)

    phases = [
        ['Fase 1', 'Imersão e Descoberta', '6 reuniões com equipes operacionais de vendas, seminovos, financiamento, consórcio, gestão e TI. Captura de fluxos reais, dores e workarounds.'],
        ['Fase 2', 'Mapeamento de Requisitos', 'Consolidação de 48 requisitos organizados em 7 processos, classificados em funcionais (32), não-funcionais (10) e governança (6).'],
        ['Fase 3', 'Análise de Aderência', 'Cada requisito foi cruzado com as capacidades reais de cada sistema, resultando em uma matriz de aderência com scores individuais.'],
        ['Fase 4', 'Recomendação e Roadmap', 'Definição da arquitetura-alvo (Interface Única), identificação dos sistemas a eliminar e planejamento de 12 sprints em 4 releases.'],
    ]
    for p in phases:
        row = Table([[Paragraph(p[0], ph), Paragraph(p[1], pt)], ['', Paragraph(p[2], pb)]], colWidths=[65, 430])
        row.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), RED), ('TEXTCOLOR', (0, 0), (0, 0), WHITE),
            ('ALIGN', (0, 0), (0, -1), 'CENTER'), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
            ('LEFTPADDING', (0, 0), (-1, -1), 8), ('RIGHTPADDING', (0, 0), (-1, -1), 8),
            ('BOX', (0, 0), (-1, -1), 0.5, BORDER_GRAY), ('SPAN', (0, 0), (0, 1)),
        ]))
        story.append(row)
        story.append(Spacer(1, 6))
    story.append(PageBreak())

    # ═══ 3. PANORAMA DOS SISTEMAS ═══
    story.append(Paragraph('3. Panorama dos Sistemas Atuais', styles['h1']))
    story.append(hr())
    story.append(Paragraph(
        'O Grupo Linhares opera com 8 sistemas, cada um atendendo uma parcela do processo. '
        'A ausência de integração nativa entre eles gera retrabalho e inconsistência de dados.', styles['body']))
    story.append(Spacer(1, 8))

    sys_header = ParagraphStyle('sh', fontName='Helvetica-Bold', fontSize=9, leading=12, textColor=WHITE)
    sys_body = ParagraphStyle('sb', fontName='Helvetica', fontSize=8.5, leading=12, textColor=NAVY)

    systems_data = [
        ['LINX', 'ERP Honda homologado', 'Faturamento, NF, estoque oficial. Processo manual de 4 passos para seminovos.'],
        ['SYONET', 'CRM de leads', 'Cadastra leads e gerencia pipeline de vendas. Base com 70% de erro cadastral.'],
        ['FANDI', 'Financiamento', 'Consolida 7 bancos, pré-recusa por CPF, mesa de resgate com 5 pessoas.'],
        ['HOLMES', 'Workflows', 'Único ponto de validação real antes do faturamento. Aprovações gerenciais.'],
        ['BÚSSOLA', 'Gestão de seminovos', 'Estoque, avaliação via Pitom/Avalia, margens, catálogo com fotos.'],
        ['PITOM', 'Avaliação veículos', 'Captação e avaliação de seminovos. Upload de fotos, tabela FIPE.'],
        ['IHS', 'Consórcio Honda', 'API para cotas, lances, contemplação. Consulta individual por CPF.'],
        ['SIGMA', 'CRM Consórcio', 'Carteira de 35k clientes, inadimplência, retenção.'],
    ]
    sys_table_data = [[Paragraph('Sistema', sys_header), Paragraph('Função', sys_header), Paragraph('Situação Atual', sys_header)]]
    for s in systems_data:
        sys_table_data.append([
            Paragraph(s[0], ParagraphStyle('sn', fontName='Helvetica-Bold', fontSize=9, leading=12, textColor=NAVY)),
            Paragraph(s[1], sys_body), Paragraph(s[2], sys_body)])

    sys_table = Table(sys_table_data, colWidths=[70, 110, 315])
    sys_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), NAVY), ('TEXTCOLOR', (0, 0), (-1, 0), WHITE),
        ('GRID', (0, 0), (-1, -1), 0.5, BORDER_GRAY), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 6), ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [WHITE, LIGHT_GRAY]),
    ]))
    story.append(sys_table)
    story.append(Spacer(1, 12))

    # ★ ILUSTRAÇÃO 2: Quadrante mágico
    story.append(Paragraph('Posicionamento dos Sistemas na Arquitetura', styles['h3']))
    story.append(QuadrantFlowable(width=495, height=340))
    story.append(Paragraph('Figura 2 — Mapeamento dos sistemas nos 4 quadrantes da arquitetura proposta.', styles['caption']))
    story.append(PageBreak())

    # ═══ 4. MATRIZ DE REQUISITOS ═══
    story.append(Paragraph('4. Matriz de Requisitos — Visão Consolidada', styles['h1']))
    story.append(hr())
    story.append(Paragraph(
        'Foram levantados <b>48 requisitos</b> organizados em 7 processos da esteira de faturamento. '
        'Cada requisito foi classificado por tipo e prioridade.', styles['body']))
    story.append(Spacer(1, 8))

    req_stats = Table(
        [[stat_card('32', 'Funcionais', RED), stat_card('10', 'Não-Funcionais', BLUE),
          stat_card('6', 'Governança', PURPLE), stat_card('48', 'Total', NAVY)]],
        colWidths=[125, 125, 125, 125])
    req_stats.setStyle(TableStyle([('ALIGN', (0, 0), (-1, -1), 'CENTER')]))
    story.append(req_stats)
    story.append(Spacer(1, 16))

    story.append(Paragraph('Requisitos por processo:', styles['h3']))
    proc_data = [
        ['1. Cadastro do lead/cliente', '4 requisitos', 'Cadastro unificado, deduplicação, consulta CPF, enriquecimento'],
        ['2. Visão de estoque', '3 requisitos', 'Estoque unificado, reserva de veículo, catálogo digital'],
        ['3. Captura de documentos', '3 requisitos', 'Upload padronizado, validação OCR, checklist dinâmico'],
        ['4. Geração de proposta', '4 requisitos', 'Geração automática, envio digital, negociação, comparativo'],
        ['5. Aprovação gerencial', '3 requisitos', 'Regras por etapa, pré-validação, dashboard gerencial'],
        ['6. Acompanhamento de pedidos', '3 requisitos', 'Pipeline visual, automação de cadência, histórico unificado'],
        ['7. Integrações', '4 requisitos', 'FANDI, status real-time, seminovos, IHS/SIGMA'],
    ]
    ph2 = ParagraphStyle('ph2', fontName='Helvetica-Bold', fontSize=9, leading=12, textColor=WHITE)
    pb2 = ParagraphStyle('pb2', fontName='Helvetica', fontSize=8.5, leading=12, textColor=NAVY)
    pn2 = ParagraphStyle('pn2', fontName='Helvetica-Bold', fontSize=9, leading=12, textColor=NAVY)

    proc_table = [[Paragraph('Processo', ph2), Paragraph('Qtd', ph2), Paragraph('Requisitos-Chave', ph2)]]
    for p in proc_data:
        proc_table.append([Paragraph(p[0], pn2), Paragraph(p[1], pb2), Paragraph(p[2], pb2)])
    proc_t = Table(proc_table, colWidths=[150, 75, 270])
    proc_t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), NAVY), ('GRID', (0, 0), (-1, -1), 0.5, BORDER_GRAY),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5), ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [WHITE, LIGHT_GRAY]),
    ]))
    story.append(proc_t)
    story.append(Spacer(1, 12))

    story.append(Paragraph('5 fluxos de venda mapeados:', styles['h3']))
    flows = [
        '<b>Venda à vista:</b> cliente paga integralmente, sem financiamento',
        '<b>Venda à vista + veículo usado:</b> com avaliação e troca de seminovo',
        '<b>Venda com financiamento:</b> simulação via FANDI, aprovação bancária',
        '<b>Financiamento + veículo usado:</b> combina troca e financiamento',
        '<b>Venda por consórcio:</b> cota contemplada via IHS, com gestão SIGMA',
    ]
    for f in flows:
        story.append(Paragraph(f'•  {f}', styles['bullet']))
    story.append(PageBreak())

    # ═══ 5. RESULTADO DA ANÁLISE ═══
    story.append(Paragraph('5. Resultado da Análise de Aderência', styles['h1']))
    story.append(hr())
    story.append(Paragraph(
        'Cada sistema foi avaliado contra os requisitos do quadrante "Interface Única de Vendas" (24 requisitos). '
        'O score é calculado como: <b>(atende + parcial×0.5) / total × 100%</b>.', styles['body']))
    story.append(Spacer(1, 8))

    # ★ ILUSTRAÇÃO 3: Gráfico de barras de aderência
    story.append(AdherenceBarFlowable(width=495, height=140))
    story.append(Paragraph('Figura 3 — Score de aderência dos sistemas ao quadrante Interface Única.', styles['caption']))
    story.append(Spacer(1, 8))

    adh_header = ParagraphStyle('ah', fontName='Helvetica-Bold', fontSize=9, leading=12, textColor=WHITE)
    adh_sys = ParagraphStyle('as', fontName='Helvetica-Bold', fontSize=10, leading=14, textColor=NAVY)

    def score_color(pct):
        if pct >= 60: return GREEN
        if pct >= 35: return YELLOW
        return RED

    scores = [
        ('SYONET', 21, '1 atende, 9 parcial, 14 não', 'CRM de leads com pipeline'),
        ('PITOM', 10, '1 atende, 2 parcial, 21 não', 'Avaliação de veículos usados'),
        ('BÚSSOLA', 48, '8 atende, 7 parcial, 9 não', 'Melhor score individual'),
        ('SIGMA', 10, '0 atende, 5 parcial, 19 não', 'CRM de consórcio apenas'),
    ]
    score_table_data = [[Paragraph('Sistema', adh_header), Paragraph('Score', adh_header), Paragraph('Detalhamento', adh_header), Paragraph('Observação', adh_header)]]
    for s in scores:
        sc = score_color(s[1])
        score_style = ParagraphStyle('sc', fontName='Helvetica-Bold', fontSize=12, leading=16, textColor=sc, alignment=TA_CENTER)
        score_table_data.append([Paragraph(s[0], adh_sys), Paragraph(f'{s[1]}%', score_style), Paragraph(s[2], pb2), Paragraph(s[3], pb2)])

    st = Table(score_table_data, colWidths=[85, 65, 180, 165])
    st.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), NAVY), ('GRID', (0, 0), (-1, -1), 0.5, BORDER_GRAY),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'), ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6), ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [WHITE, LIGHT_GRAY]),
    ]))
    story.append(st)
    story.append(Spacer(1, 12))

    story.append(Paragraph('Conclusão da análise:', styles['h3']))
    story.append(Paragraph(
        '<b>Nenhum sistema atual atende mais de 50% dos requisitos.</b> '
        'A Bússola é o mais completo (48%), mas foca apenas em seminovos. '
        'Syonet (21%), Pitom (10%) e Sigma (10%) têm aderência baixíssima ao escopo completo. '
        'Isso confirma a necessidade de uma <b>Interface Única</b> que orquestre todos os sistemas.', styles['body']))
    story.append(PageBreak())

    # ═══ 6. ARQUITETURA PROPOSTA ═══
    story.append(Paragraph('6. Arquitetura Proposta — Interface Única de Vendas', styles['h1']))
    story.append(hr())
    story.append(Paragraph(
        'A recomendação central é construir uma <b>Interface Única de Vendas</b> que funcione como camada de orquestração '
        'sobre os sistemas mantidos (Linx, Holmes, FANDI, IHS, SIGMA), absorvendo os sistemas eliminados.', styles['body']))
    story.append(Spacer(1, 8))

    # ★ ILUSTRAÇÃO 4: Diagrama de arquitetura
    story.append(ArchitectureFlowable(width=495, height=280))
    story.append(Paragraph('Figura 4 — Arquitetura proposta: Interface Única orquestrando ERP, Workflows e Integrações via API.', styles['caption']))
    story.append(Spacer(1, 8))

    story.append(Paragraph('Sistemas MANTIDOS (integrados via API):', styles['h3']))
    mantidos = [
        '<b>LINX</b> — ERP homologado Honda. Recebe propostas e fatura automaticamente',
        '<b>HOLMES</b> — Workflows de aprovação gerencial. Integrado para validação',
        '<b>FANDI</b> — Simulação de financiamento multi-banco em tempo real',
        '<b>IHS</b> — API de consórcio Honda (cotas, lances, contemplação)',
        '<b>SIGMA</b> — CRM de consórcio para gestão de carteira',
    ]
    for m in mantidos:
        story.append(Paragraph(f'•  {m}', styles['bullet']))

    story.append(Spacer(1, 12))
    story.append(Paragraph('Sistemas ELIMINADOS (absorvidos pela Interface Única):', styles['h3']))
    elim_data = [
        ['SYONET', 'CRM substituído', 'Cadastro, pipeline e cadência absorvidos pela Interface Única'],
        ['BÚSSOLA', 'Gestão absorvida', 'Estoque de seminovos, margens e catálogo migrados'],
        ['PITOM', 'Avaliação integrada', 'Módulo de avaliação incorporado na Interface Única'],
    ]
    elim_table = [[Paragraph('Sistema', adh_header), Paragraph('Ação', adh_header), Paragraph('Destino', adh_header)]]
    for e in elim_data:
        elim_table.append([
            Paragraph(e[0], ParagraphStyle('en', fontName='Helvetica-Bold', fontSize=9, leading=12, textColor=RED)),
            Paragraph(e[1], pb2), Paragraph(e[2], pb2)])
    et = Table(elim_table, colWidths=[85, 120, 290])
    et.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), NAVY), ('GRID', (0, 0), (-1, -1), 0.5, BORDER_GRAY),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'), ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5), ('LEFTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(et)
    story.append(PageBreak())

    # ═══ 7. RECOMENDAÇÃO ESTRATÉGICA ═══
    story.append(Paragraph('7. Recomendação Estratégica', styles['h1']))
    story.append(hr())
    story.append(Paragraph(
        'A análise dos 8 sistemas contra os 48 requisitos levou a uma recomendação clara: '
        '<b>construir uma Interface Única de Vendas</b> como camada de orquestração, mantendo os sistemas essenciais '
        'via integração API e eliminando os redundantes.', styles['body']))
    story.append(Spacer(1, 12))

    story.append(Paragraph('Três pilares da recomendação:', styles['h3']))
    pillars = [
        ['Interface Única', 'Sistema web custom-built que centraliza toda a jornada de vendas. Uma tela, todos os processos. Substitui Syonet, absorve Bússola e Pitom.', RED],
        ['Integração Nativa', 'APIs REST conectando a Interface Única ao Linx (ERP), Holmes (aprovações), FANDI (financiamento), IHS (consórcio) e SIGMA (CRM consórcio).', BLUE],
        ['Dados Unificados', 'Base única de clientes com validação na origem. Elimina duplicidades, garante consistência e permite analytics confiável.', GREEN],
    ]
    for p in pillars:
        pil_title = ParagraphStyle('plt', fontName='Helvetica-Bold', fontSize=11, leading=15, textColor=p[2])
        pil_body = ParagraphStyle('plb', fontName='Helvetica', fontSize=9.5, leading=14, textColor=NAVY)
        pil_table = Table([[Paragraph(p[0], pil_title)], [Paragraph(p[1], pil_body)]], colWidths=[495])
        pil_table.setStyle(TableStyle([
            ('BOX', (0, 0), (-1, -1), 0.5, BORDER_GRAY),
            ('LEFTPADDING', (0, 0), (-1, -1), 12), ('RIGHTPADDING', (0, 0), (-1, -1), 12),
            ('TOPPADDING', (0, 0), (0, 0), 10), ('BOTTOMPADDING', (-1, -1), (-1, -1), 10),
            ('LINEBEFOREDECOR', (0, 0), (0, -1), 3, p[2]),
        ]))
        story.append(pil_table)
        story.append(Spacer(1, 8))

    story.append(Spacer(1, 12))
    story.append(Paragraph('Benefícios esperados:', styles['h3']))
    benefits = [
        '<b>Eliminação da redigitação:</b> dados digitados uma vez, propagados automaticamente',
        '<b>Erro cadastral &lt; 5%:</b> validação de CPF e deduplicação na origem',
        '<b>Pipeline de 8 etapas:</b> visão completa do funil com SLA por etapa',
        '<b>Tempo de faturamento reduzido:</b> de 4 passos manuais para 1 clique',
        '<b>Uma única interface:</b> vendedor não precisa abrir outro sistema',
    ]
    for b in benefits:
        story.append(Paragraph(f'•  {b}', styles['bullet']))
    story.append(PageBreak())

    # ═══ 8. ROADMAP ═══
    story.append(Paragraph('8. Roadmap de Desenvolvimento', styles['h1']))
    story.append(hr())
    story.append(Paragraph(
        'O desenvolvimento está planejado em <b>12 sprints quinzenais</b>, organizados em <b>4 releases</b>, '
        'totalizando 24 semanas na visão otimista (36 semanas na realista, com sprints de 3 semanas).', styles['body']))
    story.append(Spacer(1, 8))

    rm_stats = Table(
        [[stat_card('12', 'Sprints', RED), stat_card('24', 'Semanas (otimista)', NAVY),
          stat_card('4', 'Releases', GREEN), stat_card('48', 'Requisitos cobertos', BLUE)]],
        colWidths=[125, 125, 125, 125])
    rm_stats.setStyle(TableStyle([('ALIGN', (0, 0), (-1, -1), 'CENTER')]))
    story.append(rm_stats)
    story.append(Spacer(1, 12))

    # ★ ILUSTRAÇÃO 5: Roadmap timeline visual
    story.append(RoadmapTimelineFlowable(width=495, height=110))
    story.append(Paragraph('Figura 5 — Cronograma das 4 releases ao longo de 24 semanas (visão otimista).', styles['caption']))
    story.append(Spacer(1, 8))

    rh = ParagraphStyle('rh', fontName='Helvetica-Bold', fontSize=10, leading=14, textColor=WHITE)
    rp = ParagraphStyle('rp', fontName='Helvetica', fontSize=9, leading=13, textColor=WHITE)
    rd = ParagraphStyle('rd', fontName='Helvetica', fontSize=9, leading=13, textColor=NAVY)

    releases = [
        ['Release 1 — MVP', 'Sem 1–6', RED, 'Cadastro unificado + Proposta → Linx + Integração FANDI. Vendedor faz venda do zero sem abrir outro sistema.'],
        ['Release 2 — Pipeline', 'Sem 7–12', BLUE, 'Pipeline de 8 etapas + Pagamentos + Seminovos. Bússola e Pitom desligados.'],
        ['Release 3 — Integrações', 'Sem 13–18', PURPLE, 'Holmes (aprovações) + IHS/SIGMA (consórcio) + Dashboard gerencial.'],
        ['Release 4 — Escala', 'Sem 19–24', GREEN, 'Multi-filial (CE, BA, MA) + Mobile PWA + Go-Live. Syonet desligado.'],
    ]
    for r in releases:
        rel_table = Table(
            [[Paragraph(r[0], rh), Paragraph(r[3], rd)], [Paragraph(r[1], rp), '']],
            colWidths=[130, 365])
        rel_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), r[2]), ('SPAN', (1, 0), (1, 1)),
            ('BOX', (0, 0), (-1, -1), 0.5, BORDER_GRAY), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('TOPPADDING', (0, 0), (-1, -1), 8), ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ('LEFTPADDING', (0, 0), (-1, -1), 10), ('RIGHTPADDING', (0, 0), (-1, -1), 10),
        ]))
        story.append(rel_table)
        story.append(Spacer(1, 6))

    story.append(Spacer(1, 8))
    story.append(Paragraph('MVP — Critérios de sucesso:', styles['h3']))
    mvp_criteria = [
        'Vendedor faz venda completa sem abrir outro sistema',
        'Erro cadastral reduzido de 70% para menos de 5%',
        'Proposta enviada ao Linx automaticamente via API',
        'Simulação de financiamento integrada ao FANDI',
        'Piloto com 5 vendedores na filial de Fortaleza',
    ]
    for cr in mvp_criteria:
        story.append(Paragraph(f'•  {cr}', styles['bullet']))
    story.append(PageBreak())

    # ═══ 9. PRÓXIMOS PASSOS ═══
    story.append(Paragraph('9. Próximos Passos', styles['h1']))
    story.append(hr())
    story.append(Paragraph('Com a matriz de requisitos consolidada e a arquitetura-alvo definida, os próximos passos são:', styles['body']))
    story.append(Spacer(1, 12))

    next_steps = [
        ['1', 'Validação com Diretoria', 'Apresentar este relatório e o protótipo interativo para validação e ajustes.'],
        ['2', 'Obtenção de credenciais', 'Solicitar credenciais de API do Linx e FANDI ao Grupo Linhares e fornecedores.'],
        ['3', 'Kick-off Sprint 1', 'Iniciar desenvolvimento com setup do projeto, schema do banco e cadastro unificado.'],
        ['4', 'Piloto controlado', 'Ao final do MVP (semana 6), pilotar com 5 vendedores em Fortaleza.'],
        ['5', 'Rollout progressivo', 'Expandir por releases, desligando sistemas obsoletos a cada fase.'],
    ]
    for ns in next_steps:
        num_style = ParagraphStyle('ns', fontName='Helvetica-Bold', fontSize=14, leading=18, textColor=RED, alignment=TA_CENTER)
        ns_title = ParagraphStyle('nst', fontName='Helvetica-Bold', fontSize=10, leading=14, textColor=NAVY)
        ns_desc = ParagraphStyle('nsd', fontName='Helvetica', fontSize=9.5, leading=14, textColor=NAVY)
        ns_table = Table([[Paragraph(ns[0], num_style), Paragraph(ns[1], ns_title)], ['', Paragraph(ns[2], ns_desc)]], colWidths=[40, 455])
        ns_table.setStyle(TableStyle([
            ('SPAN', (0, 0), (0, 1)), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
            ('LEFTPADDING', (0, 0), (-1, -1), 6), ('LINEBELOW', (0, -1), (-1, -1), 0.5, BORDER_GRAY),
        ]))
        story.append(ns_table)
        story.append(Spacer(1, 4))

    story.append(Spacer(1, 24))
    closing_box = Table(
        [[Paragraph(
            'A Solfy está pronta para iniciar o desenvolvimento da Interface Única de Vendas, '
            'transformando a operação do Grupo Linhares com tecnologia que elimina retrabalho, '
            'unifica dados e acelera o faturamento.',
            ParagraphStyle('closing', fontName='Helvetica-Bold', fontSize=10, leading=15, textColor=NAVY, alignment=TA_CENTER)
        )]], colWidths=[495])
    closing_box.setStyle(TableStyle([
        ('BOX', (0, 0), (-1, -1), 1, RED),
        ('TOPPADDING', (0, 0), (-1, -1), 16), ('BOTTOMPADDING', (0, 0), (-1, -1), 16),
        ('LEFTPADDING', (0, 0), (-1, -1), 20), ('RIGHTPADDING', (0, 0), (-1, -1), 20),
    ]))
    story.append(closing_box)
    story.append(Spacer(1, 20))
    story.append(Paragraph('diego@solfy.tech  |  solfy.tech', ParagraphStyle(
        'contact', fontName='Helvetica', fontSize=10, leading=14, textColor=GRAY, alignment=TA_CENTER)))

    # BUILD
    doc.build(story, onFirstPage=draw_cover, onLaterPages=draw_logo_header)
    print(f'PDF gerado: {outpath}')
    print(f'Tamanho: {os.path.getsize(outpath) / 1024:.0f} KB')


if __name__ == '__main__':
    build_report()
