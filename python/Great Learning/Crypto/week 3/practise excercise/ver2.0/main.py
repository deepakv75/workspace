from node import NODE
from transaction_exception import InvalidTrasactionException

# Creating user account
NODE.create_account('Alice')
NODE.create_account('Bob')

#print(NODE.get_account('Alice'))
#print(NODE.get_account('Bob'))

try:
    NODE.create_transaction('Alice', 'Bob', 50)
    NODE.create_transaction('Bob', 'Alice', 50)
except InvalidTrasactionException as e:
    print(e.message)

#print(NODE.get_trasactions())



