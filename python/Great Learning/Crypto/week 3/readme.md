Current Code has 2 classes:

1. Block
2. BlockChain

1. Block - use to create individual block, that is adding transaction, creating block hash and mine it - following functions are given:
 - hash_block() - to create a hash for the block by serialing and jsonified the block content
 - mine_block() - to create POW simulation to find the hash below then the target hash

2. BlockChain - use to create complete block chain
    - create_genesis_block() - to create a first block
    - create_new_transaction() - to create a tranasaction 
    - create_new_block() - to create a new block
    - validate_blockchain() - to validate the complete block chain

Aim - is to

So we will be modifying this code completely to simulate the complete bitcoin and etherum blockcahin. (we will try to reach as close as the real blockchain)

So we will be implementing the following concepts of the Blockchain
1. Account (User Address Creation) / Wallet
2. Generating PK/PU keys for the User
3. Digitally signed the transactions
4. Creating Merkel tree root for the transactions
5. Memory Pool
6. UTXO Database (2 exercise)
7. 

https://www.geeksforgeeks.org/getter-and-setter-in-python/

PK Key -> PU key -> Address


More to understand
-------------------

HASH - size (bytes) and length (char) of hash - ?????
Indivial User/Account Addresss (Wallet Address) - 

https://www.abra.com/blog/crypto-address-formats/


Wallet () -> couple of Addresses (Accounts)


chainstate/utxo database -> RAM memory

user address - > every transactions

Transactions 1 .                Transaction 2

1. Input -> 2. Output (UTXO) ----->    1. Input -> 2. Output


Transactions
1. Block
2. Timestamp
3. Index in Block
4. Input value - (0 in case of coinbase)
5. Output value - (total outflow)
6. Fee 
7. Mined Value

Transaction Attributs
1. Input - (Total inputs)
2. Output - (Total outputs)
3. Tx. coinbase - true
4. Tx size - (don't know)
5. Tx Vsize - (don't know)
6. Tx weight - (don't know)
7. Tx verstion - (don't know)
8. Tx Locktime - (don't know)

Inputs

1. Address
2. Amount
3. Input Index 

Output

1. Address
2. Amount
3. Output Index 




UTXO database (All the tranaction for unspent money)

1. User Address
2. Transaction Hash
3. Output Index of That Tranaxtion
4. Amount


User Account - > User Address -> (All the transcation) (inflow/outflow)

Block - > Transaction -> Output Index -> (take out that address inflow)

https://river.com/learn/bitcoins-utxo-model/


Coin (Coinbase (bitcoin generation) + fee (Transaction from user))

Input + Output

Transactions

Block

Blockchain


User Address (Actor in all these chains)


https://iq.opengenus.org/generating-wallet-address-from-private-key/

https://gist.github.com/deepakv75/5de51e7777f3a05034df7b330340aa8e

https://medium.com/coinmonks/bitcoin-address-generation-on-python-e267df5ff3a3

---------------------------------------------------------------

Alogo for creating PK/PU

1. DSA -> compression / hash mechanism (SHA256)
2. RSA -> compression / hash mechanism (SHA256)
3. ECDSA (secp256Kp1) Keccak-256

Signature Alogo <- Hash Alogo -> Store in compressed (PEM/DER)

Store formats (PEM / DER)

DER (r and s)


"CIPHER" -> deepak and srimati / SALT (Password)

"Great Learning"  + "CIPHER" = > Encrypted version and ecrypted

XDAFDFSDFDSFDSFDSFDSFDSFDFDFD

CIPHER -> "Great Learning"


-----------------------------------

HASH -> "Great Learning" + "SALT" => adfdsfdsfdsfdfdfsdfafsdfd "password"


Srimathi - "Great Learning" + "SALT" => adfdsfdsfdsfdfdfsdfafsdfd

Private Key - > RSA => HASH digest() (SALT)

RSA = HASH DIGEST random number for creating you PK

---------------------------------------

Static classes - you don't require to create object (same memory)
Abstract class - It empty method structure of class you can extend the class (implementation of functionality)
Interfaces - Help language to implement multiple inheritance

"Dependency Ingestion" - > provide obj at runtime spring -> java

"Error and Exception Handling" - language / framework









Account 
1. PK key created - (Entropy)
2. Pub kye store - Blockchain (presistent)
3. Address - store Blockchain (persistent)



b'sfdsfsafsdwr3223423233'\34343\34343\\34'

b'23e23232e233222'

decode

23e23232e233222