from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend
import os
import base64

# Configuration (Load from secure environment variables in Prod)
# Key must be 32 bytes for AES-256
ENCRYPTION_KEY = b"01234567890123456789012345678901" 

class AESCipher:
    """
    AES-256 Encryption utility for sensitive data storage (e.g., Owner Name, Address).
    Compliant with IT Act for sensitive personal data protection.
    """
    
    @staticmethod
    def encrypt(data: str) -> str:
        if not data:
            return ""
        
        # Generate a random 16-byte IV
        iv = os.urandom(16)
        
        cipher = Cipher(algorithms.AES(ENCRYPTION_KEY), modes.CBC(iv), backend=default_backend())
        encryptor = cipher.encryptor()
        
        # Pad data to be multiple of block size (128 bits)
        padder = padding.PKCS7(128).padder()
        padded_data = padder.update(data.encode()) + padder.finalize()
        
        ciphertext = encryptor.update(padded_data) + encryptor.finalize()
        
        # Return IV + Ciphertext encoded in Base64
        return base64.b64encode(iv + ciphertext).decode('utf-8')

    @staticmethod
    def decrypt(encrypted_data: str) -> str:
        if not encrypted_data:
            return ""
            
        try:
            decoded = base64.b64decode(encrypted_data)
            iv = decoded[:16]
            ciphertext = decoded[16:]
            
            cipher = Cipher(algorithms.AES(ENCRYPTION_KEY), modes.CBC(iv), backend=default_backend())
            decryptor = cipher.decryptor()
            
            padded_data = decryptor.update(ciphertext) + decryptor.finalize()
            
            unpadder = padding.PKCS7(128).unpadder()
            data = unpadder.update(padded_data) + unpadder.finalize()
            
            return data.decode('utf-8')
        except Exception:
            # Return generic error or log security event
            return "[DECRYPTION_FAILED]"
