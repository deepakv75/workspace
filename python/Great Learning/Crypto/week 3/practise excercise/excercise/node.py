from account import Account
from transaction import Transaction
from transaction_exception import InvalidTrasactionException
import binascii
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.exceptions import InvalidSignature
import json

class NODE:

    # _accounts = {
    #   '1CvzRzX1WqniwGqSVCGhMfhhsuFyDcrd2S' : <object of Accounts>, 
    #   '1AiBQRUMDi7H4yCVUWSjy5PBSwc7dsE54H', <object of Account>
    # }

    # Just for simualtion not needed in real block chain
    # _name_address = {
    #   'Alice' = '1CvzRzX1WqniwGqSVCGhMfhhsuFyDcrd2S',
    #   'Bob' = '1AiBQRUMDi7H4yCVUWSjy5PBSwc7dsE54H'
    # }


    _name_address = {}
    _accounts = {}
    _local_transaction_pool = {}
    _memory_pool = {}
    def __init__(self):
        pass

    @staticmethod    
    def create_account(user):
        acc = Account(user)
        NODE._accounts[acc.address] = acc
        NODE._name_address[user] = acc.address
       

    @staticmethod
    def get_account(user):
        if user in NODE._name_address:
            return NODE._name_address[user]

    @staticmethod
    def create_transaction(sender, receiver, amount):
        trnx = Transaction()

        if sender in NODE._name_address:
            sender_addr = NODE._name_address[sender]
        else:
            raise InvalidTrasactionException

        if receiver in NODE._name_address:
            receiver_addr = NODE._name_address[receiver]
        else:
            raise InvalidTrasactionException

        trnx.create(sender_addr, receiver_addr, amount)

        # digital signed the transaction
        NODE._accounts[sender_addr].create_signature(trnx)

        NODE._local_transaction_pool[trnx.tx_hash] = trnx
        NODE._validate_transaction(trnx)
        NODE._memory_pool[trnx.tx_hash] = trnx
    

    @staticmethod
    def _validate_transaction(trnx):
        print(NODE._verfiy_signature(trnx))
        # validating transacting

    @staticmethod
    def _verfiy_signature(trnx):
        sender_addr = trnx.sender_addr
        sender_puk = NODE._accounts[sender_addr].puk
        trnx_signature = binascii.unhexlify(trnx.signature.encode("utf-8"))
        trnx_content = json.dumps(trnx.get_transaction_content()).encode('utf-8')
        try:
            sender_puk.verify(
                trnx_signature,
                trnx_content,
                padding.PSS(
                    mgf=padding.MGF1(hashes.SHA256()),
                    salt_length=padding.PSS.MAX_LENGTH
                ),
                hashes.SHA256()
            )
        except InvalidSignature:
            return False
        else:
            return True
        


    @staticmethod
    def get_trasactions():
        return NODE._memory_pool

    @staticmethod
    def get_trasaction(trnx_hash):
        return NODE._memory_pool[trnx_hash]

        
