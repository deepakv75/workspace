from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.exceptions import InvalidSignature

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
alice_private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)
# Assigning the public key from the pair
alice_public_key = alice_private_key.public_key()


# Generating Bob Public / Private

# Generating the private/public key pair
bob_private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)
# Assigning the public key from the pair
bob_public_key = bob_private_key.public_key()


orig_message = b'The quick brown fox jumps over the lazy dog'
print(f'Original Message: {orig_message}\n\n')

# Alice is sending message to Bob

# 1. Digitally Sign message with Alice private key 

# Digitally signing the original message using the Alice private key
digitally_signature = alice_private_key.sign(
    orig_message,
    padding.PSS(
         mgf=padding.MGF1(hashes.SHA256()),
         salt_length=padding.PSS.MAX_LENGTH
     ),
     hashes.SHA256()
)
print(f'Digitally Signed message: {digitally_signature}\n\n')

# 2. Encrypt digitally signed message using Bob public key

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

# 3. Decrypt the encrypted message using Bob Private key

# Decrypting the encrypted message using the Bob private key
decrypted_message = bob_private_key.decrypt(
    encrypted_message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)
print(f'Decrypted message: {decrypted_message}\n\n')

# 4. Verify the  signature using Alice Private key

# Verify the signature  using the Alice public key
try:

    decrypted_message = alice_public_key.verify(
        digitally_signature,
        decrypted_message,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    print(f'Decrypted message: {decrypted_message}\n\n')
    print(f'Message Verified\n\n')
except InvalidSignature:
   print(f'Invalid Signature\n\n')    

# ---------- Failed Scenerio ----------------

# - Create digital signature with Deepak private key
# - Encrypt the orginal message with Bob public key
# - Alice Send the signature and encrypt message to Bob
# - Bob decrypt the encrypted message with Bob private key
# - Bob verify the signature with Alice public key (it get failed)

print(f'--Failed Scenerio---\n\n') 

# Generating Alice Public / Private

# Generating the private/public key pair
deepak_private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)
# Assigning the public key from the pair
deepak_public_key = deepak_private_key.public_key()


# Generating Bob Public / Private

# Generating the private/public key pair
bob_private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)
# Assigning the public key from the pair
bob_public_key = bob_private_key.public_key()


orig_message = b'The quick brown fox jumps over the lazy dog'
print(f'Original Message: {orig_message}\n\n')

# Alice is sending message to Bob

# 1. Digitally Sign message with Alice private key 

# Digitally signing the original message using the Alice private key
digitally_signature = deepak_private_key.sign(
    orig_message,
    padding.PSS(
         mgf=padding.MGF1(hashes.SHA256()),
         salt_length=padding.PSS.MAX_LENGTH
     ),
     hashes.SHA256()
)
print(f'Digitally Signed message: {digitally_signature}\n\n')

# 2. Encrypt digitally signed message using Bob public key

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

# 3. Decrypt the encrypted message using Bob Private key

# Decrypting the encrypted message using the Bob private key
decrypted_message = bob_private_key.decrypt(
    encrypted_message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)
print(f'Decrypted message: {decrypted_message}\n\n')

# 4. Verify the  signature using Alice Private key

# Verify the signature  using the Alice public key
try:

    alice_public_key.verify(
        digitally_signature,
        decrypted_message,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    print(f'Decrypted message: {decrypted_message}\n\n')
    print(f'Message Verified\n\n')
except InvalidSignature:
   print(f'Invalid Signature\n\n')  