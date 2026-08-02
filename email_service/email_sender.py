import smtplib
from email.message import EmailMessage


def send_report(receiver_email, patient_name, pdf_path):

    sender_email = "YOUR_EMAIL@gmail.com"

    sender_password = "YOUR_APP_PASSWORD"

    message = EmailMessage()

    message["Subject"] = "HeartCare AI Medical Report"

    message["From"] = sender_email

    message["To"] = receiver_email

    message.set_content(f"""

Hello {patient_name},

Your HeartCare AI medical report is attached.

Thank you for using HeartCare AI.

""")

    with open(pdf_path, "rb") as f:

        message.add_attachment(

            f.read(),

            maintype="application",

            subtype="pdf",

            filename=f"{patient_name}_Report.pdf"

        )

    with smtplib.SMTP_SSL("smtp.gmail.com",465) as smtp:

        smtp.login(

            sender_email,

            sender_password

        )

        smtp.send_message(message)