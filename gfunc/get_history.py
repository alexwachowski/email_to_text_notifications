import requests
def get_history(access_token, start_history_id):
    print("inside get_history")

    url = "https://gmail.googleapis.com/gmail/v1/users/me/history"

    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    params = {
        "startHistoryId": start_history_id
    }

    response = requests.get(url, headers=headers, params=params)
    return response.json()
