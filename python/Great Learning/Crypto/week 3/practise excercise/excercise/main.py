from evm import EVM
from transaction_exception import InvalidTrasactionException

# Creating user account
EVM.create_account('Alice')
EVM.create_account('Bob')

print(EVM.get_account('Alice').address)
print(EVM.get_account('Bob').address)

try:
    EVM.create_transaction('Alice', 'Bob', 50)
    EVM.create_transaction('Bob', 'Alice', 50)
    EVM.create_transaction('Alice', 'deepak', 50)
except InvalidTrasactionException as e:
    print(e.message)

for trnx_hash in EVM.get_trasactions():
    print(str(EVM.get_trasactions()[trnx_hash]))



