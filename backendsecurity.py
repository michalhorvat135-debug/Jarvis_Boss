# ============================================================================
# JARVIS BACKEND - SECURITY MODULE
# Ověření přístupu, šifrování a jednoduchý firewall
# ============================================================================

import hashlib
import base64
from cryptography.fernet import Fernet
from backend.utils import log_event, verify_pin

# ------------------------------------------------------------
# 🔑 Generátor šifrovacího klíče
# ------------------------------------------------------------
def generate_key():
    return Fernet.generate_key()

# ------------------------------------------------------------
# 🔒 Šifrování a dešifrování zpráv
# ------------------------------------------------------------
class Encryptor:
    def __init__(self, key=None):
        self.key = key or Fernet.generate_key()
        self.fernet = Fernet(self.key)

    def encrypt(self, text: str) -> str:
        token = self.fernet.encrypt(text.encode("utf-8"))
        return token.decode("utf-8")

    def decrypt(self, token: str) -> str:
        try:
            return self.fernet.decrypt(token.encode("utf-8")).decode("utf-8")
        except Exception as e:
            log_event("SECURITY", f"Decryption failed: {e}")
            return ""

# ------------------------------------------------------------
# 🛡️ Ověření PINu
# ------------------------------------------------------------
def check_access(pin: str) -> bool:
    return verify_pin(pin)

# ------------------------------------------------------------
# Rychlý test
# ------------------------------------------------------------
if __name__ == "__main__":
    log_event("SECURITY", "Test šifrování začíná")
    enc = Encryptor()
    token = enc.encrypt("tajná zpráva")
    print("Encrypted:", token)
    print("Decrypted:", enc.decrypt(token))
    print("PIN 2580:", check_access("2580"))
    print("PIN 1234:", check_access("1234"))