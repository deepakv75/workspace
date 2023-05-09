from web3 import Web3
from web3.exceptions import ContractLogicError



# Connecting to the network
w3 = Web3(Web3.HTTPProvider('HTTP://127.0.0.1:7545'))
print(w3.isConnected())
chain_id = 1337
try:
    w3.eth.account.enable_unaudited_hdwallet_features()
    acct, mnemonic = w3.eth.account.create_with_mnemonic()
    print(acct.address)
    print(acct.key.hex())
    print(mnemonic)
    print(type(acct))
    from_address = Web3.toChecksumAddress('0x3b1F6aDA7E1A666d15e31506eCefe32e3Feee05a')
    from_pk ="5271d0c91e5401a1301156a674c9395b6883c18fb87e7a9b113a4f8017b18692"
    to_address = Web3.toChecksumAddress(acct.address)
    acc2 = w3.eth.account.from_mnemonic(mnemonic)
    print(acc2.address)
    # Transfer Ether from deepak to alira
    nonce = w3.eth.get_transaction_count(from_address)
    txn = {
        "chainId" : chain_id,
        "from" : from_address,
        "to" : to_address,
        "value" : 10000000000000000000,
        "gasPrice": w3.eth.gas_price,
        "nonce" : nonce
    }
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=from_pk)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    print(tx_receipt)
    print(w3.eth.get_balance(from_address))
    print(w3.eth.get_balance(to_address))
    acc3 = w3.eth.account.from_key(acc2.key)
    print(acc3.address)
    
except Exception as e:
    print(e)

