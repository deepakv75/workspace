from web3 import Web3
from web3.middleware import geth_poa_middleware
from web3.exceptions import ContractLogicError
import json

# Connecting to the network
w3 = Web3(Web3.HTTPProvider('http://13.126.39.6:8545'))
w3.middleware_onion.inject(geth_poa_middleware, layer=0)
print(w3.isConnected())

# loading the ABI
with open('AAI.abi') as keyfile:
    abi = keyfile.read()
 
# Chain ID
chain_id = 14333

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
contract_address = Web3.toChecksumAddress('0x1566363e42938543746Ad075c592Df9F62826Fd8')

try:

    # Get the aai contract  
    aai_contract=w3.eth.contract(address=contract_address, abi=abi)

    # Load aai accounts
    with open("./keystore/UTC--2023-02-17T02-20-03.725308000Z--6a6610eb4559f72448b1d6def89cedead5b1974a", "r") as keyfile:
        encrypted_key = keyfile.read()
        private_key = w3.eth.account.decrypt(encrypted_key, '123456')

    # Register Airline

    # Indigo Registration
    nonce = w3.eth.get_transaction_count(aai_address)
    txn = aai_contract.functions.RegisterAirline(
        "6E", "Indigo", indigo_address
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': aai_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.AirlineRegistered().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    
    
    # Vistara Registration
    nonce = w3.eth.get_transaction_count(aai_address)
    txn = aai_contract.functions.RegisterAirline(
        "UK", "Vistara", vistara_address
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': aai_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.AirlineRegistered().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    
    # AI Registration
    nonce = w3.eth.get_transaction_count(aai_address)
    txn = aai_contract.functions.RegisterAirline(
        "AI", "Air India", ai_address
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': aai_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.AirlineRegistered().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    

    # Add Flight Route, Flights and Flight Seats
   
    # Load indigo accounts
    with open("./keystore/UTC--2023-02-17T02-20-04.662023000Z--8012ebdff2c54324c608d73a8e8bb16d9c263b4c", "r") as keyfile:
        encrypted_key = keyfile.read()
        private_key = w3.eth.account.decrypt(encrypted_key, '123456')

    # Add Indigo Flight Details
    # Flight Route
    nonce = w3.eth.get_transaction_count(indigo_address)
    txn = aai_contract.functions.AddFlightRoute(
        "6E2716", "DEL", "BOM", "02:00:00", "04:15:00",10, 5
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': indigo_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightRouteAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # Fight
    nonce = w3.eth.get_transaction_count(indigo_address)
    txn = aai_contract.functions.AddFlight(
        "6E2716", "2023-02-14", 1676340000, 1676348100
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': indigo_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # Fligt Seats
    # ECONOMY
    nonce = w3.eth.get_transaction_count(indigo_address)
    txn = aai_contract.functions.AddFlightSeats(
        "6E2716","2023-02-14", "ECONOMY", 150, 2000000000000000000
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': indigo_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightSeatsAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # BUSINESS
    nonce = w3.eth.get_transaction_count(indigo_address)
    txn = aai_contract.functions.AddFlightSeats(
        "6E2716", "2023-02-14", "BUSINESS", 50, 5000000000000000000
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': indigo_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightSeatsAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

    # Load vistara accounts
    with open("./keystore/UTC--2023-02-17T02-20-05.607794000Z--c23c267e6afa4cebfd703ae87d2ee0fb128c0eef", "r") as keyfile:
        encrypted_key = keyfile.read()
        private_key = w3.eth.account.decrypt(encrypted_key, '123456')

    # Add vistara Flight Details
    # Flight Route
    nonce = w3.eth.get_transaction_count(vistara_address)
    txn = aai_contract.functions.AddFlightRoute(
        "UK995", "DEL", "BOM", "10:20:00", "12:35:00", 4, 2
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': vistara_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightRouteAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # Fight
    nonce = w3.eth.get_transaction_count(vistara_address)
    txn = aai_contract.functions.AddFlight(
        "UK995", "2023-02-14", 1676370000, 1676378100
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': vistara_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # Fligt Seats
    # ECONOMY
    nonce = w3.eth.get_transaction_count(vistara_address)
    txn = aai_contract.functions.AddFlightSeats(
        "UK995", "2023-02-14", "ECONOMY", 150, 2000000000000000000
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': vistara_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightSeatsAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # BUSINESS
    nonce = w3.eth.get_transaction_count(vistara_address)
    txn = aai_contract.functions.AddFlightSeats(
        "UK995", "2023-02-14", "BUSINESS", 50, 5000000000000000000
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': vistara_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightSeatsAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # FIRST_CLASS
    nonce = w3.eth.get_transaction_count(vistara_address)
    txn = aai_contract.functions.AddFlightSeats(
        "UK995", "2023-02-14", "FIRST_CLASS", 10, 8000000000000000000
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': vistara_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightSeatsAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])    

    # Load ai accounts
    with open("./keystore/UTC--2023-02-17T02-20-06.535915000Z--15bcc9ceeef977aa31ebd9d6b5eb7eef995fdd71", "r") as keyfile:
        encrypted_key = keyfile.read()
        private_key = w3.eth.account.decrypt(encrypted_key, '123456')

    # Add ai Flight Details
    # Flight Route
    nonce = w3.eth.get_transaction_count(ai_address)
    txn = aai_contract.functions.AddFlightRoute(
        "AI678", "DEL", "BOM", "09:00:00", "11:20:00", 15, 3
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': ai_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightRouteAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # Fight
    nonce = w3.eth.get_transaction_count(ai_address)
    txn = aai_contract.functions.AddFlight(
        "AI678", "2023-02-14", 1676365200, 1676373600
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': ai_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # Fligt Seats
    # ECONOMY
    nonce = w3.eth.get_transaction_count(ai_address)
    txn = aai_contract.functions.AddFlightSeats(
        "AI678", "2023-02-14", "ECONOMY", 150, 2000000000000000000
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': ai_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightSeatsAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # BUSINESS
    nonce = w3.eth.get_transaction_count(ai_address)
    txn = aai_contract.functions.AddFlightSeats(
        "AI678", "2023-02-14", "BUSINESS", 50, 5000000000000000000
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': ai_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightSeatsAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    # FIRST_CLASS
    nonce = w3.eth.get_transaction_count(ai_address)
    txn = aai_contract.functions.AddFlightSeats(
        "AI678", "2023-02-14", "FIRST_CLASS", 10, 8000000000000000000
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': ai_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.FlightSeatsAdded().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
   
    # Load deepak accounts
    with open("./keystore/UTC--2023-02-17T02-20-11.154769000Z--10297c8905b4c3762385dd2cba6810856521235a", "r") as keyfile:
        encrypted_key = keyfile.read()
        private_key = w3.eth.account.decrypt(encrypted_key, '123456')

    # Registring deepak as customer
    nonce = w3.eth.get_transaction_count(deepak_address)
    txn = aai_contract.functions.RegisterCustomer(
        "Deepak Verma", "deepakv75@gmail.com"
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': deepak_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.CustomerRegistered().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])
    
    # Load alira accounts
    with open("./keystore/UTC--2023-02-17T02-20-08.397541000Z--471042971fd441d75cafa3dd30a94d864df08229", "r") as keyfile:
        encrypted_key = keyfile.read()
        private_key = w3.eth.account.decrypt(encrypted_key, '123456')

    # Registring alira as customer
    nonce = w3.eth.get_transaction_count(alira_address)
    txn = aai_contract.functions.RegisterCustomer(
        "Huzefa I Rangwala", "huzefa.i.rangwala@gmail.comm"
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': alira_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.CustomerRegistered().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

    # Ticket Buying - #1
    nonce = w3.eth.get_transaction_count(alira_address)
    txn = aai_contract.functions.BuyTicket(
        "UK995", "2023-02-14", "BUSINESS", 1
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'value' : 50000000000000000000,
            'gasPrice': w3.eth.gas_price,
            'from': alira_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.TicketIssued().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

    # Ticket Buying - #2
    nonce = w3.eth.get_transaction_count(alira_address)
    txn = aai_contract.functions.BuyTicket(
        "AI678","2023-02-14", "FIRST_CLASS", 1
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'value' : 50000000000000000000,
            'gasPrice': w3.eth.gas_price,
            'from': alira_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.TicketIssued().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

    # Load srimathi accounts
    with open("./keystore/UTC--2023-02-17T02-20-07.477707000Z--8404f1a6654fa8c567a2138d2ce0234f90277683", "r") as keyfile:
        encrypted_key = keyfile.read()
        private_key = w3.eth.account.decrypt(encrypted_key, '123456')

    # Registring srimathi as customer
    nonce = w3.eth.get_transaction_count(srimathi_address)
    txn = aai_contract.functions.RegisterCustomer(
        "Srimathi Chanrasekaran", "shreevnr@gmail.com"
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': srimathi_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.CustomerRegistered().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

    # Ticket Buying - #1
    nonce = w3.eth.get_transaction_count(srimathi_address)
    txn = aai_contract.functions.BuyTicket(
        "6E2716","2023-02-14", "ECONOMY", 4
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'value' : 50000000000000000000,
            'gasPrice': w3.eth.gas_price,
            'from': srimathi_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.TicketIssued().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

    # Ticket Buying - #2
    nonce = w3.eth.get_transaction_count(srimathi_address)
    txn = aai_contract.functions.BuyTicket(
        "AI678","2023-02-14", "FIRST_CLASS", 2
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'value' : 50000000000000000000,
            'gasPrice': w3.eth.gas_price,
            'from': srimathi_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.TicketIssued().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

    # Load sudershan accounts
    with open("./keystore/UTC--2023-02-17T02-20-09.316285000Z--2e557763a6ca560307de1820c1bcce6d9e5aba72", "r") as keyfile:
        encrypted_key = keyfile.read()
        private_key = w3.eth.account.decrypt(encrypted_key, '123456')

    # Registring sudershan as customer
    nonce = w3.eth.get_transaction_count(sudershan_address)
    txn = aai_contract.functions.RegisterCustomer(
        "Sudershan Shastri", "sudershanshastri@gmail.com"
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': sudershan_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.CustomerRegistered().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

    # Load abhinay accounts
    with open("./keystore/UTC--2023-02-17T02-20-10.236545000Z--7706b51cf2f7d2cf43b3844838d26473a9bc785a", "r") as keyfile:
        encrypted_key = keyfile.read()
        private_key = w3.eth.account.decrypt(encrypted_key, '123456')

    # Registring abhinay as customer
    nonce = w3.eth.get_transaction_count(abhinay_address)
    txn = aai_contract.functions.RegisterCustomer(
        "Abhinay Kumar", "abhinayrevuru@gmail.com"
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': abhinay_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.CustomerRegistered().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

    # Ticket Buying - #1
    nonce = w3.eth.get_transaction_count(abhinay_address)
    txn = aai_contract.functions.BuyTicket(
        "UK995", "2023-02-14", "FIRST_CLASS", 1
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'value' : 50000000000000000000,
            'gasPrice': w3.eth.gas_price,
            'from': abhinay_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.TicketIssued().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

    # Load jipsy accounts
    with open("./keystore/UTC--2023-02-17T02-20-12.090609000Z--d4d165dec45406fc15e1e5692545f2af9760eb45", "r") as keyfile:
        encrypted_key = keyfile.read()
        private_key = w3.eth.account.decrypt(encrypted_key, '123456')

    # Registring jipsy as customer
    nonce = w3.eth.get_transaction_count(jipsy_address)
    txn = aai_contract.functions.RegisterCustomer(
        "Jipsy Sagotra", "jipsy.sagotra@greatlearning.in"
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'gasPrice': w3.eth.gas_price,
            'from': jipsy_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.CustomerRegistered().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

    # Ticket Buying - #1
    nonce = w3.eth.get_transaction_count(jipsy_address)
    txn = aai_contract.functions.BuyTicket(
        "6E2716","2023-02-14", "ECONOMY", 1
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'value' : 50000000000000000000,
            'gasPrice': w3.eth.gas_price,
            'from': jipsy_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.TicketIssued().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

     # Ticket Buying - #2
    nonce = w3.eth.get_transaction_count(jipsy_address)
    txn = aai_contract.functions.BuyTicket(
        "UK995", "2023-02-14", "FIRST_CLASS", 1
        ).build_transaction({
            'chainId': chain_id,
			'nonce': nonce,
            'value' : 50000000000000000000,
            'gasPrice': w3.eth.gas_price,
            'from': jipsy_address,
            })
    gas = w3.eth.estimate_gas(txn)
    txn['gas'] = gas
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_logs = aai_contract.events.TicketIssued().processReceipt(tx_receipt)
    print(rich_logs[0]['args'])

except ContractLogicError as e:
    print(e)
