from web3 import Web3

provider_rpc = {
    "development": "http://127.0.0.1:8545",
    "alphanet": "https://rpc.api.moonbase.moonbeam.network",
}
web3 = Web3(Web3.HTTPProvider(provider_rpc["development"]))  # Change to correct network

with open('UTC--2023-02-27T05-05-28.278880000Z--0699e4faa06c7877f318e3f24e99b92bb7bbf954') as keyfile:
    encrypted_key = keyfile.read()
    private_key = web3.eth.account.decrypt(encrypted_key, '123456')

account_from = {
    "private_key": private_key,
    "address": "0x0699E4fAA06C7877f318E3F24e99b92bb7Bbf954",
}
address_to = "0x227f6b4961D6bAE93666a12513DFeE1ADd69DE3D"

print(
    f'Attempting to send transaction from { account_from["address"] } to { address_to }'
)

tx_create = web3.eth.account.signTransaction(
    {
        "chainId": 6677,
        "nonce": web3.eth.getTransactionCount(account_from["address"]),
        "gasPrice": 0,
        "gas": 21000,
        "to": address_to,
        "value": web3.toWei("1000", "ether"),
    },
    account_from["private_key"],
)

tx_hash = web3.eth.sendRawTransaction(tx_create.rawTransaction)
tx_receipt = web3.eth.waitForTransactionReceipt(tx_hash)

print(f"Transaction successful with hash: { tx_receipt.transactionHash.hex() }")