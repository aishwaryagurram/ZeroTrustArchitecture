# encryptor.py
from Crypto.Cipher import AES
import base64
import os

def encrypt_data(data, key):
    cipher = AES.new(key, AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(data.encode())
    return base64.b64encode(cipher.nonce + tag + ciphertext).decode()

def generate_key():
    return os.urandom(16)  # 128-bit key
