from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

from datetime import datetime
import os


def generate_pdf(

    patient,

    age,

    gender,

    prediction,

    score,

    probability,

    bp,

    chol,

    sugar,

    hr,

    exercise,

    recommendation

):

    os.makedirs(
        "generated_reports",
        exist_ok=True
    )

    filename = f"generated_reports/{patient}.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph(
            "<b><font size=18>HeartCare AI Report</font></b>",
            styles["Title"]
        )
    )

    story.append(Spacer(1,20))

    details = [

        f"<b>Patient Name:</b> {patient}",

        f"<b>Age:</b> {age}",

        f"<b>Gender:</b> {gender}",

        f"<b>Prediction:</b> {prediction}",

        f"<b>Heart Score:</b> {score}/100",

        f"<b>Probability:</b> {probability}",

        f"<b>Blood Pressure:</b> {bp}",

        f"<b>Cholesterol:</b> {chol}",

        f"<b>Blood Sugar:</b> {sugar}",

        f"<b>Maximum Heart Rate:</b> {hr}",

        f"<b>Exercise Pain:</b> {exercise}",

    ]

    for item in details:

        story.append(
            Paragraph(
                item,
                styles["BodyText"]
            )
        )

    story.append(Spacer(1,20))

    story.append(

        Paragraph(

            "<b>Recommendations</b>",

            styles["Heading2"]

        )

    )

    story.append(

        Paragraph(

            recommendation.replace("\n","<br/>"),

            styles["BodyText"]

        )

    )

    story.append(Spacer(1,20))

    story.append(

        Paragraph(

            f"Generated on : {datetime.now()}",

            styles["BodyText"]

        )

    )

    doc.build(story)

    return filename