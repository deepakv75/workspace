from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes


# Generating the private/public key pair
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)
# Assigning the public key from the pair
public_key = private_key.public_key()


# Serializing the private key data to show what the file pem data looks like
private_pem = private_key.private_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PrivateFormat.PKCS8,
    encryption_algorithm=serialization.NoEncryption()
)
print(f'Private key data:\n{private_pem}\n\n')

# Serializing the public key data to show what the file pem data looks like
public_pem = public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)
print(f'Public key data:\n{public_pem}\n\n')


orig_message = b'The quick brown fox jumps over the lazy dog'
print(f'Original Message: {orig_message}\n\n')

# Encrypting the original message using the public key
encrypted_message = public_key.encrypt(
    orig_message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)
print(f'Encrypted message: {encrypted_message}\n\n')


# Decrypting the original message using the private key
decrypted_message = private_key.decrypt(
    encrypted_message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)
print(f'Decrypted message: {decrypted_message}\n\n')

# Creating a different private/public key pair
another_private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

# Trying to decrypt the original encrypted message using a different private key
decrypted_message = another_private_key.decrypt(
    encrypted_message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)