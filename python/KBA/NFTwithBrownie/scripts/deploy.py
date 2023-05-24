from brownie import KBANFT, KBANFTMarketPlace,  MyContract, accounts, config

def main():
    acct = accounts.add(config['wallets']['from_key'])
    KBANFTMarketPlace.deploy({'from': acct})
    KBANFT.deploy({'from': acct})
    return MyContract.deploy({'from': acct})
