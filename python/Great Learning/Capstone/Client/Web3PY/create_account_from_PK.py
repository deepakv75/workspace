from web3 import Web3
from web3.exceptions import ContractLogicError



# Connecting to the network
w3 = Web3(Web3.HTTPProvider('HTTP://127.0.0.1:7545'))
print(w3.isConnected())
chain_id = 1337
try:
    acct = w3.eth.account.from_key('0x6103e230734d1d4159c44063a5a9a4b1b7b62bc048db4afff6c1f8a252baa095')
    print(w3.eth.get_balance(acct.address))
    from_address = Web3.toChecksumAddress('0x88EE8115a2AF30De75012D8Fd57E30d9D1f98aF5')
    from_pk ="6f86009490df6b5049ad9806eab6885be73a1025ff30aaaea1ccb1808cd80524"
    to_address = Web3.toChecksumAddress(acct.address)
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
except Exception as e:
    print(e)

