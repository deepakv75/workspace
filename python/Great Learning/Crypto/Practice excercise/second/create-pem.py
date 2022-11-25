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

# ---------- PEM CREATION ----------------

print(f'--Creating pem files for Alice and Bob---\n\n') 

#  ------------ Generating Alice Public / Private

# Generating the private/public key pair
alice_private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

# Serializing the private key data to show what the file pem data looks like
private_pem = alice_private_key.private_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PrivateFormat.PKCS8,
    encryption_algorithm=serialization.NoEncryption()
)
#print(f'Private key data:\n{private_pem}\n\n')

f = open("alice-private.pem", "w")
f.write(private_pem.decode())
f.close()


# Assigning the public key from the pair
alice_public_key = alice_private_key.public_key()

# Serializing the private key data to show what the file pem data looks like
public_pem = alice_public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)
#print(f'Private key data:\n{public_pem}\n\n')

f = open("alice-public.pem", "w")
f.write(public_pem.decode())
f.close()

print(f'Created pem for Alice\n\n')

#  ------------ Generating Bob Public / Private

# Generating the private/public key pair
bob_private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

# Serializing the private key data to show what the file pem data looks like
private_pem = bob_private_key.private_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PrivateFormat.PKCS8,
    encryption_algorithm=serialization.NoEncryption()
)
#print(f'Private key data:\n{private_pem}\n\n')

f = open("bob-private.pem", "w")
f.write(private_pem.decode())
f.close()

# Assigning the public key from the pair
bob_public_key = bob_private_key.public_key()

# Serializing the private key data to show what the file pem data looks like
public_pem = bob_public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)
#print(f'Private key data:\n{public_pem}\n\n')

f = open("bob-public.pem", "w")
f.write(public_pem.decode())
f.close()

print(f'Created pem for Bob\n\n')

# ------------ Generating Deepak Public / Private

# Generating the private/public key pair
deepak_private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

# Serializing the private key data to show what the file pem data looks like
private_pem = deepak_private_key.private_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PrivateFormat.PKCS8,
    encryption_algorithm=serialization.NoEncryption()
)
#print(f'Private key data:\n{private_pem}\n\n')

f = open("deepak-private.pem", "w")
f.write(private_pem.decode())
f.close()

# Assigning the public key from the pair
deepak_public_key =deepak_private_key.public_key()

# Serializing the private key data to show what the file pem data looks like
public_pem = deepak_public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)
#print(f'Private key data:\n{public_pem}\n\n')

f = open("deepak-public.pem", "w")
f.write(public_pem.decode())
f.close()

print(f'Created pem for Deepak\n\n')

print(f'--Fininshed creating pem files for Alice and Bob---\n\n')

# ---------- PEM CREATION ----------------
