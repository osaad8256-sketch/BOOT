import requests
import json

def check_slots(token, api_url):
    headers = {
        "Authorization": f"Bearer {token}",
        "User-Agent": "Mozilla/5.0",
        "Accept": "application/json"
    }

    try:
        response = requests.get(api_url, headers=headers, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if len(data) > 0:
                return {"status": "success", "slots": data[:5]}
            else:
                return {"status": "empty", "message": "مفيش مواعيد"}
        else:
            return {"status": "error", "message": f"Error {response.status_code}"}
    except Exception as e:
        return {"status": "error", "message": str(e)}