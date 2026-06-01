from cryptography.fernet import Fernet
import os

KEY_FILE = "secret.key"

# Global cipher instance
_cipher = None


def generate_key(password_key=None):
    """Generate a new encryption key"""
    if password_key:
        # Use provided key (from master password)
        key = password_key
    else:
        # Generate random key
        key = Fernet.generate_key()
    
    with open(KEY_FILE, "wb") as key_file:
        key_file.write(key)
    return key


def load_key():
    """Load the encryption key from file"""
    if not os.path.exists(KEY_FILE):
        return None
    
    with open(KEY_FILE, "rb") as key_file:
        return key_file.read()


def initialize_cipher(encryption_key):
    """Initialize the cipher with the given key"""
    global _cipher
    try:
        _cipher = Fernet(encryption_key)
    except Exception as e:
        raise Exception(f"Failed to initialize cipher: {str(e)}")


def get_cipher():
    """Get the current cipher instance"""
    global _cipher
    if _cipher is None:
        raise Exception("Cipher not initialized. Call initialize_cipher() first.")
    return _cipher


def encrypt_password(password: str) -> str:
    """Encrypt a password using the initialized cipher"""
    try:
        cipher = get_cipher()
        encrypted = cipher.encrypt(password.encode())
        return encrypted.decode()
    except Exception as e:
        raise Exception(f"Encryption failed: {str(e)}")


def decrypt_password(encrypted_password: str) -> str:
    """Decrypt a password using the initialized cipher"""
    try:
        cipher = get_cipher()
        decrypted = cipher.decrypt(encrypted_password.encode())
        return decrypted.decode()
    except Exception as e:
        raise Exception(f"Decryption failed: {str(e)}")
