import os
import base64
import json
import hashlib
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend

MASTER_FILE = 'master.key'

def master_password_exists():
    return os.path.exists(MASTER_FILE)

def create_master_password(password):
    """Create and store master password"""
    salt = os.urandom(16)

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=480000,
        backend=default_backend()
    )

    key = base64.urlsafe_b64encode(kdf.derive(password.encode()))

    data = {
        "salt": base64.b64encode(salt).decode(),
        "key": key.decode()
    }

    with open(MASTER_FILE, "w") as f:
        json.dump(data, f)


def verify_master_password(password):
    """Verify the master password"""
    if not master_password_exists():
        return False

    with open(MASTER_FILE, "r") as f:
        data = json.load(f)

    salt = base64.b64decode(data["salt"])
    stored_key = data["key"]

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=480000,
        backend=default_backend()
    )

    try:
        key = base64.urlsafe_b64encode(kdf.derive(password.encode())).decode()
        return key == stored_key
    except Exception:
        return False


def get_encryption_key(password):
    """Derive the encryption key from master password"""
    if not master_password_exists():
        raise Exception("Master password not set")

    with open(MASTER_FILE, "r") as f:
        data = json.load(f)

    salt = base64.b64decode(data["salt"])

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=480000,
        backend=default_backend()
    )

    derived_key = kdf.derive(password.encode())
    encryption_key = base64.urlsafe_b64encode(derived_key)
    
    return encryption_key
