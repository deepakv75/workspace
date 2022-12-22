# C07-P01-Simple-Blockchain

## Project Structure

* **Blockchain.py** - This file is a simulation of Bitcon Node (Ethereum EVM), contains the class Blockchain for managing block and transactions and also has couple of validation methods for validating the block chain. Following methods has been added/rewritten in the orginial Blockchain.py
    *  __process_transactions() - (Implementing 2.a from the requirment) - This method getting the pending transactions from the node which had already been added to the new block. This method is checking each and every pending transactions, whether the sender has the required balance for sending to the receiver if not then it would be a invalid transaction and would be delete from the pending transaction list and would return false to ask the miner to remine the block. If all transactions are valid then the current block would be accepted in the block.
    
    * create_new_block(self) - (Implementing 2.a from the requirment) - This method modify to implement the remining of the block in case the tranactions are not valid. So if process_transactions return false then the new block would be created and added to the block chain and old will be discarded. If return true then the old block would be added to the block chain

    * __validate_chain_hash_integrity(self) - (Implementing 2.b (i))- This method checking the chain integrity, by comparing the current stored previous block has with the previous block's hashed value. If found different then return false otherwise true.

    * __validate_block_hash_target(self) - (Implementing 2.b (ii)) - This method is checking 2 things (1) stored hash value of the block is less then the target hash and (2) the stored hash value is the same as the current generated hash value. If either of the 2 found incorrec then it will return false otherwise true

    * __validate_block_hash_target(self) - (Implementing 2.b (iii)) - This method would check the transaction value of the sender is lesser then the running balance of the sender, as well the total running balance is equal to the current sender balance. If either is not true return false otherwise true.

* **Account.py** - This file is a simulation of Bitcoin Account, contains the class Account for managing user account, generating private and public key, creating and signing transactions for that account. Following methods has been added/rewritten in the orginial Account.py.

    * __generate_key_pair(self) - (Implementing 1.a) - This method would generate private and public key for the accounts and stored them in pem format.

    * create_transaction(self, receiver_id, value, tx_metadata='') - - (Implemeting 1.b) - This method converts private pem to get the private key, create signature hash for digital signature and then digital signature to the transaction.

* **Block.py** - This file is a simulation of Bitcoin Block creatinon, contains the class Block for storing the block values and mine the block by increasing the nonce for generating a block hash lesser then target hash. Following methods has been added/rewritten in the orginial Block.py.

     * transactions(self) (get property) - This is a getter method for getting all the transactions of the current block.

* **main.py** - This file is to run the application. It creating blockchain, adding accounts and transactions and then mining block. It will print the complete simulation of the Blockchain, Blocks, Account, Transactions and also Verification of the whole blockchain.
    
<br />   
#### Run the project

```> python3 main.py```

