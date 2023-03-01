import json
from web3 import Web3

# get abi
f = open('AAI.abi')
abi = json.load(f)

# For connecting to ganache
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))
chain_id = 6677
address = Web3.toChecksumAddress("0x0699e4faa06c7877f318e3f24e99b92bb7bbf954")
contact_address = Web3.toChecksumAddress("0x2D7D45d44FDfb716a3B7179B2c944A94a643aa4D")

f = open("UTC--2023-02-27T05-05-28.278880000Z--0699e4faa06c7877f318e3f24e99b92bb7bbf954", "r")
encrypted_key = f.read()
private_key = w3.eth.account.decrypt(encrypted_key, '123456')

# Create the contract in Python
ContactList = w3.eth.contract(address=contact_address, abi=abi)
# Get the latest transaction
nonce = w3.eth.getTransactionCount(address)

contact_list = w3.eth.contract(address=contact_address, abi=abi)
store_contact = contact_list.functions.AddFlightRoute(
        "6E2718", "DEL", "BOM", "02:00:00", "04:15:00",10, 5
).build_transaction({"chainId": chain_id, "from": address, "gasPrice": w3.eth.gas_price, "nonce": nonce + 1})

# Sign the transaction
sign_store_contact = w3.eth.account.sign_transaction(
    store_contact, private_key=private_key
)
# Send the transaction
send_store_contact = w3.eth.send_raw_transaction(sign_store_contact.rawTransaction)

transaction_receipt = w3.eth.wait_for_transaction_receipt(send_store_contact)

#print(contact_list.functions.retrieve().call())
