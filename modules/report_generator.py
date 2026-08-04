from pathlib import Path

from reportlab.platypus import (
SimpleDocTemplate,
Paragraph
)

from reportlab.lib.styles import getSampleStyleSheet



def create_report(data):


    Path("reports").mkdir(
    exist_ok=True
    )


    file="reports/risk_report.pdf"


    doc=SimpleDocTemplate(file)


    styles=getSampleStyleSheet()


    content=[

    Paragraph(
    "Smart Contract Risk Report",
    styles["Title"]
    ),


    Paragraph(
    str(data),
    styles["BodyText"]
    )

    ]


    doc.build(content)


    return file