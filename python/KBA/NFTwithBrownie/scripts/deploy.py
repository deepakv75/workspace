from brownie import KBANFT

def main():
    return KBANFT.deploy("https://ipfs.io/ipfs/QmTHGF1EHn3kPkctMfqhuumyZjwfo5dsd6fCAuMVHMkcTK/", {'from': "0x4B77C85649c9dcE6F3D7a47418Fc97384CBC64D6"})