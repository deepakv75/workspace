const fs = require('fs');
const solc = require('solc');
const ethers = require("ethers");

const source = fs.readFileSync('AAI-ver2.0.sol', 'utf8');

const input = {
    language: 'Solidity',
    sources: {
       'AAI-ver2.0.sol': {
          content: source,
       },
    },
    settings: {
        "optimizer": {
            "enabled": true,
            "runs" : 200
        },
       outputSelection: {
          '*': {
             '*': [
                "abi",
                "metadata",
                "evm.bytecode",
                "evm.bytecode.sourceMap",
            ],
          },
       },
    },
 };
 const tempFile = JSON.parse(solc.compile(JSON.stringify(input)));
 const contractFile = tempFile.contracts['AAI-ver2.0.sol']['AAI'];

const bytecode = contractFile.evm.bytecode.object;
const abi = contractFile.abi;

// Connecting the RPC-Provider
const provider = new ethers.providers.JsonRpcProvider("http://localhost:8545");
console.log(provider.connection);

// AAI Addresss
aai_address = ethers.utils.getAddress('0x6a6610EB4559f72448B1d6def89ceDead5b1974a')
 // Unlock AAI account for send transaction

const deploy = async () => {
    
    // Load the AAI UTC file
   const jsonFile = fs.readFileSync('./keystore/UTC--2023-02-17T02-20-03.725308000Z--6a6610eb4559f72448b1d6def89cedead5b1974a', 'utf8');

    // Load AAI account for send transaction
    var wallet = await new ethers.Wallet.fromEncryptedJson(jsonFile, "123456");
    const aai = await wallet.connect(provider);

    const aai_contract = new ethers.ContractFactory(abi, bytecode, aai);

    aai.getChainId().then((id) => {console.log(id)});
    
  
    // 8. Send tx (initial value set to 5) and wait for receipt
    const contract = await aai_contract.deploy();
    const txReceipt = await contract.deployTransaction.wait();
    console.log(`Contract deployed at address: ${txReceipt.contractAddress}`);
    
  
    
};

deploy();