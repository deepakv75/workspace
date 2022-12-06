import json
import hashlib
import base64

from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.exceptions import InvalidSignature

from Block import Block


class Blockchain:
    # Basic blockchain init
    # Includes the chain as a list of blocks in order, pending transactions, and known accounts
    # Includes the current value of the hash target. It can be changed at any point to vary the difficulty
    # Also initiates a genesis block
    def __init__(self, hash_target):
        self._chain = []
        self._pending_transactions = []
        self._chain.append(self.__create_genesis_block())
        self._hash_target = hash_target
        self._accounts = {}

    def __str__(self):
        return f"\n\033[92mChain:{self._chain}\033[00m\n\n\n\n\033[91mPending Transactions: {json.dumps(self._pending_transactions, indent=4, sort_keys=True)}\033[00m\n"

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
            None, 'Genesis block using same string as bitcoin!')
        return genesis_block

    def __validate_transaction(self, transaction):
        # Serialize transaction data with keys ordered, and then convert to bytes format
        hash_string = json.dumps(transaction['message'], sort_keys=True)
        encoded_hash_string = hash_string.encode('utf-8')
        
        # Take sha256 hash of the serialized message, and then convert to bytes format
        message_hash = hashlib.sha256(encoded_hash_string).hexdigest()
        encoded_message_hash = message_hash.encode('utf-8')

        # Signature - Encode to bytes and then Base64 Decode to get the original signature format back 
        #signature = base64.b64decode(transaction['signature'].encode('utf-8'))
        signature = base64.b64decode(bytes.fromhex(transaction['signature']))

        try:
            # Load the public_key object and verify the signature against the calculated hash
            sender_public_pem = self._accounts.get(transaction['message']['sender']).public_key
            sender_public_key = serialization.load_pem_public_key(sender_public_pem)
            sender_public_key.verify(
                                        signature,
                                        encoded_message_hash,
                                        padding.PSS(
                                            mgf=padding.MGF1(hashes.SHA256()),
                                            salt_length=padding.PSS.MAX_LENGTH
                                        ),
                                        hashes.SHA256()
                                    )
        except InvalidSignature:
            return False

        return True

    def __process_transactions(self, transactions):
        # Appropriately transfer value from the sender to the receiver
        # For all transactions, first check that the sender has enough balance. 
        # Return False otherwise
        
        # Implementing 2.a
        # Checking all the newly created block transactions for sender appropriate
        # balance. From each transaction, extracting the sender information the 
        # getting the respective account object to get the balance of the sender.
        # If the trasaction value is greater then the sender balance then return
        # False  
        for transaction in transactions:
            message = transaction['message']
            transaction_value = message['value']
            transaction_sender = self._accounts[message['sender']]
            sender_balance = transaction_sender.balance
            if(transaction_value > sender_balance):
                return False

        # Once all the trasactions and their respecive senders have enought balance
        # then process the transaction, credit the receiver and debit the sender

        for transaction in transactions:
            message = transaction['message']
            transaction_value = message['value']
            transaction_sender = self._accounts[message['sender']]
            transaction_receiver = self._accounts[message['receiver']]
            transaction_sender.decrease_balance(transaction_value)
            transaction_receiver.increase_balance(transaction_value)
        
        return True
    


    # Creates a new block and appends to the chain
    # Also clears the pending transactions as they are part of the new block now
    def create_new_block(self):
        new_block = Block(len(self._chain), self._pending_transactions, self._chain[-1].block_hash, self._hash_target)
        if self.__process_transactions(self._pending_transactions):
            self._chain.append(new_block)
            self._pending_transactions = []
            return new_block
        else:
            return False

    # Simple transaction with just one sender, one receiver, and one value
    # Created by the account and sent to the blockchain instance
    def add_transaction(self, transaction):
        if self.__validate_transaction(transaction):
            self._pending_transactions.append(transaction)
            return True
        else:
            print(f'ERROR: Transaction: {transaction} failed signature validation')
            return False


    def __validate_chain_hash_integrity(self):
        # Run through the whole blockchain and ensure that previous hash is actually the hash of the previous block
        # Return False otherwise
        # Implementing 2.b (i)
        for index in range(1, len(self._chain)):
            if (self._chain[index].previous_block_hash != self._chain[index - 1].hash_block()):
                print(f'Previous block hash mismatch in block index: {index}')
                return False

            if (int(self._chain[index].hash_block(), 16) >= int(self._chain[index].hash_target, 16)):
                print(f'Hash target not achieved in block index: {index}')
                return False
        return True

    def __validate_block_hash_target(self):
        # Run through the whole blockchain and ensure that block hash meets hash target criteria, and is the actual hash of the block
        # Return False otherwise
        for index in range(1, len(self._chain)):
            block_hash=self._chain[index].block_hash
            
            # Implementing 2.b (ii)
            # Checking hash target criteria
            if(int(block_hash, 16) > int(self._hash_target, 16)):
                return False
            
            # Checking hash of the block with the stored nonce value
            if(block_hash != self._chain[index].hash_block()):
                return False
        return True

    def __validate_complete_account_balances(self):
        # Run through the whole blockchain and ensure that balances never become negative from any transaction
        # Return False otherwise
        # Implementing 2.b (iii)
        # Getting all the transaction from blocks and then creating a dict for storing
        # plus or minus the value for that account in a account_balance dict
        # like account_balance['Alice'] = 30 etc. 
        account_balances = {}
        for index in range(1, len(self._chain)):
            for transaction in self._chain[index].transactions:
                message = transaction['message']
                sender = message['sender']
                receiver = message['receiver']
                value = message['value']
                if(sender in account_balances):
                    account_balances[sender] = account_balances[sender] - value
                else:
                    account_balances[sender] = - value
                if(receiver in account_balances):
                    account_balances[receiver] = account_balances[receiver] + value
                else:
                    account_balances[receiver] = value
        
        # Whatever account balances (plus or minus calculated in all the tranactions of
        # the blocks) then get added to the inital balance of the account. if the 
        # calculated balance (account_balance+initial_balance) is equal to the current
        # balance of the account then account balance would be valid otherwise return
        # False
        for account in account_balances:
            balance = self._accounts[account].initial_balance + account_balances[account]
            if(balance != self._accounts[account].balance):
                return False
        return True

    # Blockchain validation function
    # Runs through the whole blockchain and applies appropriate validations
    def validate_blockchain(self):
        # Call __validate_chain_hash_integrity and implement that method. Return False if check fails
        if (self.__validate_chain_hash_integrity() == False):
            return False
        # Call __validate_block_hash_target and implement that method. Return False if check fails
        if (self.__validate_block_hash_target() == False):
            return False
        # Call __validate_complete_account_balances and implement that method. Return False if check fails
        if (self.__validate_complete_account_balances() == False):
            return False
        return True

    def add_account(self, account):
        self._accounts[account.id] = account

    def get_account_balances(self):
        return [{'id': account.id, 'balance': account.balance} for account in self._accounts.values()]



