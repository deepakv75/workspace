from brownie import KBANFT, KBANFTMarketPlace, accounts, config

def main():
    acct = accounts.add(config['wallets']['from_key'])
    KBANFTMarketPlace.deploy({'from': acct})
    return KBANFT.deploy({'from': acct})
    
