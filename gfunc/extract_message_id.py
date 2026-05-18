def extract_message_ids(history_response):
    message_ids = []

    for record in history_response.get("history", []):
        for msg in record.get("messagesAdded", []):
            message_ids.append(msg["message"]["id"])

    return message_ids