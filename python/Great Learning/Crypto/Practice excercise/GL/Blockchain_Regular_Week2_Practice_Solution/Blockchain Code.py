import time
import hashlib
import json
from pymerkle import MerkleTree
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.exceptions import InvalidSignature
# from cryptography.hazmat.primitives import serialization



class Wallet:
    
    def __init__(self, user):
        self.user = user
        self.__private_key = ''
        self.public_key = ''                            
        self.__generate_keys()

    def __generate_keys(self):
        self.__private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        self.public_key = self.__private_key.public_key()

    def initiate_transaction(self, receiver, coins):
        if not self.__private_key:
            print("Cannot initiate a transaction. Keys not defined")
            return

        transaction = {'sender': self.user, "receiver": receiver, "coins": coins}
        # This function digitally signs a transaction.
        # This has the following steps
        # 1. We convert the dictionary which contains transaction details to a string
        # For this we convert this to a JSON string.
        transaction_jsonified = json.dumps(transaction)
        # print(transaction_jsonified)
        # 2. Change this string to a byte stream. Call the function encode() to encode the string in utf-8 format
        transaction_jsonified_to_bytes = transaction_jsonified.encode()
        # print(transaction_jsonified_to_bytes)
        # 3. Digitally sign the transaction
        signature = self.__private_key.sign(transaction_jsonified_to_bytes,
                                            padding.PSS(mgf=padding.MGF1(hashes.SHA256()),
                                                        salt_length=padding.PSS.MAX_LENGTH),
                                            hashes.SHA256())

        # 4. Structure the information and pass is back to the caller.
        # a. Sender details. We will use this to pick the public key of sender and validate the transaction
        # b. Signature. Of the transaction
        # c. transaction. Now we are sending encrypted message
        new_transaction = {'sender': self.user,
                           "signature": signature,
                           "transaction_bytes": transaction_jsonified_to_bytes}
        return new_transaction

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
        self._merkle = self._create_merkle(transactions)
        self._block_hash = self.hash_block()
       
    def __str__(self):
        return f'''\nBlock index: {self._index}\nTimestamp: {self._timestamp}\n
        Transactions: {self._transactions}\nPrevious Block Hash: {self._previous_block_hash}\n
        Metadata: {self._metadata}\nMerkle Root: {self._merkle}\nBlock Hash: {self._block_hash}\n'''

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
                                str(self._merkle),
                                str(self._transactions)
                                ])
        encoded_hash_string = hash_string.encode('utf-8')
        print(f'Encoded string to be hashed for block {self._index}: {encoded_hash_string}\n\n')
        block_hash = hashlib.sha256(encoded_hash_string).hexdigest()
        return block_hash

    
    def _create_merkle(self, transactions):
        tree = MerkleTree(security = False)
        # Populate tree with some records
        for data in transactions:
           tree.encrypt(str(data))
        # print(tree)
        return tree.get_root_hash()

class Blockchain:
    # Basic blockchain init
    # Includes the chain as a list of blocks in order and pending transactions
    # Also initiates a genesis block
    def __init__(self):
        self._chain = []
        self._pending_transactions = []
        self._chain.append(self.__create_genesis_block())
        self.wallets = {}


    def __str__(self):
        return f"Chain:\n{self._chain}\n\nPending Transactions: {self._pending_transactions}\n"

    # Creating the genesis block, taking arbitrary previous block hash since there is no previous block
    # Using the famous bitcoin genesis block string here :)  
    def __create_genesis_block(self):
        genesis_block = Block(0, [], 'The Times 03/Jan/2009 Chancellor on brink of second bailout for banks', 
            'Genesis block using same string as bitcoin!')
        return genesis_block

    # Creates a new block and appends to the chain
    # Also clears the pending transactions as they are part of the new block now
    def create_new_block(self):
        for transaction in self._pending_transactions:
            self.verify_transaction(transaction)
        new_block = Block(len(self._chain), self._pending_transactions, self._chain[-1].block_hash)
        self._chain.append(new_block)
        self._pending_transactions = []
        return new_block

    # Simple transaction with just one sender, one receiver, and one amount data
    def create_new_transaction(self, sender, receiver, amount):
        sender_wallet = Wallet(sender)
        self.wallets[sender] = sender_wallet.public_key
        new_transaction = sender_wallet.initiate_transaction(receiver, amount)
        self._pending_transactions.append(new_transaction)

    def verify_transaction(self,transaction):
        signature = transaction["signature"]
        public_key = self.wallets[transaction['sender']]  
        transaction_bytes = transaction["transaction_bytes"]    
        try:
            public_key.verify(signature, transaction_bytes,
                                    padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
                                    hashes.SHA256())
        except InvalidSignature as e:
            print("Invalid signature. Cannot add this transaction")
            return               
        else:
            print("Transaction verified.")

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
    block_chain.create_new_block()
    time.sleep(1)

    block_chain.create_new_transaction('Alice', 'Carol', 46)
    block_chain.create_new_transaction('Bob', 'Dave', 90)
    
    print(block_chain)

