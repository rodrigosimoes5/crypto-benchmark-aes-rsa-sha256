import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

# Constants
KEY = os.urandom(32)  # 256-bit AES Key
NONCE = os.urandom(16)  # 128-bit Nonce for CTR mode
INPUT_DIR = "generated_files"
OUTPUT_DIR = "encrypted_files"


os.makedirs(OUTPUT_DIR, exist_ok=True)

def aes_encrypt(data, key, nonce):
    """Encrypts data using AES-256 in CTR mode (no padding, any size allowed)."""
    cipher = Cipher(algorithms.AES(key), modes.CTR(nonce), backend=default_backend())
    encryptor = cipher.encryptor()
    return encryptor.update(data) + encryptor.finalize()

def aes_decrypt(encrypted_data, key, nonce):
    """Decrypts data using AES-256 in CTR mode."""
    cipher = Cipher(algorithms.AES(key), modes.CTR(nonce), backend=default_backend())
    decryptor = cipher.decryptor()
    return decryptor.update(encrypted_data) + decryptor.finalize()
