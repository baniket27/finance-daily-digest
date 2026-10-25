import os
from pathlib import Path
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable
)
from reportlab.pdfgen import canvas
from config import COLORS, OUTPUT_DIR

class NumberedCanvas(canvas.Canvas):
    """Custom canvas that draws running header and footer with total page count."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor(COLORS["text_muted"]))
        
        # Bottom rule
        self.setStrokeColor(colors.HexColor(COLORS["border"]))
        self.setLineWidth(0.6)
        self.line(36, 28, 612 - 36, 28)
        
        # Footer text
        date_str = datetime.now().strftime("%B %d, %Y")
        if self._pageNumber == 1:
            left_text = f"The Daily Capital Dispatch • {date_str} • Page 1 of {page_count}"
            right_text = "Turn to Page 2 for Daily Financial Masterclass (4 Core Concepts) →"
        else:
            left_text = f"The Daily Financial Masterclass • {date_str} • Page 2 of {page_count}"
            right_text = "Knowledge is the Ultimate Compounding Asset • Executive Edition"
            
        self.drawString(36, 17, left_text)
        self.drawRightString(612 - 36, 17, right_text)
        self.restoreState()


def build_daily_pdf(news_data: dict, concepts: list, output_filename: str = None) -> str:
    """Generates the publication-grade 2-page PDF digest."""
    if not output_filename:
        today_slug = datetime.now().strftime("%Y-%m-%d")
        output_path = OUTPUT_DIR / f"Daily_Finance_Dispatch_{today_slug}.pdf"
    else:
        output_path = Path(output_filename)

    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=letter,
        leftMargin=36,
        rightMargin=36,
        topMargin=30,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()
    
    # Custom Paragraph Styles
    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=21,
        leading=23,
        textColor=colors.HexColor(COLORS["primary"])
    )
    
    subtitle_style = ParagraphStyle(
        "DocSubtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        leading=11,
        textColor=colors.HexColor(COLORS["text_muted"])
    )

    section_header_style = ParagraphStyle(
        "SectionHeader",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=10.5,
        leading=12.5,
        textColor=colors.white
    )

    news_title_style = ParagraphStyle(
        "NewsTitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9.5,
        leading=11.5,
        textColor=colors.HexColor(COLORS["primary"])
    )

    news_body_style = ParagraphStyle(
        "NewsBody",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8,
        leading=10.5,
        textColor=colors.HexColor(COLORS["text_dark"])
    )

    news_tag_style = ParagraphStyle(
        "NewsTag",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=7,
        leading=8.5,
        textColor=colors.HexColor(COLORS["accent"])
    )

    # Masterclass Concept Styles
    concept_title_style = ParagraphStyle(
        "ConceptTitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=10.5,
        leading=12.5,
        textColor=colors.HexColor(COLORS["primary"])
    )

    concept_pillar_style = ParagraphStyle(
        "ConceptPillar",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=7.5,
        leading=9.5,
        textColor=colors.HexColor(COLORS["gold"])
    )

    concept_body_style = ParagraphStyle(
        "ConceptBody",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8,
        leading=10.5,
        textColor=colors.HexColor(COLORS["text_dark"])
    )

    story = []

    # =========================================================================
    # PAGE 1: DAILY FINANCE NEWS DIGEST
    # =========================================================================
    
    # Masthead Header Table
    today_str = datetime.now().strftime("%A, %B %d, %Y").upper()
    issue_num = datetime.now().strftime("%j")
    
    masthead_left = [
        Paragraph("THE DAILY CAPITAL DISPATCH", title_style),
        Spacer(1, 2),
        Paragraph("EXECUTIVE FINANCIAL INTELLIGENCE • THREE PRIMARY GLOBAL SOURCES", subtitle_style)
    ]
    masthead_right = [
        Paragraph(f"<b>ISSUE #{issue_num}</b>", ParagraphStyle("RightIssue", parent=subtitle_style, alignment=2, fontName="Helvetica-Bold", textColor=colors.HexColor(COLORS["primary"]))),
        Spacer(1, 2),
        Paragraph(today_str, ParagraphStyle("RightDate", parent=subtitle_style, alignment=2))
    ]
    
    masthead_table = Table([[masthead_left, masthead_right]], colWidths=[380, 160])
    masthead_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(masthead_table)
    story.append(Spacer(1, 4))

    # Divider bar
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor(COLORS["primary"]), spaceBefore=1, spaceAfter=5))

    # Pulse Summary Bar
    pulse_text = (
        "<b>TODAY'S MARKET PULSE:</b> Aggregating high-impact signals across Emerging Markets (The Economic Times), "
        "Global Macro & Monetary Policy (Google Finance), and Equities & Capital Flows (Yahoo Finance)."
    )
    pulse_p = Paragraph(pulse_text, ParagraphStyle("PulseP", parent=news_body_style, fontSize=7.8, leading=10, textColor=colors.HexColor(COLORS["primary"])))
    pulse_box = Table([[pulse_p]], colWidths=[540])
    pulse_box.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#EFF6FF")),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor("#BFDBFE")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(pulse_box)
    story.append(Spacer(1, 6))

    # Function to create a source card block
    def make_source_section(source_name, badge_color, items):
        header_p = Paragraph(f"&nbsp;<b>{source_name.upper()}</b>", section_header_style)
        header_table = Table([[header_p]], colWidths=[540], rowHeights=[18])
        header_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor(badge_color)),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('BOTTOMPADDING', (0,0), (-1,-1), 2),
            ('TOPPADDING', (0,0), (-1,-1), 2),
            ('LEFTPADDING', (0,0), (-1,-1), 6),
        ]))
        
        story_rows = []
        for i, item in enumerate(items[:3], 1):
            title = item.get("title", "")
            summary = item.get("summary", "")
            takeaway = item.get("takeaway", "Market Signal")
            
            p_content = [
                Paragraph(f"<b>{i}. {title}</b>", news_title_style),
                Spacer(1, 1),
                Paragraph(summary, news_body_style),
                Spacer(1, 1),
                Paragraph(f"• KEY SIGNAL: <b>{takeaway.upper()}</b>", news_tag_style)
            ]
            story_rows.append([p_content])

        items_table = Table(story_rows, colWidths=[540])
        items_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor(COLORS["bg_card"])),
            ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor(COLORS["border"])),
            ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
            ('TOPPADDING', (0,0), (-1,-1), 5),
            ('BOTTOMPADDING', (0,0), (-1,-1), 5),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ]))
        return [header_table, items_table]

    # Add 3 Sources
    # 1. Economic Times
    for elem in make_source_section("The Economic Times • Emerging Markets & India Corporate", COLORS["tag_et"], news_data.get("economic_times", [])):
        story.append(elem)
    story.append(Spacer(1, 7))

    # 2. Google Finance
    for elem in make_source_section("Google Finance • Global Macro, Policy & Institutional News", COLORS["tag_gf"], news_data.get("google_finance", [])):
        story.append(elem)
    story.append(Spacer(1, 7))

    # 3. Yahoo Finance
    for elem in make_source_section("Yahoo Finance • Wall Street, Equities & Capital Asset Flows", COLORS["tag_yf"], news_data.get("yahoo_finance", [])):
        story.append(elem)

    # Page Break to Page 2
    story.append(PageBreak())

    # =========================================================================
    # PAGE 2: THE DAILY FINANCIAL MASTERCLASS (4 CONCEPTS)
    # =========================================================================
    p2_masthead_left = [
        Paragraph("THE DAILY FINANCIAL MASTERCLASS", title_style),
        Spacer(1, 2),
        Paragraph("4 CORE CONCEPTS TAUGHT WITH RIGOROUS MECHANICAL UNDERSTANDING", subtitle_style)
    ]
    p2_masthead_right = [
        Paragraph("<b>CURRICULUM TRACK</b>", ParagraphStyle("P2Track", parent=subtitle_style, alignment=2, fontName="Helvetica-Bold", textColor=colors.HexColor(COLORS["gold"]))),
        Spacer(1, 2),
        Paragraph("CORE FINANCIAL MASTERY", ParagraphStyle("P2Sub", parent=subtitle_style, alignment=2))
    ]
    p2_masthead = Table([[p2_masthead_left, p2_masthead_right]], colWidths=[380, 160])
    p2_masthead.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(p2_masthead)
    story.append(Spacer(1, 4))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor(COLORS["primary"]), spaceBefore=1, spaceAfter=6))

    # 4 Detailed Concept Cards
    for idx, c in enumerate(concepts[:4], 1):
        num_badge = f"0{idx}"
        pillar = c.get("pillar", "Foundational Finance").upper()
        title = c.get("title", "")
        
        card_header_table = Table([[
            Paragraph(f"<b>[{num_badge}] {pillar}</b>", concept_pillar_style),
            Paragraph(f"<b>{title}</b>", ParagraphStyle("ConceptHeaderR", parent=concept_title_style, alignment=2))
        ]], colWidths=[200, 340])
        card_header_table.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('BOTTOMPADDING', (0,0), (-1,-1), 3),
            ('TOPPADDING', (0,0), (-1,-1), 3),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F1F5F9")),
        ]))

        intuition = c.get("intuition", "")
        mechanics = c.get("mechanics", "")
        case_study = c.get("case_study", "")
        rule = c.get("investor_rule", "")

        body_content = [
            Paragraph(f"<b>THE INTUITION:</b> {intuition}", concept_body_style),
            Spacer(1, 2),
            Paragraph(f"<b>THE MECHANISM:</b> {mechanics}", concept_body_style),
            Spacer(1, 2),
            Paragraph(f"<b>REAL-WORLD CASE:</b> {case_study}", concept_body_style),
            Spacer(1, 2),
            Paragraph(f"<b>INVESTOR'S TAKEAWAY:</b> <i>{rule}</i>", ParagraphStyle("RuleText", parent=concept_body_style, textColor=colors.HexColor(COLORS["primary"]), fontName="Helvetica-Bold"))
        ]

        card_body_table = Table([[body_content]], colWidths=[540])
        card_body_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#FFFFFF")),
            ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor(COLORS["border"])),
            ('TOPPADDING', (0,0), (-1,-1), 4),
            ('BOTTOMPADDING', (0,0), (-1,-1), 4),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ]))

        full_card = Table([[card_header_table], [card_body_table]], colWidths=[540])
        full_card.setStyle(TableStyle([
            ('BOX', (0,0), (-1,-1), 0.75, colors.HexColor(COLORS["primary"])),
            ('TOPPADDING', (0,0), (-1,-1), 0),
            ('BOTTOMPADDING', (0,0), (-1,-1), 0),
            ('LEFTPADDING', (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ]))
        
        story.append(full_card)
        if idx < 4:
            story.append(Spacer(1, 5))

    doc.build(story, canvasmaker=NumberedCanvas)
    return str(output_path)
