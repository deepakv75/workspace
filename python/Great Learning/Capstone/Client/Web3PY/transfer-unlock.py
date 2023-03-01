from web3 import Web3
from web3.middleware import geth_poa_middleware
from web3.exceptions import ContractLogicError


# Connecting to the network
w3 = Web3(Web3.HTTPProvider('http://127.0.0.1:8545'))
w3.middleware_onion.inject(geth_poa_middleware, layer=0)
print(w3.isConnected())

deepak_address = Web3.toChecksumAddress('0x10297c8905B4c3762385dD2CBa6810856521235a')
alira_address = Web3.toChecksumAddress('0x471042971FD441D75CAfA3Dd30a94d864df08229')

try:

   
    # Unlock deepak accounts
    w3.geth.personal.unlock_account(deepak_address, '123456')

   
    # Transfer Ether from deepak to alira
    txn = {
        "from" : deepak_address,
        "to" : alira_address,
        "value" : 10000000000000000000
    }
    
    tx_hash=w3.eth.send_transaction(txn)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    print(tx_receipt)
    print(w3.eth.get_balance(deepak_address))
    print(w3.eth.get_balance(alira_address))

    
except Exception as e:
    print(e)
