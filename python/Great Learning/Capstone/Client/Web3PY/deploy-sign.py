from solcx import compile_standard, install_solc
import json
from web3 import Web3
from web3.middleware import geth_poa_middleware


with open("AAI-ver2.0.sol", "r") as file:
    contact_list_file = file.read()

install_solc(version="latest", show_progress=True, solcx_binary_path=None)

compiled_sol = compile_standard(
    {
        "language": "Solidity",
        "sources": {"AAI-ver2.0.sol": {"content": contact_list_file}},
        "settings": {
            "optimizer": {
               "enabled": True,
               "runs" : 200
            },
            
            "outputSelection": {
                "*": {
                    "*": [
                        "abi",
                        "metadata",
                        "evm.bytecode",
                        "evm.bytecode.sourceMap",
                    ]  # output needed to interact with and deploy contract
                }
            }
        },
    },
    solc_version="0.8.0",
)

with open("compiler_output.json", "w") as file:
    json.dump(compiled_sol, file)

# get bytecode
bytecode = compiled_sol["contracts"]["AAI-ver2.0.sol"]["AAI"]["evm"]["bytecode"]["object"]

# get abi
abi = json.loads(
    compiled_sol["contracts"]["AAI-ver2.0.sol"]["AAI"]["metadata"]
)["output"]["abi"]

# For connecting to ganache
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))
w3.middleware_onion.inject(geth_poa_middleware, layer=0)
chain_id = 6677
aai_address = "0x6a6610EB4559f72448B1d6def89ceDead5b1974a"

# Load aai accounts
with open("./keystore/UTC--2023-02-17T02-20-03.725308000Z--6a6610eb4559f72448b1d6def89cedead5b1974a", "r") as keyfile:
    encrypted_key = keyfile.read()
    private_key = w3.eth.account.decrypt(encrypted_key, '123456')

# Create the contract in Python
ContactList = w3.eth.contract(abi=abi, bytecode=bytecode)
# Get the latest transaction
nonce = w3.eth.getTransactionCount(aai_address)
# build transaction
transaction = ContactList.constructor().buildTransaction(
    {"chainId": chain_id, "gasPrice": w3.eth.gas_price, "from": aai_address, "nonce": nonce}
)
# Sign the transaction
sign_transaction = w3.eth.account.sign_transaction(transaction, private_key=private_key)
print("Deploying Contract!")
# Send the transaction
transaction_hash = w3.eth.send_raw_transaction(sign_transaction.rawTransaction)
# Wait for the transaction to be mined, and get the transaction receipt
print("Waiting for transaction to finish...")
transaction_receipt = w3.eth.wait_for_transaction_receipt(transaction_hash)
print(f"Done! Contract deployed to {transaction_receipt.contractAddress}")

