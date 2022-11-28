from cryptography.hazmat.primitives.asymmetric import ec, utils
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.exceptions import InvalidSignature
import base64


# - Create digital signature with Alice private key
# - Encrypt the orginal message with Bob public key
# - Alice Send the signature and encrypt message to Bob
# - Bob decrypt the encrypted message with Bob private key
# - Bob verify the signature with Alice public key

# This is using verify() method of public key to verify the signature

# (Valid paddings for signatures are PSS and PKCS1v15. PSS is 
# the recommended choice for any new protocols or applications, PKCS1v15 
# should only be used to support legacy protocols)

# ---------- Success Scenerio ----------------

print(f'--Success Scenerio---\n\n') 

# Generating Alice Public / Private

# Generating the private/public key pair
alice_private_key = ec.generate_private_key(
    ec.SECP256K1()
)
# Assigning the public key from the pair
alice_public_key = alice_private_key.public_key()


# Generating Bob Public / Private

# Generating the private/public key pair
bob_private_key = ec.generate_private_key(
    ec.SECP256K1()
)
# Assigning the public key from the pair
bob_public_key = bob_private_key.public_key()

# Generating the private/public key pair
deepak_private_key = ec.generate_private_key(
    ec.SECP256K1()
)
# Assigning the public key from the pair
deepak_public_key = deepak_private_key.public_key()


orig_message = b'The quick brown fox jumps over the lazy dog'
print(f'Original Message: {orig_message}\n\n')

# Alice is sending message to Bob

# 2. Digitally Sign Encrypted message with Alice private key 

# Digitally signing the original message using the Alice private key
digitally_signature = alice_private_key.sign(
    orig_message,
    ec.ECDSA(hashes.SHA256())
)
print(f'Digitally Signed message: {base64.b64encode(digitally_signature).decode("ascii")}\n\n')


# 4. Verify the  signature using Alice public key

# Verify the signature  using the Alice public key
try:

    decrypted_message = alice_public_key.verify(
        digitally_signature,
        orig_message,
        ec.ECDSA(hashes.SHA256())
    )
    print(f'Message Verified\n\n')

except InvalidSignature:
   print(f'Invalid Signature\n\n')  


print(f'--Failed Scenerio---\n\n') 
