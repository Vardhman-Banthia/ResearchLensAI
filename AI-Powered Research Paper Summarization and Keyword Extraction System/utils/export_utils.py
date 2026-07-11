from io import BytesIO
from fpdf import FPDF
from docx import Document
from dataclasses import dataclass, field
from utils.constants import APP_NAME, APP_VERSION

@dataclass
class ExportData:
    filename: str
    summary_short: str = ''
    summary_medium: str = ''
    summary_detailed: str = ''
    keywords: list = field(default_factory=list)  
    analytics: dict = field(default_factory=dict)  
    include_summary: bool = True
    include_keywords: bool = True
    include_analytics: bool = True

def export_to_pdf(data: ExportData) -> BytesIO:
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, f"{APP_NAME} Report", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 10, f"Source: {data.filename}", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.ln(10)

    if data.include_summary:
        pdf.set_font("Helvetica", "B", 14)
        pdf.cell(0, 10, "Summary", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", "", 11)
        if data.summary_detailed:
            summary_text = data.summary_detailed
        elif data.summary_medium:
            summary_text = data.summary_medium
        else:
            summary_text = data.summary_short
            
        # Encode to latin-1 or replace chars that fpdf struggles with
        summary_text = summary_text.encode('latin-1', 'replace').decode('latin-1')
        pdf.multi_cell(0, 6, summary_text)
        pdf.ln(5)

    if data.include_keywords and data.keywords:
        pdf.set_font("Helvetica", "B", 14)
        pdf.cell(0, 10, "Keywords", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", "", 11)
        for kw in data.keywords:
            text = f"- {kw['keyword']} (Score: {kw.get('score', 0):.4f})"
            text = text.encode('latin-1', 'replace').decode('latin-1')
            pdf.cell(0, 6, text, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(5)

    if data.include_analytics and data.analytics:
        pdf.set_font("Helvetica", "B", 14)
        pdf.cell(0, 10, "Analytics", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", "", 11)
        stats = [
            f"Word Count: {data.analytics.get('word_count', 0)}",
            f"Sentence Count: {data.analytics.get('sentence_count', 0)}",
            f"Reading Time: {data.analytics.get('reading_time_minutes', 0)} min"
        ]
        for stat in stats:
            pdf.cell(0, 6, stat, new_x="LMARGIN", new_y="NEXT")

    buffer = BytesIO()
    pdf.output(buffer)
    buffer.seek(0)
    return buffer

def export_to_docx(data: ExportData) -> BytesIO:
    doc = Document()
    doc.add_heading(f"{APP_NAME} Report", 0)
    doc.add_paragraph(f"Source: {data.filename}")

    if data.include_summary:
        doc.add_heading("Summary", level=1)
        if data.summary_detailed:
            summary_text = data.summary_detailed
        elif data.summary_medium:
            summary_text = data.summary_medium
        else:
            summary_text = data.summary_short
        doc.add_paragraph(summary_text)

    if data.include_keywords and data.keywords:
        doc.add_heading("Keywords", level=1)
        for kw in data.keywords:
            doc.add_paragraph(f"{kw['keyword']} (Score: {kw.get('score', 0):.4f})", style='List Bullet')

    if data.include_analytics and data.analytics:
        doc.add_heading("Analytics", level=1)
        doc.add_paragraph(f"Word Count: {data.analytics.get('word_count', 0)}")
        doc.add_paragraph(f"Sentence Count: {data.analytics.get('sentence_count', 0)}")
        doc.add_paragraph(f"Reading Time: {data.analytics.get('reading_time_minutes', 0)} min")

    buffer = BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer

def export_to_txt(data: ExportData) -> BytesIO:
    lines = [f"=== {APP_NAME} Report ===", f"Source: {data.filename}", ""]

    if data.include_summary:
        lines.extend(["=== Summary ==="])
        if data.summary_detailed:
            summary_text = data.summary_detailed
        elif data.summary_medium:
            summary_text = data.summary_medium
        else:
            summary_text = data.summary_short
        lines.append(summary_text)
        lines.append("")

    if data.include_keywords and data.keywords:
        lines.extend(["=== Keywords ==="])
        for kw in data.keywords:
            lines.append(f"- {kw['keyword']} (Score: {kw.get('score', 0):.4f})")
        lines.append("")

    if data.include_analytics and data.analytics:
        lines.extend(["=== Analytics ==="])
        lines.append(f"Word Count: {data.analytics.get('word_count', 0)}")
        lines.append(f"Sentence Count: {data.analytics.get('sentence_count', 0)}")
        lines.append(f"Reading Time: {data.analytics.get('reading_time_minutes', 0)} min")

    text_content = "\n".join(lines)
    buffer = BytesIO(text_content.encode('utf-8'))
    return buffer
