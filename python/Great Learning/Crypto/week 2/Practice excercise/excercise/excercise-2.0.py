import time
import hashlib
import json
from cryptography.hazmat.primitives.asymmetric import ec, utils
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.exceptions import InvalidSignature
from pymerkle import MerkleTree
import base64
import random
import copy

# Mentor Excercise Extended - Showing how to create a blockchain, blocks, and
# transactions in block. Digital signature and Block Hash from Merkel tree
# added

# Merkel Tree Root created from the TXN ID's of each transactions
# instead of the serilaize data of each transactions

class Block:
    # Basic block init
    # Index: The position of the block in the chain starting with 0 for the genesis block
    # Timestamp: Time when the block was created
    # Transactions: Transactions included in the block
    # Previous block hash: Block hash of the previous block
    # Metadata: Any generic textual information added in the block (Optional)
    # Block hash: Hash of the current block including all the aforementioned data
    def __init__(self, index, transactions, previous_block_hash, metadata=''):
        self._index = index
        self._timestamp = time.time()
        self._transactions = transactions
        self._previous_block_hash = previous_block_hash
        self._metadata = metadata
        self._merkle_root = ''
        self._total_transactions = len(transactions)
        self._block_hash = self.hash_block_merkle_tree()

    def __str__(self):
        return f'\nBlock index: {self._index}\nTimestamp: {self._timestamp}\nTotal Transactions: {self._total_transactions}\nTransactions: {self._transactions}\nPrevious Block Hash: {self._previous_block_hash}\nMetadata: {self._metadata}\nBlock Hash: {self._block_hash}\nMerkle Root: {self._merkle_root}\n'

    #__repr__ is called on the individual elements (instead of __str__) 
    # if you try to print a list of the items or objects
    def __repr__(self):
        return self.__str__()

    @property
    def block_hash(self):
        return self._block_hash

    # Serializing and utf-8 encoding relevant data, and then hashing and creating a hex representation
    def hash_block(self):
        hash_string = '-'.join([
                                str(self._index),
                                str(self._timestamp),
                                str(self._previous_block_hash),
                                str(self._metadata),
                                json.dumps(self._transactions, sort_keys=True)
                                ])
        encoded_hash_string = hash_string.encode('utf-8')
        print(f'\033[96mEncoded string to be hashed for block {self._index}: {encoded_hash_string}\033[00m\n\n')
        block_hash = hashlib.sha256(encoded_hash_string).hexdigest()
        return block_hash

    # Serializing and utf-8 encoding relevant data, and then hashing and creating a hex representation
    def hash_block_merkle_tree(self):
        tree = MerkleTree()
        for transaction in self._transactions:
            tree.encrypt(json.dumps(transaction['tx_ID']).encode('utf-8'))

        encoded_hash_string = tree.get_root_hash()
        self._merkle_root = encoded_hash_string.decode('utf-8') 
        print(f'\033[96mEncoded string to be hashed for block {self._index}: {encoded_hash_string}\033[00m\n\n')
        block_hash = hashlib.sha256(encoded_hash_string).hexdigest()
        return block_hash