#### Output (refer output.txt)
<br />  
ERROR: 'bob' Account : Sending '100' more then the current account Balance '90'<br />
<br />  
Transaction {'sender': 'bob', 'receiver': 'alice', 'value': 100, 'tx_metadata': '', 'nonce': 2} will be deleted<br /> 
<br /> 
INFO: Invalid transaction {'sender': 'bob', 'receiver': 'alice', 'value': 100, 'tx_metadata': '', 'nonce': 2} deleted from Pending Transactions<br /> 
<br /> 
Chain:<br /> 
[<br /> 
Block index: 0<br /> 
Timestamp: 1671689922.807581<br /> 
Transactions: []<br /> 
Previous Block Hash: The Times 03/Jan/2009 Chancellor on brink of second bailout for banks<br /> 
Metadata: Genesis block using same string as bitcoin!<br /> 
Hash Target: None<br /> 
Nonce: 0<br /> 
Block Hash: cda70d709fea496a88f01b8718e86737809f0fa727cf688e107443987bb4800a<br /> 
, <br /> 
Block index: 1<br /> 
Timestamp: 1671689924.360718<br /> 
Transactions: [{'message': {'sender': 'alice', 'receiver': 'bob', 'value': 20, 'tx_metadata': '', 'nonce': 1}, 'signature': 'Vc1cWFqzBkP9K7VAJDD7Xdk6PZULaG4sATvKC07bweVQazLE/DZSliAw2Lf2QPjBL6Ztz3LTlBVXWp/JRRXLCMOkAUdL2W81Hz7DEk385GcpZdfny+egFsgB+z0b8v+7HRxhc9Eb11qaJreC+O/cBmSBdOyrtJxqripaprxZcGsxahp61ksMpTq7B50nO4LjviN+nX64QLks3A2fjX+/pJPqp+sR1cvnmCu2Iov7/NprJZKApfl92ScCqGCHzDolsa7sE4Oz76aH7EdplfuwZRe/5FHpcgTBCuanHSmOc4ut6zUOddVOEhknN/1Xi6Vye7VwdKMGKQ9ggTmQacs17g=='}, {'message': {'sender': 'bob', 'receiver': 'carol', 'value': 30, 'tx_metadata': '', 'nonce': 1}, 'signature': 'JoKvR5+gavsRN+92D1qww8LEht5YfUibwAF/GwbWZCfsmgU6qyOrLnHAcMqNNzQha0GxPIBVMQ6Qs3tTuTni5hF/HIg4fCexu8dDjoND7y0b/jGyP2oQgbhQ1nYBWmj+MbUkCZfZp8Muq0KgJN8mxYpeTUopUhs5iesWTZNZamOm0RkipBYdo50nSLfsyL2kKb4pTsM9BQJ2F5d4s24pFQT8il0AsJvRldk2j1uak2BlVyQNi2+DPl6IAJjdZFzPozttqAOvhOlz33CbXgaUJADCOZ6Ru2gjZMvqGhG1PjaH/z2uQJ4DTceU0eX030Dy5m1WcvkWeJY73RjXYmZAzA=='}, {'message': {'sender': 'carol', 'receiver': 'alice', 'value': 50, 'tx_metadata': '', 'nonce': 1}, 'signature': 'CQlawwNAav+AGhHosbWu8UMmMHKjMTwLE1O7PhoWSY9f/w0StaZJSIzX73S9BX8XDIimkbnI+v9yfPJMjgjcQ0PCW1Iqn9hZ+FlMezMykTmRt/lGhyOOx9U+svzZ8zVkGPMPgyc9E+PZkyYcvI1uLO+4CCUAp13EeYcJcR7B73t9ghsSHQlC2tqD12kRXde+XzqjlVhBYouhoo1iMP2R+RoqeCFQciA4Az3iKkjbON/EkfWNisJYaHGGSD4QLWUL0Y3/vq9nWT4WKfdtQ6z0vdbg/+955oTk8PL0nMlxaOWNI1gVpPc7hz4Ij6qNDkE8q4YRw/YCf0ypitTGkG5mIQ=='}]<br /> 
Previous Block Hash: cda70d709fea496a88f01b8718e86737809f0fa727cf688e107443987bb4800a<br /> 
Metadata: <br /> 
Hash Target: 000fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff<br /> 
Nonce: 4187<br /> 
Block Hash: 000f36efdccfa59f040928a62f876d31243303b5ff87bedaf9c91ff8b62a8dd5<br /> 
, <br /> 
Block index: 2<br /> 
Timestamp: 1671689926.014262<br /> 
Transactions: [{'message': {'sender': 'alice', 'receiver': 'dave', 'value': 20, 'tx_metadata': '', 'nonce': 2}, 'signature': 'V+rW4jxyuTOQJ/vk1EcN7OR0KvBDT9B5zLCP0n9w6r71DRFtEr6AQ3tyGb3WLQ2QW75wMb31pLZ0gy0zanUOGy0flIIdE4BloXFSsHbzc8ocl3CJLCpyCyXtOSCAjcIKb647CqtCPdq/IiWHikExTmo7sQp8cNnHLgcdMYMC6bE5iPNlsLYP66zv05ASXRtPyMYcKmAj7ltIoKRTWKSZM1ZXh92UOr5S9uxhLQ2re8K/9ZGTr0qH7oJ6Mw0HuxkeSdJBoz4BwSksd9SJVy7NDmmY193DqU6lWvaKcN8v2SvwAj2Bog4sNCMoFR1azJUu8nrvAmpGcxmUG8rG6x09vQ=='}, {'message': {'sender': 'dave', 'receiver': 'carol', 'value': 35, 'tx_metadata': '', 'nonce': 1}, 'signature': 'A0E9Ncr7roVKKNyZo4J6VgEC+vy+F0FChjcwL52ns4APVcfkgyswII8wdeLaSW5bMk+HuAOfJgPSPwJDyQ4X0f5sdxt6szio16IvQekSq51dpnQa5RARgpM5syKz1QGddFB7N2hPgJQ2D2qmYzrEdy/m6e83JMqTzS7RPf8+8G/UByShAEM1p2QKJRjMWhsijPcbHPcPIu/o62EQMi0WRNRTH6ThZ2AsTM3D2NXD1LVjaHMXYgqkTe/xj70s+tvdIy0IzYIuiCI7Tvdw+5CRm1qYJhz8HYMVo5IWb8uJ2+XJugwTok1n4SgDEYGCou2dP/ZHyyJnZq+RB/4Cihsg7Q=='}]<br /> 
Previous Block Hash: 000f36efdccfa59f040928a62f876d31243303b5ff87bedaf9c91ff8b62a8dd5
Metadata: <br /> 
Hash Target: 000fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff<br /> 
Nonce: 7620<br /> 
Block Hash: 0007c52648bc7c0d070b1e24b951961e400f025a847432e8a705ab000a697f66<br /> 
]<br /> 
<br /> 
Pending Transactions: []<br /> 
<br /> 
[{'id': 'alice', 'balance': 110}, {'id': 'bob', 'balance': 90}, {'id': 'carol', 'balance': 115}, {'id': 'dave', 'balance': 85}]<br /> 
Validation successful<br /> 

    