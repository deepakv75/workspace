from solcx import compile_standard, install_solc
import json
from web3 import Web3
from web3.middleware import geth_poa_middleware
from web3.exceptions import ContractLogicError

# Connecting to the network
w3 = Web3(Web3.HTTPProvider('http://13.126.39.6:8545'))
w3.middleware_onion.inject(geth_poa_middleware, layer=0)
print(w3.isConnected())

# loading the ABI
with open('AAI.abi') as keyfile:
    abi = keyfile.read()
 
# AAI Addresss
aai_address = Web3.toChecksumAddress('0x6a6610EB4559f72448B1d6def89ceDead5b1974a')
# Airline Address
indigo_address = Web3.toChecksumAddress('0x8012EBdff2C54324c608D73a8E8bB16d9c263b4C')
vistara_address = Web3.toChecksumAddress('0xc23C267E6AfA4ceBfd703AE87d2Ee0fB128c0EEf')
ai_address = Web3.toChecksumAddress('0x15BCC9cEeeF977aa31ebd9d6b5eB7Eef995FdD71')
# Customer Address
deepak_address = Web3.toChecksumAddress('0x10297c8905B4c3762385dD2CBa6810856521235a')
alira_address = Web3.toChecksumAddress('0x471042971FD441D75CAfA3Dd30a94d864df08229')
sudershan_address = Web3.toChecksumAddress('0x2e557763A6Ca560307De1820c1bCCE6d9E5abA72')
srimathi_address = Web3.toChecksumAddress('0x8404F1A6654fa8C567a2138d2Ce0234f90277683')
abhinay_address = Web3.toChecksumAddress('0x7706b51CF2f7d2Cf43b3844838d26473a9Bc785A')
jipsy_address = Web3.toChecksumAddress('0xD4D165dEC45406FC15e1E5692545F2aF9760eb45')
# AAI Contract Addres


