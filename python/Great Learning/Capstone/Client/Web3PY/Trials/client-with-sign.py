import json
from web3 import Web3
from web3.middleware import geth_poa_middleware
from web3.exceptions import ContractLogicError 
w3 = Web3(Web3.HTTPProvider('http://127.0.0.1:8545'))
w3.middleware_onion.inject(geth_poa_middleware, layer=0)
print(w3.isConnected())
abi = '''
[
	{
		"inputs": [],
		"stateMutability": "nonpayable",
		"type": "constructor"
	},
	{
		"anonymous": false,
		"inputs": [
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "airline_id",
				"type": "uint256"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "code",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "name",
				"type": "string"
			}
		],
		"name": "AirlineRegistered",
		"type": "event"
	},
	{
		"anonymous": false,
		"inputs": [
			{
				"indexed": false,
				"internalType": "string",
				"name": "flight_number",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "flight_date",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "total_withdrawn_amount",
				"type": "uint256"
			}
		],
		"name": "AirlineWithDrawnAmount",
		"type": "event"
	},
	{
		"anonymous": false,
		"inputs": [
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "customer_id",
				"type": "uint256"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "name",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "email",
				"type": "string"
			}
		],
		"name": "CustomerRegistered",
		"type": "event"
	},
	{
		"anonymous": false,
		"inputs": [
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "flight_id",
				"type": "uint256"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "number",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "airline_code",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "date",
				"type": "string"
			}
		],
		"name": "FlightAdded",
		"type": "event"
	},
	{
		"anonymous": false,
		"inputs": [
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "flight_route_id",
				"type": "uint256"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "number",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "airline_code",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "departure_city",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "arrival_city",
				"type": "string"
			}
		],
		"name": "FlightRouteAdded",
		"type": "event"
	},
	{
		"anonymous": false,
		"inputs": [
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "flight_seat_id",
				"type": "uint256"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "flight_number",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "flight_date",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "seat_category",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "uint16",
				"name": "total_seats",
				"type": "uint16"
			},
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "price",
				"type": "uint256"
			}
		],
		"name": "FlightSeatsAdded",
		"type": "event"
	},
	{
		"anonymous": false,
		"inputs": [
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "flight_id",
				"type": "uint256"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "number",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "airline_code",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "date",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "status",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "change_in_mins",
				"type": "uint256"
			}
		],
		"name": "FlightStatusUpdated",
		"type": "event"
	},
	{
		"anonymous": false,
		"inputs": [
			{
				"indexed": false,
				"internalType": "address",
				"name": "sender",
				"type": "address"
			},
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "value",
				"type": "uint256"
			}
		],
		"name": "Received",
		"type": "event"
	},
	{
		"anonymous": false,
		"inputs": [
			{
				"indexed": false,
				"internalType": "uint32",
				"name": "confirmation_id",
				"type": "uint32"
			},
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "seat_price",
				"type": "uint256"
			},
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "refund_to_customer",
				"type": "uint256"
			},
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "penalty_to_airline",
				"type": "uint256"
			}
		],
		"name": "TicketCancelled",
		"type": "event"
	},
	{
		"anonymous": false,
		"inputs": [
			{
				"indexed": false,
				"internalType": "uint32",
				"name": "confirmation_id",
				"type": "uint32"
			},
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "seat_price",
				"type": "uint256"
			},
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "refund_to_customer",
				"type": "uint256"
			},
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "penalty_to_airline",
				"type": "uint256"
			}
		],
		"name": "TicketClaimRefund",
		"type": "event"
	},
	{
		"anonymous": false,
		"inputs": [
			{
				"indexed": false,
				"internalType": "uint32",
				"name": "confirmation_id",
				"type": "uint32"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "flight_number",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "flight_date",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "seat_category",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "departure_time",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "string",
				"name": "arrival_time",
				"type": "string"
			},
			{
				"indexed": false,
				"internalType": "uint256",
				"name": "price",
				"type": "uint256"
			}
		],
		"name": "TicketIssued",
		"type": "event"
	},
	{
		"stateMutability": "payable",
		"type": "fallback"
	},
	{
		"inputs": [
			{
				"internalType": "string",
				"name": "flight_number",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "flight_date",
				"type": "string"
			},
			{
				"internalType": "uint256",
				"name": "departure_timestamp",
				"type": "uint256"
			},
			{
				"internalType": "uint256",
				"name": "arrival_timestamp",
				"type": "uint256"
			}
		],
		"name": "AddFlight",
		"outputs": [],
		"stateMutability": "nonpayable",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "string",
				"name": "flight_number",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "departure_city",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "arrival_city",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "departure_time",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "arrival_time",
				"type": "string"
			},
			{
				"internalType": "uint8",
				"name": "cancel_penalty_percentage",
				"type": "uint8"
			},
			{
				"internalType": "uint8",
				"name": "delay_penalty_percentage",
				"type": "uint8"
			}
		],
		"name": "AddFlightRoute",
		"outputs": [],
		"stateMutability": "nonpayable",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "string",
				"name": "flight_number",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "flight_date",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "seat_category",
				"type": "string"
			},
			{
				"internalType": "uint16",
				"name": "total_seats",
				"type": "uint16"
			},
			{
				"internalType": "uint256",
				"name": "seat_price",
				"type": "uint256"
			}
		],
		"name": "AddFlightSeats",
		"outputs": [],
		"stateMutability": "nonpayable",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "string",
				"name": "flight_number",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "flight_date",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "seat_category",
				"type": "string"
			},
			{
				"internalType": "uint32",
				"name": "no_of_seats",
				"type": "uint32"
			}
		],
		"name": "BuyTicket",
		"outputs": [],
		"stateMutability": "payable",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint32",
				"name": "confirmation_id",
				"type": "uint32"
			}
		],
		"name": "CancelTicket",
		"outputs": [],
		"stateMutability": "payable",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint32",
				"name": "confirmation_id",
				"type": "uint32"
			}
		],
		"name": "ClaimRefund",
		"outputs": [],
		"stateMutability": "payable",
		"type": "function"
	},
	{
		"inputs": [],
		"name": "GetAllFlightRoutes",
		"outputs": [
			{
				"internalType": "string[]",
				"name": "",
				"type": "string[]"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [],
		"name": "GetAllTickets",
		"outputs": [
			{
				"internalType": "uint32[]",
				"name": "",
				"type": "uint32[]"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "string",
				"name": "flight_number",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "flight_date",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "seat_category",
				"type": "string"
			},
			{
				"internalType": "uint16",
				"name": "no_of_seats",
				"type": "uint16"
			}
		],
		"name": "GetFlightAvailability",
		"outputs": [
			{
				"internalType": "bool",
				"name": "status",
				"type": "bool"
			},
			{
				"internalType": "uint256",
				"name": "seat_price",
				"type": "uint256"
			},
			{
				"internalType": "uint256",
				"name": "total_price",
				"type": "uint256"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "string",
				"name": "flight_number",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "flight_date",
				"type": "string"
			}
		],
		"name": "GetFlightDetails",
		"outputs": [
			{
				"internalType": "string",
				"name": "number",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "date",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "departure_city",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "arrival_city",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "departure_time",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "arrival_time",
				"type": "string"
			},
			{
				"internalType": "enum AAI.FlightStatus",
				"name": "status",
				"type": "uint8"
			},
			{
				"internalType": "uint8",
				"name": "cancel_penalty_percentage",
				"type": "uint8"
			},
			{
				"internalType": "uint8",
				"name": "delay_penalty_percentage",
				"type": "uint8"
			},
			{
				"internalType": "uint256",
				"name": "total_seats",
				"type": "uint256"
			},
			{
				"internalType": "uint256",
				"name": "available_seats",
				"type": "uint256"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "uint32",
				"name": "confirmation_id",
				"type": "uint32"
			}
		],
		"name": "GetTicketDetails",
		"outputs": [
			{
				"internalType": "string",
				"name": "customer_name",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "flight_number",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "seat_category",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "flight_date",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "departure_city",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "arrival_city",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "departure_time",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "arrival_time",
				"type": "string"
			},
			{
				"internalType": "uint256",
				"name": "seat_price",
				"type": "uint256"
			},
			{
				"internalType": "uint256",
				"name": "refund",
				"type": "uint256"
			},
			{
				"internalType": "uint256",
				"name": "penalty",
				"type": "uint256"
			},
			{
				"internalType": "string",
				"name": "status",
				"type": "string"
			}
		],
		"stateMutability": "view",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "string",
				"name": "code",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "name",
				"type": "string"
			},
			{
				"internalType": "address",
				"name": "wallet",
				"type": "address"
			}
		],
		"name": "RegisterAirline",
		"outputs": [],
		"stateMutability": "nonpayable",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "string",
				"name": "name",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "email",
				"type": "string"
			}
		],
		"name": "RegisterCustomer",
		"outputs": [],
		"stateMutability": "nonpayable",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "string",
				"name": "flight_number",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "flight_date",
				"type": "string"
			},
			{
				"internalType": "enum AAI.FlightStatus",
				"name": "status",
				"type": "uint8"
			},
			{
				"internalType": "uint16",
				"name": "time_in_mins",
				"type": "uint16"
			}
		],
		"name": "UpdateFlightStatus",
		"outputs": [],
		"stateMutability": "nonpayable",
		"type": "function"
	},
	{
		"inputs": [
			{
				"internalType": "string",
				"name": "flight_number",
				"type": "string"
			},
			{
				"internalType": "string",
				"name": "flight_date",
				"type": "string"
			}
		],
		"name": "WithDrawAmount",
		"outputs": [],
		"stateMutability": "payable",
		"type": "function"
	},
	{
		"stateMutability": "payable",
		"type": "receive"
	}
]
'''
with open('UTC--2023-02-27T05-05-28.278880000Z--0699e4faa06c7877f318e3f24e99b92bb7bbf954') as keyfile:
    encrypted_key = keyfile.read()
    private_key = w3.eth.account.decrypt(encrypted_key, '123456')

print(private_key)
exit

try:
    abi=json.loads(abi)
    deployed_contract = w3.eth.contract(address='0xaD9A301DF43B1A09b8F191FDf17e9a38Cd3fC07c', abi=abi)
    
    nonce = w3.eth.get_transaction_count('0x0699E4fAA06C7877f318E3F24e99b92bb7Bbf954')
	
    txn = deployed_contract.functions.AddFlightRoute(
        	"6E2718", "DEL", "BOM", "02:00:00", "04:15:00",10, 5
            ).build_transaction({
				'chainId': '0x1a15',
				'nonce': nonce,
                'gas': 70000,
				'maxFeePerGas': w3.toWei('10', 'gwei'),
				'maxPriorityFeePerGas': w3.toWei('5', 'gwei'),
                'from': '0x0699E4fAA06C7877f318E3F24e99b92bb7Bbf954',
            })
    
	
    print(txn)
    signed_txn = w3.eth.account.sign_transaction(txn, private_key=private_key)
    
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    rich_log =  deployed_contract.events.FlightRouteAdded().processReceipt(tx_receipt)
    print(rich_log[0]['args'])
	
except ContractLogicError as e:
    print(e)
