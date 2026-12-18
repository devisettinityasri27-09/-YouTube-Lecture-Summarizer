from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from xml.sax.saxutils import escape


# Generate PDF from study notes
def save_notes_as_pdf(notes):

    pdf_path = "outputs/study_notes.pdf"

    # Create PDF document
    document = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        rightMargin=0.7 * inch,
        leftMargin=0.7 * inch,
        topMargin=0.7 * inch,
        bottomMargin=0.7 * inch
    )

    # Get styles
    styles = getSampleStyleSheet()

    # Store PDF content
    content = []

    # Convert notes into PDF paragraphs
    for line in notes.split("\n"):

        if not line.strip():
            content.append(Spacer(1, 10))

        elif line.startswith("YOUTUBE"):
            content.append(
                Paragraph(
                    f"<b>{escape(line)}</b>",
                    styles["Title"]
                )
            )

        elif "LECTURE SUMMARY" in line or "IMPORTANT TOPICS" in line or "PRACTICE QUESTIONS" in line:
            content.append(
                Paragraph(
                    f"<b>{escape(line)}</b>",
                    styles["Heading2"]
                )
            )

        else:
            content.append(
                Paragraph(
                    escape(line),
                    styles["BodyText"]
                )
            )

    # Generate PDF
    document.build(content)

    return pdf_path