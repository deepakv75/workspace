from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.serialization import load_pem_public_key, load_pem_private_key
import json


# - Alice creating message which is digitially signed by Alice 
# - private key and message encrypt with Bob public key
# Alice ------------> BOB 
# digitally signature <---------- Alice private key
# encrypt message <--------- Bob public key

# Reading Alice private key
f = open("alice-private.pem", "r")
private_key=f.read()
f.close()
private_key = private_key.encode()
alice_private_key=load_pem_private_key(private_key,None)

# Reading Bob public key
f = open("bob-public.pem", "r")
public_key=f.read()
f.close()
public_key = public_key.encode()
bob_public_key=load_pem_public_key(public_key)

orig_message = b'The quick brown fox jumps over the lazy dog'
print(f'Original Message: {orig_message}\n\n')

# Encrypting the digitally signed message using the Bob public key
encrypted_message = bob_public_key.encrypt(
    orig_message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)
print(f'Encrypted message: {encrypted_message}\n\n')

# Digitally signing the original message using the Alice private key
digitally_signature = alice_private_key.sign(
    encrypted_message,
    padding.PSS(
         mgf=padding.MGF1(hashes.SHA256()),
         salt_length=padding.PSS.MAX_LENGTH
     ),
     hashes.SHA256()
)
print(f'Digitally Signed Encrypted message: {digitally_signature}\n\n')

msg = {
        'sig' : digitally_signature,
        'message' : encrypted_message
    }

# Reading Bob public key
f = open("message", "w")
f.write(str(msg))
f.close()
