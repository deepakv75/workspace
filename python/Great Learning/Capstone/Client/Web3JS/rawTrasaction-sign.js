const Web3 = require('web3');
const fs = require('fs');

// Connecting the RPC-Provider
const web3 = new Web3("http://localhost:8545"); 

// AAI Addresss
aai_address = web3.utils.toChecksumAddress('0x6a6610EB4559f72448B1d6def89ceDead5b1974a')
// Airline Address
indigo_address = web3.utils.toChecksumAddress('0x8012EBdff2C54324c608D73a8E8bB16d9c263b4C')
vistara_address = web3.utils.toChecksumAddress('0xc23C267E6AfA4ceBfd703AE87d2Ee0fB128c0EEf')
ai_address = web3.utils.toChecksumAddress('0x15BCC9cEeeF977aa31ebd9d6b5eB7Eef995FdD71')
// Customer Address
deepak_address = web3.utils.toChecksumAddress('0x10297c8905B4c3762385dD2CBa6810856521235a')
alira_address = web3.utils.toChecksumAddress('0x471042971FD441D75CAfA3Dd30a94d864df08229')
sudershan_address = web3.utils.toChecksumAddress('0x2e557763A6Ca560307De1820c1bCCE6d9E5abA72')
srimathi_address = web3.utils.toChecksumAddress('0x8404F1A6654fa8C567a2138d2Ce0234f90277683')
abhinay_address = web3.utils.toChecksumAddress('0x7706b51CF2f7d2Cf43b3844838d26473a9Bc785A')
jipsy_address = web3.utils.toChecksumAddress('0xD4D165dEC45406FC15e1E5692545F2aF9760eb45')
// AAI Contract Addres
contract_address = web3.utils.toChecksumAddress('0xC1820e41dBBdD178a3a7d2AC076148fbad23d699')

seeder = async() => {
    
    var abi = JSON.parse(fs.readFileSync("AAI.abi"));   
    const aai_contract = await new web3.eth.Contract(abi, contract_address);
    //console.log(await web3.eth.getBalance(aai_contract._address))
    // Unlock AAI account for send transaction
    var jsonFile = JSON.parse(fs.readFileSync("./keystore/UTC--2023-02-17T02-20-03.725308000Z--6a6610eb4559f72448b1d6def89cedead5b1974a"));  
    const aai = await web3.eth.accounts.decrypt(jsonFile, "123456")
    var nonce= await web3.eth.getTransactionCount(aai_address)
  
    var data=aai_contract.options.jsonInterface.find((token) => {
        return token.type === 'event' && token.name === 'AirlineRegistered';
      });

    var method = aai_contract.methods.RegisterAirline("AI77", "Air India", alira_address)

    var txn = await web3.eth.accounts.signTransaction(
        {
          to: contract_address,
          data: method.encodeABI(),
          gas: await method.estimateGas({from:aai_address}),
          nonce: nonce
        },
        aai.privateKey
      );
    
      
    
    // Register Indigo and add flight data
    await web3.eth.sendSignedTransaction(txn.rawTransaction)
        .then(async (receipt) => {
            console.log(receipt.logs);
            console.log(web3.eth.abi.decodeLog(data.inputs,receipt.logs.data,receipt.logs.topics))

        })
        .catch((error) =>{
            console.log(error);
        })
            
}

seeder();