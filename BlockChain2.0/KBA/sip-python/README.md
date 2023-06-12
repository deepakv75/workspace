# Developing Ethereum based decentralized applications using Python and Vyper.

## 🛠 Built With

<div align="left">
<a href="https://docs.python.org/3/" target="_blank" rel="noreferrer"><img src="https://raw.githubusercontent.com/DEMYSTIF/DEMYSTIF/main/assets/icons/python.svg" width="36" height="36" alt="Python" /></a>
<a href="https://eth-brownie.readthedocs.io/en/stable/" target="_blank" rel="noreferrer"><img src="https://raw.githubusercontent.com/DEMYSTIF/DEMYSTIF/main/assets/icons/ethereum.svg" width="36" height="36" alt="Ethereum" /></a>
<a href="https://docs.vyperlang.org/en/stable/" target="_blank" rel="noreferrer"><img src="https://raw.githubusercontent.com/DEMYSTIF/DEMYSTIF/main/assets/icons/vyper.svg" width="36" height="36" alt="Vyper" /></a>
</div>

## ⚙️ Run Locally

Run a blockchain ganache

Install MySql for ubuntu

```bash
sudo apt install mysql-server
sudo systemctl start mysql.service
```

ENV Variables assign proper values for all in settings.py in django

```bash
EVM_ENDPOINT = 'HTTP://13.127.18.45:8545'  
CHAIN_ID = 12345
IPFS_ENDPOINT = "http://13.127.18.45:5001"
IPFS_FOLDER = "https://ipfs.io/ipfs/QmQkb3DWw7TLE6kRddy3vw1Jeth2josirDo3dpomaqkaiZ/"

MARKETPLACE_OWNER_ADDRESS = '0xe2E262BAe5eD9B95EB1128b4a6B592343FdbDb33'
MARKETPLACE_OWNER_PK = 'IjB4NjEwM2UyMzA3MzRkMWQ0MTU5YzQ0MDYzYTVhOWE0YjFiN2I2MmJjMDQ4ZGI0YWZmZjZjMWY4YTI1MmJhYTA5NSI:1q1jLy:D7sd8xkKltBVuV08VZcy2LsTsPG90A7r23LL4j3FC8Q'
CONTRACT_ADDRESS = "0x59e7b375f38f3F1d0b6ABF082a772f1c2cE6B442"
MARKETPLACE_CONTRACT_ADDRESS = '0xA2Dc99D23f10f9E15AcA59470AC35F7d21a8B555'
```
deployment contract

```bash
KBANFT - main contract written in vyper. it has all the functions of approve, transferform, setBaseURI etc.
KBANFTMarketplace - it has all the functions of listing, buyNft etc.
```

Compile contracts in brownie and deploy it in ganache-GUI. Add KBANFT contract address in CONTRACT_ADDRESS variable in settings.py file in django and KBANFTMarketplace contract address in MARKETPLACE_CONTRACT_ADDRESS ENV variable.Add abi files for contracts in contract/abi folder in django


## 📜 License

Distributed under the MIT License.


