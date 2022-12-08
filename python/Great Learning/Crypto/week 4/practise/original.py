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
    def __init__(self, index, transactions, previous_block_hash, hash_target, metadata=''):
        self._index = index
        self._timestamp = time.time()
        self._transactions = transactions
        self._previous_block_hash = previous_block_hash
        self._metadata = metadata
        self._hash_target = hash_target
        self._nonce = 0
        self._block_hash = None
        self.mine_block()

    def __str__(self):
        return f'\nBlock index: {self._index}\nTimestamp: {self._timestamp}\nTransactions: {self._transactions}\nPrevious Block Hash: {self._previous_block_hash}\nMetadata: {self._metadata}\nHash Target: {self._hash_target}\nNonce: {self._nonce}\nBlock Hash: {self._block_hash}\n'

    #__repr__ is called on the individual elements (instead of __str__) 
    # if you try to print a list of the items or objects
    def __repr__(self):
        return self.__str__()

    @property
    def index(self):
        return self._index
    
    @property
    def block_hash(self):
        return self._block_hash

    @property
    def previous_block_hash(self):
        return self._previous_block_hash

    @property
    def hash_target(self):
        return self._hash_target


    @property
    def transactions(self):
        return self._transactions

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
        self._peers = []

    def __str__(self):
        return f"Chain:\n{self._chain}\n\nPending Transactions: {self._pending_transactions}\n"

    @property
    def hash_target(self):
        return self._hash_target

    @hash_target.setter
    def hash_target(self, hash_target):
        self._hash_target = hash_target

    def add_peers(self, peers):
        self._peers.extend(peers)

    # Creating the genesis block, taking arbitrary previous block hash since there is no previous block
    # Using the famous bitcoin genesis block string here :)  
    def __create_genesis_block(self):
        genesis_block = Block(0, [], 'The Times 03/Jan/2009 Chancellor on brink of second bailout for banks', 
            None, 'Genesis block using same string as bitcoin!')
        return genesis_block

    # Adds block received from a peer. Only adds it if a block doesn't exist at the same height
    # It also propagates it further if this is the first time that it saw the block
    # And it doesn't send it back to the original sender
    def add_block(self, new_block, sender_node):
        if (new_block.index > self._chain[-1].index):
            self._chain.append(new_block)
            self._removed_already_mined_transactions(new_block)
            for peer in self._peers:
                if (peer != sender_node):
                    peer.add_block(new_block, self)

    def _removed_already_mined_transactions(self, new_block):
        block_transactions = new_block.transactions
        for block_transaction in block_transactions:
            for transaction in self._pending_transactions:
                if(block_transaction['tx_hash'] == transaction['tx_hash']):
                    self._pending_transactions.remove(transaction)

    # Creates a new block and appends to the chain
    # Also clears the pending transactions as they are part of the new block now
    # And sends it to all its peers since it's the originator
    def create_new_block(self):

        # Randomly selecting 2 transactions from pending transactions
        block_transactions=random.sample(self._pending_transactions, 2)

        new_block = Block(len(self._chain), block_transactions, self._chain[-1].block_hash, self._hash_target)
        self._chain.append(new_block)
        self._removed_already_mined_transactions(new_block)
        for peer in self._peers:
            peer.add_block(new_block, self)

        return new_block

    # Validate if tra
    # Adds transaction received from a peer. Only adds it if it's not already present
    # It also propagates it further if this is the first time that it saw the transaction
    # And it doesn't send it back to the original sender
    def add_transaction(self, new_transaction, sender_node):
        tx_exists = False
        for transaction in self._pending_transactions:
            if new_transaction['tx_hash'] == transaction['tx_hash']:
                tx_exists = True
        if (not tx_exists):
            self._pending_transactions.append(new_transaction)
            for peer in self._peers:
                if peer != sender_node:
                    peer.add_transaction(new_transaction, self)


    # Simple transaction with just one sender, one receiver, and one value data
    # Also calculates and stores the hash to create differentiation
    # Also sends it to all its peers since it's the originator
    def create_new_transaction(self, sender, receiver, amount, tx_metadata=''):
        new_transaction = {'timestamp': time.time(), 'sender': sender, 'receiver': receiver, 'amount': amount, 'tx_metadata': tx_metadata}
        tx_hash = hashlib.sha256(json.dumps(new_transaction, sort_keys=True).encode('utf-8')).hexdigest()
        new_transaction['tx_hash'] = tx_hash
        self._pending_transactions.append(new_transaction)
        for peer in self._peers:
            peer.add_transaction(new_transaction, self)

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
        return True


if __name__ == "__main__":
    hash_target = '000fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff'

    # We'll create four blockchain nodes
    block_chain_1 = Blockchain(hash_target)
    block_chain_2 = Blockchain(hash_target)
    block_chain_3 = Blockchain(hash_target)
    block_chain_4 = Blockchain(hash_target)
    time.sleep(1)

    # We'll connect 1 to 2 and 3, and 3 to 4
    block_chain_1.add_peers([block_chain_2, block_chain_3])
    block_chain_2.add_peers([block_chain_1])
    block_chain_3.add_peers([block_chain_1, block_chain_4])
    block_chain_4.add_peers([block_chain_3])

    # Each transaction sent to a particular node will be sent to the peers who'll send it to their peers and so on..
    block_chain_1.create_new_transaction('Alice', 'Bob', 20)
    block_chain_1.create_new_transaction('Bob', 'Carol', 30)
    block_chain_2.create_new_transaction('Carol', 'Alice', 50)
    block_chain_2.add_peers([block_chain_1])
    # Each mined block created on a node will be sent to the peers who'll send it to their peers and so on..
    block_chain_3.create_new_block()
    time.sleep(1)
    
    
    block_chain_2.create_new_transaction('Alice', 'Dave', 30)
    block_chain_3.create_new_transaction('Dave', 'Carol', 34)
    block_chain_3.create_new_transaction('Bob', 'Alice', 100)
    block_chain_4.create_new_block()
    time.sleep(1)

    block_chain_3.create_new_transaction('Alice', 'Carol', 46)
    block_chain_4.create_new_transaction('Bob', 'Dave', 90)
    

    print(f"\033[91m{block_chain_1}\033[00m")
    print(f"\033[92m{block_chain_2}\033[00m")
    print(f"\033[93m{block_chain_3}\033[00m")
    print(f"\033[94m{block_chain_4}\033[00m")
    
    validation_result = block_chain_3.validate_blockchain()
    if (validation_result):
        print('Validation successful')
    else:
        print('Validation failed')