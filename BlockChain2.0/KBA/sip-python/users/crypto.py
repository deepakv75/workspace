from Crypto.Cipher import AES
from django.core import signing

class MarketplaceOwnerCrypto():
  
    def encryptstring(input_string):        
        return signing.dumps(input_string)

    def decryptstring(decrypted_string):
        return signing.loads(decrypted_string)

class UserCrypto():
  
    def encryptstring(input_string):        
        return signing.dumps(input_string)

    def decryptstring(decrypted_string):
        return signing.loads(decrypted_string)
