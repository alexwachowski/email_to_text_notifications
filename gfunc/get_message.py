import requests

def get_message(access_token, msg_id):

    url = f"https://gmail.googleapis.com/gmail/v1/users/me/messages/{msg_id}"

    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    params = {
        "format": "metadata",
        "metadataHeaders": ["From", "Subject"]
    }

    response = requests.get(url, headers=headers, params=params)
    return response.json()