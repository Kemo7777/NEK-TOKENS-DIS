import json
import os

DATA_FILE = "data/tokens.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        os.makedirs("data", exist_ok=True)
        return []
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_entry(user_id, email, password, token):
    data = load_data()
    data.append({
        "discord_user_id": str(user_id),
        "email": email,
        "password": password,
        "token": token
    })
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)
