from web3 import Web3
from web3.middleware import geth_poa_middleware
from web3.exceptions import ContractLogicError


# Connecting to the network
w3 = Web3(Web3.HTTPProvider('http://127.0.0.1:8545'))
w3.middleware_onion.inject(geth_poa_middleware, layer=0)
print(w3.isConnected())
chain_id = 6677
# Load deepak accounts


deepak_address = Web3.toChecksumAddress('0x10297c8905B4c3762385dD2CBa6810856521235a')
alira_address = Web3.toChecksumAddress('0x471042971FD441D75CAfA3Dd30a94d864df08229')

try:

    with open("./keystore/UTC--2023-02-17T02-20-11.154769000Z--10297c8905b4c3762385dd2cba6810856521235a", "r") as keyfile:
        encrypted_key = keyfile.read()
        private_key = w3.eth.account.decrypt(encrypted_key, '123456')

   
    # Transfer Ether from deepak to alira
    nonce = w3.eth.get_transaction_count(deepak_address)
    txn = {
        "chainId" : chain_id,
        "from" : deepak_address,
        "to" : alira_address,
        "value" : 10000000000000000000,
        "gasPrice": w3.eth.gas_price,
        "nonce" : nonce
    }
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    print(tx_receipt)
    print(w3.eth.get_balance(deepak_address))
    print(w3.eth.get_balance(alira_address))

    
except Exception as e:
    print(e)
