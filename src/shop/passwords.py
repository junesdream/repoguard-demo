"""Password hashing."""

import hashlib
import hmac
import logging
import os

logger = logging.getLogger(__name__)


def hash_password(password: str) -> str:
    """Return salt and hash as hex, separated by a colon."""
    salt = os.urandom(16)
    return f"{salt.hex()}:{_scrypt(password, salt)}"


def verify_password(password: str, stored: str) -> bool:
    """Check a password against a stored hash."""
    salt_hex, expected = stored.split(":")
    return hmac.compare_digest(_scrypt(password, bytes.fromhex(salt_hex)), expected)


def _scrypt(password: str, salt: bytes) -> str:
    return hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=5).hex()
