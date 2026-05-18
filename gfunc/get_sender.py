def get_sender(message):
    headers = message.get("payload", {}).get("headers", [])

    for header in headers:
        if header["name"] == "From":
            return header["value"]

    return None