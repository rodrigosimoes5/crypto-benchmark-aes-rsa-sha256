import os
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.backends import default_backend

# Constants
KEY_SIZE = 2048  # RSA key size (2048 bits)
INPUT_DIR = "generated_files"
OUTPUT_DIR = "encrypted_files"


os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_rsa_key():
    """Generate RSA private and public keys."""
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=KEY_SIZE,
        backend=default_backend()
    )
    public_key = private_key.public_key()
    return private_key, public_key

def rsa_encrypt(data, public_key):
    """Encrypts data using RSA without padding."""
    max_size = (KEY_SIZE // 8) - 11  # Adjust to fit data without padding
    if len(data) > max_size:
        raise ValueError(f"Data too large to encrypt with this RSA key ({max_size} bytes max)")

    data_int = int.from_bytes(data, byteorder='big')
    encrypted_int = pow(data_int, public_key.public_numbers().e, public_key.public_numbers().n)
    encrypted_data = encrypted_int.to_bytes((encrypted_int.bit_length() + 7) // 8, byteorder='big')
    return encrypted_data

def rsa_decrypt(encrypted_data, private_key):
    """Decrypts data using RSA without padding."""
    encrypted_int = int.from_bytes(encrypted_data, byteorder='big')
    decrypted_int = pow(encrypted_int, private_key.private_numbers().d, private_key.public_key().public_numbers().n)
    decrypted_data = decrypted_int.to_bytes((decrypted_int.bit_length() + 7) // 8, byteorder='big')
    return decrypted_data