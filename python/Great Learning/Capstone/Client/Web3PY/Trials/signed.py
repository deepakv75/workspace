import json
from web3 import Web3
from web3.middleware import geth_poa_middleware
from web3.exceptions import ContractLogicError 
w3 = Web3(Web3.HTTPProvider('http://127.0.0.1:8545'))
w3.middleware_onion.inject(geth_poa_middleware, layer=0)
#print(w3.isConnected())
f = open('AAI.abi')
abi = json.load(f)
#print(abi)

chain_id = 6677
address = Web3.toChecksumAddress("0x0699e4faa06c7877f318e3f24e99b92bb7bbf954")
contact_address = Web3.toChecksumAddress("0xF28cB57b5945e22361bEA438CD1E8744ee9dE11a")

f = open("UTC--2023-02-27T05-05-28.278880000Z--0699e4faa06c7877f318e3f24e99b92bb7bbf954", "r")
encrypted_key = f.read()
private_key = w3.eth.account.decrypt(encrypted_key, '123456')

#print(private_key)

try:
    deployed_contract = w3.eth.contract(address=contact_address, abi=abi)
    nonce = w3.eth.get_transaction_count(address)
    txn = deployed_contract.functions.AddFlightRoute(
        "6E2888", "DEL", "BOM", "02:00:00", "04:15:00",10, 5
        ).build_transaction({
            'chainId': '0x1a15',
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': address,
            })
    #"chainId": chain_id, "from": address, "gasPrice": w3.eth.gas_price, "nonce": nonce 
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    print(txn)
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    #print(signed_txn)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_log =  deployed_contract.events.FlightRouteAdded().processReceipt(tx_receipt)
    print(rich_log[0]['args'])
except ContractLogicError as e:
    print(e)
