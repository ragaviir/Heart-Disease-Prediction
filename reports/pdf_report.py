from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

def create_report(
    filename,
    username,
    prediction,
    probability
):

    doc = SimpleDocTemplate(
        filename
    )

    styles = getSampleStyleSheet()

    content = [

        Paragraph(
            "HeartCare AI Report",
            styles["Title"]
        ),

        Spacer(1,20),

        Paragraph(
            f"User: {username}",
            styles["BodyText"]
        ),

        Paragraph(
            f"Prediction: {prediction}",
            styles["BodyText"]
        ),

        Paragraph(
            f"Probability: {probability}%",
            styles["BodyText"]
        )

    ]

    doc.build(content)