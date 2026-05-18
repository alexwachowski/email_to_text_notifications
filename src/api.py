import os
from dotenv import load_dotenv
import requests

load_dotenv()

USER_ID = os.getenv("USER_ID")
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
REFRESH_TOKEN = os.getenv("REFRESH_TOKEN")
PROJECT_ID = os.getenv("PROJECT_ID")

def get_access_token():
    url = "https://oauth2.googleapis.com/token"

    data = {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "refresh_token": REFRESH_TOKEN,
        "grant_type": "refresh_token"
    }

    response = requests.post(url, data=data)
    return response.json()["access_token"]

access_token = get_access_token()

url = "https://gmail.googleapis.com/gmail/v1/users/me/watch"

headers = {
    "Authorization": f"Bearer {access_token}",
    "Content-Type": "application/json"
}

data = {
    "topicName": PROJECT_ID,
    "labelIds": ["INBOX"]
}

response = requests.post(url, headers=headers, json=data)

print(response.status_code)
print(response.json())

# URL = f"https://gmail.googleapis.com/gmail/v1/users/{USER_ID}/profile"

# response = requests.get(URL)
# print(response)