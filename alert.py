import smtplib
from config import TWILIO_WHATSAPP_FROM, OWNER_WHATSAPP

from email.message import EmailMessage
from twilio.rest import Client
from config import (
    EMAIL_SENDER, EMAIL_PASSWORD, EMAIL_RECEIVER,
    TWILIO_SID, TWILIO_TOKEN, TWILIO_PHONE, OWNER_PHONE
)


def send_email(images, message):
    msg = EmailMessage()
    msg["Subject"] = "⚠️ Intruder Alert"
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER
    msg.set_content(message)

    for img_path in images:
        with open(img_path, "rb") as f:
            img_data = f.read()
            msg.add_attachment(img_data, maintype="image", subtype="jpeg", filename=img_path.split("/")[-1])

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(EMAIL_SENDER, EMAIL_PASSWORD)
        smtp.send_message(msg)

def send_sms(message):
    print("[DEBUG] Sending WhatsApp alert")

    client = Client(TWILIO_SID, TWILIO_TOKEN)

    msg = client.messages.create(
        body=message,
        from_=TWILIO_WHATSAPP_FROM,
        to=OWNER_WHATSAPP
    )

    print("[DEBUG] WhatsApp SID:", msg.sid)