class Blockchain:
    # Basic blockchain init
    # Includes the chain as a list of blocks in order and pending transactions
    # Also initiates a genesis block
    def __init__(self):
        self._chain = []
        self._pending_transactions = []
        self._chain.append(self.__create_genesis_block())

    def __str__(self):
        return f"\033[92mChain:\n{self._chain}\033[00m\n\n\033[93mPending Transactions: {self._pending_transactions}\033[00m\n"

    # Creating the genesis block, taking arbitrary previous block hash since there is no previous block
    # Using the famous bitcoin genesis block string here :)  
    def __create_genesis_block(self):
        self.create_new_transaction('Block Reward', 'Satoshi', '500')
        genesis_block = Block(0, self._pending_transactions, 'The Times 03/Jan/2009 Chancellor on brink of second bailout for banks', 
            'Genesis block using same string as bitcoin!')
        self._pending_transactions = []
        return genesis_block

    # Creates a new block and appends to the chain
    # Also clears the pending transactions as they are part of the new block now
    def create_new_block(self):
        # Verify the transaction before adding to the block
        transactions_verified = []
        transactions_not_verified = []
        for transcation in self._pending_transactions:
                if(self.verify_transaction(transcation)):
                    transactions_verified.append(transcation)
                else:
                    print(f'\033[91mInvalid Signature for signed transaction.{transcation}\033[00m\n')
                    print(f'\033[91mSeems transactions got tempered. Adding to pending transactions.....\033[00m\n\n') 
                    transactions_not_verified.append(transcation)

        new_block = Block(len(self._chain), transactions_verified, self._chain[-1].block_hash)
        self._chain.append(new_block)
        self._pending_transactions = transactions_not_verified
        return new_block

    # Simple transaction with just one sender, one receiver, and one amount data
    def create_new_transaction(self, sender, receiver, amount, tx_metadata=''):
        new_transaction = {'sender': sender, 'receiver': receiver, 'amount': amount, 'tx_metadata': tx_metadata}
        
        # Double hash tx_ID like bitcoin
        tx_ID=hashlib.sha256(json.dumps(new_transaction).encode('utf-8')).digest()
        tx_ID=hashlib.sha256(tx_ID).hexdigest()

        update_tx_ID = {'tx_ID': tx_ID}
        update_tx_ID.update(new_transaction)
        new_transaction = update_tx_ID
        
        # Signing the trasanctions
        signed_transaction = self.sign_transaction(new_transaction)
        self._pending_transactions.append(signed_transaction)
        

    def sign_transaction(self, transaction):
        signed_transaction = transaction
        
        # Generating the private/public key pair
        sender_private_key = ec.generate_private_key(
            ec.SECP256K1()
        )

        # Assigning the public key from the pair
        sender_public_key = sender_private_key.public_key()

        # Getting DER encode public key
        public_key_der = sender_public_key.public_bytes(
            encoding=serialization.Encoding.DER,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )

        # Serialize the Public Key DER for storing in transaction
        public_key_encode = base64.b64encode(public_key_der).decode("ascii")

        # Adding public key to the transaction    
        signed_transaction['public_key'] = public_key_encode

        # Getting Hash of the current transaction (bitcoin do it twice)

        digest=hashlib.sha256(json.dumps(signed_transaction).encode('utf-8')).digest()
        digest=hashlib.sha256(digest).digest()

        # Digitally signing the original message using the Alice private key
        digitally_signature = sender_private_key.sign(
            digest,
            ec.ECDSA(hashes.SHA256())
        )

        # Adding signature to the transaction
        signed_transaction['signature'] = base64.b64encode(digitally_signature).decode("ascii")

        return signed_transaction

    def verify_transaction(self, signed_trasaction):
        transaction = signed_trasaction
    
        # Getting public key from transaction
        public_key_encode = transaction['public_key']

        # Getting DER public key
        public_key_der = base64.b64decode(public_key_encode)

        # Creating a public key from public key DER
        sender_public_key = serialization.load_der_public_key(public_key_der)
        
        # Getting signature from 
        signature = base64.b64decode(transaction['signature'])

        # Getting RAW trasanction HASH after dropping signature
        # Getting Hash of the current transaction (bitcoin do it twice)
        transaction.pop('signature')

        hasher = hashes.Hash(hashes.SHA256())
        hasher.update(json.dumps(transaction).encode('utf-8'))
        digest = hasher.finalize()
        
        hasher = hashes.Hash(hashes.SHA256())
        hasher.update(digest)
        digest = hasher.finalize()
        
        try:
            # Digitally signing the original message using the Alice private key
            sender_public_key.verify(
                signature,
                digest,
                ec.ECDSA(hashes.SHA256())
            )
        except InvalidSignature:
            #print(f'Invalid Signature\n\n') 
            return False
        else:
            #print(f'Message Verified\n\n')
            return True

    # Randomly temper transaction just to show the failed scnerio of the transaction
    # by chaning the amount in the trasactions
    def temper_transaction(self):
        transactions_count = len(self._pending_transactions)-1
        trasaction_index = random.randrange(transactions_count)
        transaction_temper = copy.deepcopy(self._pending_transactions[trasaction_index])
        transaction_temper['amount'] = random.randrange(1,100)
        #print(self._pending_transactions)
        self._pending_transactions[trasaction_index]= transaction_temper
        #print(self._pending_transactions)
  

if __name__ == "__main__":
    block_chain = Blockchain()
    time.sleep(1)

    block_chain.create_new_transaction('Alice', 'Bob', 20)
    block_chain.create_new_transaction('Bob', 'Carol', 30)
    block_chain.create_new_transaction('Carol', 'Alice', 50)
    block_chain.create_new_block()
    time.sleep(1)
    
    block_chain.create_new_transaction('Alice', 'Dave', 30)
    block_chain.create_new_transaction('Dave', 'Carol', 34)
    block_chain.create_new_transaction('Bob', 'Alice', 100)
    block_chain.temper_transaction()
    block_chain.create_new_block()
    time.sleep(1)

    block_chain.create_new_transaction('Alice', 'Carol', 46)
    block_chain.create_new_transaction('Bob', 'Dave', 90)
    
    print(block_chain)