try:

    # Deploying the Contract
    with open("AAI-ver2.0.sol", "r") as file:
            aai_sol_file = file.read()

    install_solc(version="latest", show_progress=True, solcx_binary_path=None)

    compiled_sol = compile_standard(
        {
            "language": "Solidity",
            "sources": {"AAI-ver2.0.sol": {"content": aai_sol_file}},
            "settings": {
                "optimizer": {
                "enabled": True,
                "runs" : 200
                },
                
                "outputSelection": {
                    "*": {
                        "*": [
                            "abi",
                            "metadata",
                            "evm.bytecode",
                            "evm.bytecode.sourceMap",
                        ]  # output needed to interact with and deploy contract
                    }
                }
            },
        },
        solc_version="0.8.0",
    )

    with open("compiler_output.json", "w") as file:
        json.dump(compiled_sol, file)

    # get bytecode
    bytecode = compiled_sol["contracts"]["AAI-ver2.0.sol"]["AAI"]["evm"]["bytecode"]["object"]

    # get abi
    abi = json.loads(
        compiled_sol["contracts"]["AAI-ver2.0.sol"]["AAI"]["metadata"]
    )["output"]["abi"]

    # Unlock aai accounts
    w3.geth.personal.unlock_account(aai_address, '123456')

    # Create the contract in Python
    ContactList = w3.eth.contract(abi=abi, bytecode=bytecode)
    print("Deploying Contract!")
    # transaction
    transaction_hash = ContactList.constructor().transact({'from' : aai_address})
    # Wait for the transaction to be mined, and get the transaction receipt
    print("Waiting for transaction to finish...")
    transaction_receipt = w3.eth.wait_for_transaction_receipt(transaction_hash)
    print(f"Done! Contract deployed to {transaction_receipt.contractAddress}")

    # Contract address
    contract_address = Web3.toChecksumAddress(transaction_receipt.contractAddress)
    # Get the aai contract  
    aai_contract=w3.eth.contract(address=contract_address, abi=abi)

    # Register Airline

    # Indigo Registration
    
    tx_hash=aai_contract.functions.RegisterAirline("6E", "Indigo", indigo_address).transact({'from': aai_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.AirlineRegistered().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    
    
    # Vistara Registration
    
    tx_hash=aai_contract.functions.RegisterAirline("UK", "Vistara", vistara_address).transact({'from': aai_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.AirlineRegistered().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    
    
    # AI Registration
    
    tx_hash=aai_contract.functions.RegisterAirline("AI", "Air India", ai_address).transact({'from': aai_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.AirlineRegistered().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    

    # Add Flight Route, Flights and Flight Seats
    
    # Unlock indigo accounts
    w3.geth.personal.unlock_account(indigo_address, '123456')

    # Add Indigo Flight Details
    # Flight Route
    tx_hash=aai_contract.functions.AddFlightRoute("6E2716", "DEL", "BOM", "02:00:00", "04:15:00",10, 5 ).transact({'from': indigo_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightRouteAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # Fight
    tx_hash=aai_contract.functions.AddFlight("6E2716", "2023-02-14", 1676340000, 1676348100).transact({'from': indigo_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # Fligt Seats
    # ECONOMY
    tx_hash=aai_contract.functions.AddFlightSeats("6E2716","2023-02-14", "ECONOMY", 150, 2000000000000000000).transact({'from': indigo_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightSeatsAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # BUSINESS
    tx_hash=aai_contract.functions.AddFlightSeats("6E2716", "2023-02-14", "BUSINESS", 50, 5000000000000000000).transact({'from': indigo_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightSeatsAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])


    # Unlock vistara accounts
    w3.geth.personal.unlock_account(vistara_address, '123456')

    # Add vistara Flight Details
    # Flight Route
    tx_hash=aai_contract.functions.AddFlightRoute("UK995", "DEL", "BOM", "10:20:00", "12:35:00", 4, 2).transact({'from': vistara_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightRouteAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # Fight
    tx_hash=aai_contract.functions.AddFlight("UK995", "2023-02-14", 1676370000, 1676378100).transact({'from': vistara_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # Fligt Seats
    # ECONOMY
    tx_hash=aai_contract.functions.AddFlightSeats("UK995", "2023-02-14", "ECONOMY", 150, 2000000000000000000).transact({'from': vistara_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightSeatsAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # BUSINESS
    tx_hash=aai_contract.functions.AddFlightSeats("UK995", "2023-02-14", "BUSINESS", 50, 5000000000000000000).transact({'from': vistara_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightSeatsAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # FIRST_CLASS
    tx_hash=aai_contract.functions.AddFlightSeats("UK995", "2023-02-14", "FIRST_CLASS", 10, 8000000000000000000).transact({'from': vistara_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightSeatsAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])     

    # Unlock ai accounts
    w3.geth.personal.unlock_account(ai_address, '123456')

    # Add ai Flight Details
    # Flight Route
    tx_hash=aai_contract.functions.AddFlightRoute("AI678", "DEL", "BOM", "09:00:00", "11:20:00", 15, 3).transact({'from': ai_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightRouteAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # Fight
    tx_hash=aai_contract.functions.AddFlight("AI678", "2023-02-14", 1676365200, 1676373600).transact({'from': ai_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # Fligt Seats
    # ECONOMY
    tx_hash=aai_contract.functions.AddFlightSeats("AI678", "2023-02-14", "ECONOMY", 150, 2000000000000000000).transact({'from': ai_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightSeatsAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # BUSINESS
    tx_hash=aai_contract.functions.AddFlightSeats("AI678", "2023-02-14", "BUSINESS", 50, 5000000000000000000).transact({'from': ai_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightSeatsAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # FIRST_CLASS
    tx_hash=aai_contract.functions.AddFlightSeats("AI678", "2023-02-14", "FIRST_CLASS", 10, 8000000000000000000).transact({'from': ai_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightSeatsAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])   

    # Unlock deepak accounts
    w3.geth.personal.unlock_account(deepak_address, '123456')

    # Registring deepak as customer
    tx_hash=aai_contract.functions.RegisterCustomer("Deepak Verma", "deepakv75@gmail.com").transact({'from': deepak_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.CustomerRegistered().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

    # Unlock alira accounts
    w3.geth.personal.unlock_account(alira_address, '123456')

    # Registring alira as customer
    tx_hash=aai_contract.functions.RegisterCustomer("Huzefa I Rangwala", "huzefa.i.rangwala@gmail.comm").transact({'from': alira_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.CustomerRegistered().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

    # Unlock srimathi accounts
    w3.geth.personal.unlock_account(srimathi_address, '123456')

    # Registring srimathi as customer
    tx_hash=aai_contract.functions.RegisterCustomer("Srimathi Chanrasekaran", "shreevnr@gmail.com").transact({'from': srimathi_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.CustomerRegistered().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

    # Unlock sudershan accounts
    w3.geth.personal.unlock_account(sudershan_address, '123456')

    # Registring sudershan as customer
    tx_hash=aai_contract.functions.RegisterCustomer("Sudershan Shastri", "sudershanshastri@gmail.com").transact({'from': sudershan_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.CustomerRegistered().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

    # Unlock abhinay accounts
    w3.geth.personal.unlock_account(abhinay_address, '123456')

    # Registring abhinay as customer
    tx_hash=aai_contract.functions.RegisterCustomer("Abhinay Kumar", "abhinayrevuru@gmail.com").transact({'from': abhinay_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.CustomerRegistered().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

    # Unlock jipsy accounts
    w3.geth.personal.unlock_account(jipsy_address, '123456')

    # Registring jipsy as customer
    tx_hash=aai_contract.functions.RegisterCustomer("Jipsy Sagotra", "jipsy.sagotra@greatlearning.in").transact({'from': jipsy_address})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.CustomerRegistered().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

except ContractLogicError as e:
    print(e)
