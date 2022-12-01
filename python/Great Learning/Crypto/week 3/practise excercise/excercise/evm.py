from account import Account
from transaction import Transaction
from transaction_exception import InvalidTrasactionException

class EVM:

    # _accounts = {
    #   'Alice' : <object of Accounts>, 
    #   'Bob', <object of Account>
    # }
    _accounts = {}
    _local_transaction_pool = {}
    _memory_pool = {}
    def __init__(self):
        pass

    @staticmethod    
    def create_account(user):
        acc = Account(user)
        EVM._accounts[user] = acc

    @staticmethod
    def get_account(user):
        if user in EVM._accounts:
            return EVM._accounts[user]

    @staticmethod
    def create_transaction(sender, receiver, amount):
        trnx = Transaction()

        if sender in EVM._accounts:
            sender_addr = EVM._accounts[sender].address
        else:
            raise InvalidTrasactionException

        if receiver in EVM._accounts:
            receiver_addr = EVM._accounts[receiver].address
        else:
            raise InvalidTrasactionException

        trnx.create(sender_addr, receiver_addr, amount)

        EVM._local_transaction_pool[trnx.tx_hash] = trnx
        # self._verify_transaction(trnx)
        EVM._memory_pool[trnx.tx_hash] = trnx
        

    @staticmethod
    def _verify_transaction(transaction):
        pass

    @staticmethod
    def get_trasactions():
        return EVM._memory_pool

    @staticmethod
    def get_trasaction(trnx_hash):
        return EVM._memory_pool[trnx_hash]

        
