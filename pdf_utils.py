# pdf_utils.py

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch

def generate_ranking_pdf(results, file_path="ranking_report.pdf"):
    """Generate a combined ranking PDF report from ranked results."""
    c = canvas.Canvas(file_path, pagesize=letter)
    width, height = letter
    y = height - inch

    c.setFont("Helvetica-Bold", 16)
    c.drawString(1 * inch, y, "AI Resume Screening - Ranking Report")
    y -= 0.5 * inch

    for r in results:
        if y < 1.5 * inch:
            c.showPage()
            y = height - inch

        c.setFont("Helvetica-Bold", 12)
        c.drawString(
            1 * inch, y,
            f"Candidate: {r['Name']}  |  Match: {r['Match %']}%  |  Source: {r['Source']}"
        )
        y -= 0.3 * inch

        c.setFont("Helvetica", 10)
        lines = r["Raw Text"].split("\n")
        for line in lines:
            if y < 1 * inch:
                c.showPage()
                y = height - inch
            c.drawString(1 * inch, y, line[:100])
            y -= 0.18 * inch

        y -= 0.25 * inch

    c.save()
    return file_path
