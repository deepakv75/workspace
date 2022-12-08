import time
import hashlib
import json
import random

class Block:
    # Basic block init
    # Index: The position of the block in the chain starting with 0 for the genesis block
    # Timestamp: Time when the block was created
    # Transactions: Transactions included in the block
    # Previous block hash: Block hash of the previous block
    # Hash target: Block hash should be below this target
    # Nonce: Variable that miners vary to hit the hash target
    # Metadata: Any generic textual information added in the block (Optional)
    # Block hash: Hash of the current block including all the aforementioned data
    def __init__(self, index, transactions, previous_block_hash, hash_target, miner, miner_argument, mine_fee, metadata=''):
        self._index = index
        self._timestamp = time.time()
        self._transactions = transactions
        self._previous_block_hash = previous_block_hash
        self._metadata = metadata
        self._hash_target = hash_target
        self._nonce = 0
        self._block_hash = None
        self._miner_name = miner
        self._miner_argument = miner_argument
        self._mine_fee = mine_fee
        self.mine_block()

    def __str__(self):
        return f'\nBlock index: {self._index}\nTimestamp: {self._timestamp}\nTransactions: {self._transactions}\nPrevious Block Hash: {self._previous_block_hash}\nMetadata: {self._metadata}\nHash Target: {self._hash_target}\nNonce: {self._nonce}\nBlock Hash: {self._block_hash}\nMiner Name: {self._miner_name}\nMiner Argument: {self._miner_argument}\nMiner fee: {self._mine_fee}\n'

    #__repr__ is called on the individual elements (instead of __str__) 
    # if you try to print a list of the items or objects
    def __repr__(self):
        return self.__str__()

    @property
    def block_hash(self):
        return self._block_hash

    @property
    def previous_block_hash(self):
        return self._previous_block_hash

    @property
    def transactions(self):
        return self._transactions

    @property
    def hash_target(self):
        return self._hash_target

    # Serializing and utf-8 encoding relevant data, and then hashing and creating a hex representation
    def hash_block(self):
        hash_string = '-'.join([
                                str(self._index),
                                str(self._timestamp),
                                str(self._previous_block_hash),
                                str(self._metadata),
                                str(self._hash_target),
                                str(self._nonce),
                                json.dumps(self._transactions, sort_keys=True)
                                ])
        encoded_hash_string = hash_string.encode('utf-8')
        #print(f'Encoded string to be hashed for block {self._index}: {encoded_hash_string}\n\n')
        block_hash = hashlib.sha256(encoded_hash_string).hexdigest()
        return block_hash

    # Increasing nonce until block hash is below the hash target
    # Ignoring for genesis block (index 0) since that block is hard-coded
    def mine_block(self):
        if (self._index != 0):
            while (int(self.hash_block(), 16) > int(self._hash_target, 16)):
                self._nonce += 1
        self._block_hash = self.hash_block()
        return True




class Blockchain:
    # Basic blockchain init
    # Includes the chain as a list of blocks in order and pending transactions
    # Includes the current value of the hash target. It can be changed at any point to vary the difficulty
    # Also initiates a genesis block
    def __init__(self, hash_target):
        self._chain = []
        self._pending_transactions = []
        self._chain.append(self.__create_genesis_block())
        self._hash_target = hash_target
        self._account = {}

    def __str__(self):
        return f"Chain:\n{self._chain}\n\nPending Transactions: {self._pending_transactions}\n"

    @property
    def hash_target(self):
        return self._hash_target

    @hash_target.setter
    def hash_target(self, hash_target):
        self._hash_target = hash_target

    # Creating the genesis block, taking arbitrary previous block hash since there is no previous block
    # Using the famous bitcoin genesis block string here :)  
    def __create_genesis_block(self):
        genesis_block = Block(0, [], 'The Times 03/Jan/2009 Chancellor on brink of second bailout for banks', 
            None, None, None, None, 'Genesis block using same string as bitcoin!')
        return genesis_block

    def create_account(self, name, amount=100):
       self._account[name] =  amount
       

    # Creates a new block and appends to the chain
    # Also clears the pending transactions as they are part of the new block now
    def create_new_block(self):
        block_transactions = self._pending_transactions
        miner = random.choice(list(self._account))
        miner_argument = "This is block fee I have earned"
        mining_transaction = self.create_mine_transaction(miner)
        block_transactions.append(mining_transaction)
        new_block = Block(len(self._chain), self._pending_transactions, self._chain[-1].block_hash, self._hash_target, miner, miner_argument, mining_transaction['amount'])
        self._chain.append(new_block)
        self._pending_transactions = []
        return new_block

    # Simple transaction with just one sender, one receiver, and one amount data
    def create_mine_transaction(self, miner, tx_metadata=''):
        new_transaction = {'sender': 'coinbase', 'receiver': miner, 'amount': '6.5', 'tx_metadata': tx_metadata}
        return new_transaction

    # Simple transaction with just one sender, one receiver, and one amount data
    def create_new_transaction(self, sender, receiver, amount, tx_metadata=''):
        new_transaction = {'sender': sender, 'receiver': receiver, 'amount': amount, 'tx_metadata': tx_metadata}
        self._pending_transactions.append(new_transaction)

    # Blockchain validation function
    # Validates that previous block hash stored in each block (except genesis) is equivalent to 
    # the actual hash of the previous block
    # Also validates that each block hash is lower than the block's hash target
    def validate_blockchain(self):
        for index in range(1, len(self._chain)):
            if (self._chain[index].previous_block_hash != self._chain[index - 1].hash_block()):
                print(f'Previous block hash mismatch in block index: {index}')
                return False

            if (int(self._chain[index].hash_block(), 16) >= int(self._chain[index].hash_target, 16)):
                print(f'Hash target not achieved in block index: {index}')
                return False

            transactions = self._chain[index].transactions
            for transaction in transactions:
                sender = transaction['sender']
                receiver = transaction['receiver']
                amount = transaction['amount']
                if(sender != 'coinbase' and amount > self._account[sender]):
                    print(f'\nTransaction Invalid: {sender} has only {self._account[sender]} while he is sending {amount}\n')
                    return False
                else:
                    if(sender != 'coinbase'):
                        self._account[sender] = self._account[sender] - amount
                    self._account[receiver] = self._account[receiver] + float(amount)
            print(f"\n{self._account}")
        return True


if __name__ == "__main__":
    block_chain = Blockchain('00ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff')
    time.sleep(1)

    block_chain.create_account('Alice')
    block_chain.create_account('Bob')
    block_chain.create_account('Carol')
    block_chain.create_account('Dave')

    block_chain.create_new_transaction('Alice', 'Bob', 20)
    block_chain.create_new_transaction('Bob', 'Carol', 30)
    block_chain.create_new_transaction('Carol', 'Alice', 50)
    block_chain.create_new_block()
    time.sleep(1)
    
    block_chain.hash_target = '0000ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff'
    block_chain.create_new_transaction('Alice', 'Dave', 30)
    block_chain.create_new_transaction('Dave', 'Carol', 34)
    block_chain.create_new_transaction('Bob', 'Alice', 100)
    block_chain.create_new_block()
    time.sleep(1)

    block_chain.create_new_transaction('Alice', 'Carol', 46)
    block_chain.create_new_transaction('Bob', 'Dave', 90)
    
    print(block_chain)
    
    validation_result = block_chain.validate_blockchain()
    if (validation_result):
        print('Validation successful')
    else:
        print('Validation failed')
    