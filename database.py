import json
import os

VAULT_FILE = "vault.json"


def load_vault():
    if not os.path.exists(VAULT_FILE):
        return []

    with open(VAULT_FILE, "r") as f:
        return json.load(f)


def save_vault(data):
    with open(VAULT_FILE, "w") as f:
        json.dump(data, f, indent=4)


def add_entry(website, encrypted_password):
    data = load_vault()

    data.append({
        "website": website,
        "password": encrypted_password
    })

    save_vault(data)


def update_entry(index, website, encrypted_password):
    data = load_vault()

    data[index] = {
        "website": website,
        "password": encrypted_password
    }

    save_vault(data)


def delete_entry(index):
    data = load_vault()

    if 0 <= index < len(data):
        data.pop(index)

    save_vault(data)
