from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.exceptions import InvalidSignature
import base64
import binascii
import hashlib
import json
from address import Address

class Account:
    
    def __init__(self, user):
        self._prk = ''
        self._puk = ''
        self._user = user
        self._address = ''
        self._create()

    @property
    def address(self):
        return self._address

    @property
    def puk(self):
        return self._puk

    def _create(self):
        # creating private key
        self._prk = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048
        )

        # Get pem of private key
        private_pem = self._prk.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        )

        # Storing private key in file
        #f = open(self._user+"-private.pem", "w")
        #f.write(private_pem.decode())
        #f.close()

        # Creating public key
        self._puk = self._prk.public_key()

        public_pem = self._puk.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )

        #f = open(self._user+"-public.pem", "w")
        #f.write(public_pem.decode())
        #f.close()

        public_key = public_pem.replace(b"-----BEGIN PUBLIC KEY-----\n", b"").replace(b"\n-----END PUBLIC KEY-----\n", b"")
        
        self._address=Address.create(public_key.hex())

    def create_signature(self, trnx_obj):
        transaction_content = trnx_obj.get_transaction_content()
        digest=json.dumps(transaction_content).encode('utf-8')

        digitally_signature = self._prk.sign(
            digest,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        trnx_obj.signature = binascii.hexlify(digitally_signature).decode("utf-8")
  







