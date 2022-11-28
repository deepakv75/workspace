from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.serialization import load_pem_public_key, load_pem_private_key
import json


# - Bob received the  message which is digitially signed by Alice 
# - private key and message encrypt with Bob public key
# Bob <------------ Alice 
# digitally signature <---------- Alice public key
# decrypt message <--------- Bob private key

# Reading Alice public key
f = open("alice-public.pem", "r")
public_key=f.read()
f.close()
public_key = public_key.encode()
alice_public_key=load_pem_public_key(public_key)

# Reading Deepak public key
f = open("deepak-public.pem", "r")
public_key=f.read()
f.close()
public_key = public_key.encode()
deepak_public_key=load_pem_public_key(public_key)

# Reading Bob private key
f = open("bob-private.pem", "r")
private_key=f.read()
f.close()
private_key = private_key.encode()
bob_private_key=load_pem_private_key(private_key, None)

# Reading message from file
f = open("message", "r")
msg=eval(f.read())
f.close()

try:

    alice_public_key.verify(
        msg['sig'],
        msg['message'],
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    print(f'Message Verified\n\n')

    decrypted_message = bob_private_key.decrypt(
        msg['message'],
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    print(f'Decrypted message: {decrypted_message}\n\n')

except InvalidSignature:
   print(f'Invalid Signature\n\n') 


print(f'--Failed Scenerio---\n\n') 
try:

    deepak_public_key.verify(
        msg['sig'],
        msg['message'],
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    print(f'Message Verified\n\n')

    decrypted_message = bob_private_key.decrypt(
        msg['message'],
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    print(f'Decrypted message: {decrypted_message}\n\n')

except InvalidSignature:
   print(f'Invalid Signature\n\n') 


