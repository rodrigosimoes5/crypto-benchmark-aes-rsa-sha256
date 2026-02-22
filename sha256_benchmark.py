from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend


def sha256_hash(data):
    """Computes the SHA-256 hash of the given data."""
    digest = hashes.Hash(hashes.SHA256(), backend=default_backend())
    digest.update(data)
    return digest.finalize()