
import os
import json
import base64
import secrets

from argon2.low_level import hash_secret_raw, Type
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag


# Configurações criptográficas
VERSION = 1
SALT_SIZE = 16
NONCE_SIZE = 12
KEY_SIZE = 32

ARGON2_TIME = 3
ARGON2_MEMORY = 65536  # 64 MiB
ARGON2_PARALLELISM = 2

AAD = b"ENIGMA-MODERNA:v1"


def derive_key(password, salt):
    """Deriva uma chave de 256 bits usando Argon2id."""

    if not isinstance(password, str) or not password:
        raise ValueError("A senha nao pode estar vazia.")

    return hash_secret_raw(
        secret=password.encode("utf-8"),
        salt=salt,
        time_cost=ARGON2_TIME,
        memory_cost=ARGON2_MEMORY,
        parallelism=ARGON2_PARALLELISM,
        hash_len=KEY_SIZE,
        type=Type.ID
    )


def encrypt_message(message, password):
    """Criptografa uma mensagem usando AES-256-GCM."""

    if not isinstance(message, str):
        raise ValueError("A mensagem deve ser um texto.")

    salt = secrets.token_bytes(SALT_SIZE)
    nonce = secrets.token_bytes(NONCE_SIZE)

    key = derive_key(password, salt)

    aes = AESGCM(key)

    ciphertext = aes.encrypt(
        nonce,
        message.encode("utf-8"),
        AAD
    )

    package = {
        "version": VERSION,
        "salt": base64.b64encode(salt).decode("ascii"),
        "nonce": base64.b64encode(nonce).decode("ascii"),
        "ciphertext": base64.b64encode(ciphertext).decode("ascii")
    }

    serialized = json.dumps(
        package,
        separators=(",", ":")
    ).encode("utf-8")

    return base64.b64encode(serialized).decode("ascii")


def decrypt_message(encrypted_message, password):
    """Descriptografa e verifica a autenticidade da mensagem."""

    try:
        serialized = base64.b64decode(
            encrypted_message,
            validate=True
        )

        package = json.loads(serialized.decode("utf-8"))

        if package["version"] != VERSION:
            raise ValueError("Versao de mensagem nao suportada.")

        salt = base64.b64decode(package["salt"], validate=True)
        nonce = base64.b64decode(package["nonce"], validate=True)
        ciphertext = base64.b64decode(
            package["ciphertext"],
            validate=True
        )

        if len(salt) != SALT_SIZE:
            raise ValueError("Salt invalido.")

        if len(nonce) != NONCE_SIZE:
            raise ValueError("Nonce invalido.")

        if len(ciphertext) < 16:
            raise ValueError("Mensagem criptografada invalida.")

        key = derive_key(password, salt)

        aes = AESGCM(key)

        plaintext = aes.decrypt(
            nonce,
            ciphertext,
            AAD
        )

        return plaintext.decode("utf-8")

    except InvalidTag:
        raise ValueError(
            "Senha incorreta ou mensagem adulterada."
        ) from None

    except (KeyError, TypeError, UnicodeDecodeError,
            json.JSONDecodeError, base64.binascii.Error):
        raise ValueError(
            "Formato de mensagem invalido."
        ) from None
