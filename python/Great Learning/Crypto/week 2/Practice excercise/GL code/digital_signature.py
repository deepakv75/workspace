from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.exceptions import InvalidSignature

def generate_keys():
    private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048
    )

    public_key = private_key.public_key()
    return private_key, public_key

def sign_message(private_key, message):
    signature = private_key.sign(
    message.encode(),
    padding.PSS(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PSS.MAX_LENGTH
    ),
    hashes.SHA256()
)
    return signature

def verify_message(public_key, message, signature):
    try:
        result = public_key.verify(
            signature,
            message.encode(),
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        return result
    except InvalidSignature as e:
        return e
    

if __name__ == "__main__":
    
    message_for_Bob = "This message from Alice to Bob will be digitally signed and shared with Bob"

    # Generate keys for Alice
    alice_private_key, alice_public_key = generate_keys()

    # Message Signing by Alice
    alice_signature = sign_message(alice_private_key, message_for_Bob)

    # Message verification by Bob when the message is correct
    result = verify_message(alice_public_key, message_for_Bob, alice_signature)
    if result == None:
        print("Valid message")
    else:
        print("Invalid message")  

    # Message verification by Bob when the message is incorrect  
    invalid_message = "This is invalid"
    result = verify_message(alice_public_key, invalid_message, alice_signature)
    if result == None:
        print("Valid message")
    else:
        print("Invalid message")
        print(result)  

         
                               




