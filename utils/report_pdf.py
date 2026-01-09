from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4

def generate_pdf(topic, questions, answers, file_path):
    doc = SimpleDocTemplate(file_path, pagesize=A4)
    styles = getSampleStyleSheet()
    content = []

    content.append(Paragraph(f"<b>Interview Topic:</b> {topic}", styles["Title"]))
    content.append(Spacer(1, 12))

    for i, (q, a) in enumerate(zip(questions, answers), 1):
        content.append(Paragraph(f"<b>Q{i}:</b> {q}", styles["Heading2"]))
        content.append(Paragraph(f"<b>A:</b> {a}", styles["Normal"]))
        content.append(Spacer(1, 10))

    doc.build(content)
