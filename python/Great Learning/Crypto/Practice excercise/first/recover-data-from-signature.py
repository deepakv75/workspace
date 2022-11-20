from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.exceptions import InvalidSignature, UnsupportedAlgorithm

# signing and recovering the orgiginal message in binary

# - Create digital signature with Alice private key
# - Encrypt the orginal message with Bob public key
# - Alice Send the signature and encrypt message to Bob
# - Bob decrypt the encrypted message with Bob private key
# - Bob verify the signature with Alice public key by taking out
# - digest(HASH) of the orginal message from signature and compairing 
# - it with the HASH of the message sent to BOB


# This is using recover_data_from_signature() method of public key to 
# verify the signature

# Recovery is only supported with some of the padding types. 
# (Currently only with PKCS1v15). Recovers the signed data from the signature. 
# The data typically contains the digest of the original message string. 
# The padding and algorithm parameters must match the ones used when the 
# signature was created for the recovery to succeed.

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
    padding.PKCS1v15(),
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

    # Recovers the signed data from the signature. 
    # The data typically contains the digest of the original message string.
    # message_digest is the hash of the message for example digest = hashes.Hash(hashes.SHA256())
    # refer https://cryptography.io/en/latest/hazmat/primitives/cryptographic-hashes/

    message_digest = alice_public_key.recover_data_from_signature(
        digitally_signature,
        padding.PKCS1v15(),
        hashes.SHA256()
    )
    #print(f'Message digest (HASH): {message_digest}\n\n')

    digest = hashes.Hash(hashes.SHA256())
    digest.update(decrypted_message)
    decrypted_message_digest=digest.finalize()
    #print(f'Message digest (HASH): {decrypted_message_digest}\n\n')
    
    if (decrypted_message_digest == message_digest):
        print(f'Decrypted message: {decrypted_message}\n\n')
        print(f'Message Verified\n\n')

except InvalidSignature:
   print(f'Invalid Signature\n\n')
except UnsupportedAlgorithm:
   print(f'UnsupportedAlgorithm in Signature\n\n')     

# ---------- Failed Scenerio ----------------

# - Create digital signature with Alice private key
# - Encrypt the orginal message with Bob public key
# - Alice Send the signature and encrypt message to Bob
# - Bob decrypt the encrypted message with Bob private key
# - Bob verify the signature with Alice public key by taking out
# - digest(HASH) of the orginal message from signature and compairing 
# - it with the HASH of the message sent to BOB


# This is using recover_data_from_signature() method of public key to 
# verify the signature

# Recovery is only supported with some of the padding types. 
# (Currently only with PKCS1v15). Recovers the signed data from the signature. 
# The data typically contains the digest of the original message string. 
# The padding and algorithm parameters must match the ones used when the 
# signature was created for the recovery to succeed. 
# it will be failed coz I am trying to use deepak public key to get the
# digest of the orginal message from signature.. it will print Invalid
# signature

# ---------- Failed Scenerio ----------------

print(f'--Failed Scenerio---\n\n') 

# Generating Alice Public / Private

# Generating the private/public key pair
deepak_private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)
# Assigning the public key from the pair
deepak_public_key = deepak_private_key.public_key()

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
    padding.PKCS1v15(),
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

    # Recovers the signed data from the signature. 
    # The data typically contains the digest of the original message string.
    # message_digest is the hash of the message for example digest = hashes.Hash(hashes.SHA256())
    # refer https://cryptography.io/en/latest/hazmat/primitives/cryptographic-hashes/

    message_digest = deepak_public_key.recover_data_from_signature(
        digitally_signature,
        padding.PKCS1v15(),
        hashes.SHA256()
    )
    #print(f'Message digest (HASH): {message_digest}\n\n')

    digest = hashes.Hash(hashes.SHA256())
    digest.update(decrypted_message)
    decrypted_message_digest=digest.finalize()
    #print(f'Message digest (HASH): {decrypted_message_digest}\n\n')
    
    if (decrypted_message_digest == message_digest):
        print(f'Decrypted message: {decrypted_message}\n\n')
        print(f'Message Verified\n\n')

except InvalidSignature:
   print(f'Invalid Signature\n\n')
except UnsupportedAlgorithm:
   print(f'UnsupportedAlgorithm in Signature\n\n') 

