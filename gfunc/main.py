import base64
import functions_framework
import os
import json
from extract_message_id import extract_message_ids
from get_token import get_access_token
from filter_and_text import should_notify
from get_history import get_history
from get_message import get_message
from get_sender import get_sender
from send_text import send_sms

# Triggered from a message on a Cloud Pub/Sub topic.
@functions_framework.cloud_event
def hello_pubsub(cloud_event):
    decoded = base64.b64decode(cloud_event.data["message"]["data"])
    decoded_str = decoded.decode("utf-8")
    payload = json.loads(decoded_str)
    new_history_id = payload.get("historyId")
    last_history_id = os.getenv("HISTORY_ID")
    print("last_history_id: ", last_history_id)
    handle_email_event(last_history_id)
    os.environ["HISTORY_ID"]=f"{new_history_id}"
    print("new_history_id: ",os.getenv("HISTORY_ID"))





def handle_email_event(history_id):
    print("inside handle_email_event")
    access_token = get_access_token()

    print("access_token: ", access_token)
    history = get_history(access_token, history_id)
    print("history: ", history)

    message_ids = extract_message_ids(history)

    

    for msg_id in message_ids:
        message = get_message(access_token, msg_id)
        sender = get_sender(message)

        print("Sender:", sender)

        if sender and should_notify(sender):
            send_sms(access_token, 
            "8173434959@vtext.com",
            "",
            "Notification from Startplaying")
