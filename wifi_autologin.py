import time
import requests

LOGIN_URL = "http://phc.prontonetworks.com/cgi-bin/authlogin?URI=http://example.com"

PAYLOAD = {
    "userId": "VIT_USER",
    "password": "VIT_PASS",
    "serviceName": "ProntoAuthentication",
    "Submit22": "Login",
}

def is_online():
    try:
        r = requests.get("http://clients3.google.com/generate_204", timeout=3)
        return r.status_code == 204
    except requests.RequestException:
        return False

while True:
    if not is_online():
        print("Disconnected. Attempting auto-login...")
        try:
            res = requests.post(LOGIN_URL, data=PAYLOAD, timeout=5)
            print(f"Login request sent (Status: {res.status_code})")
        except Exception as e:
            print(f"Login failed: {e}")
    time.sleep(15)