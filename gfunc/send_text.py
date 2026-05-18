import requests
import base64
from email.mime.text import MIMEText


def send_sms(access_token, to_email, subject, body):

    message = MIMEText(body)

    message["to"] = to_email
    message["subject"] = subject

    raw_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    url = "https://gmail.googleapis.com/gmail/v1/users/me/messages/send"

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    data = {
        "raw": raw_message
    }

    response = requests.post(
        url,
        headers=headers,
        json=data
    )

    print("send email response:", response.json())