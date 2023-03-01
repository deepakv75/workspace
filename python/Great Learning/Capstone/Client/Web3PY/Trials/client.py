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
try:
    abi=json.loads(abi)
    deployed_contract = w3.eth.contract(address='0x8011359146cD0B74147A744C4171C3DA396728Df', abi=abi)
    #--------Adding Airline-------
    #tx_hash=deployed_contract.functions.RegisterAirline("6E", "Indigo", "0x0699E4fAA06C7877f318E3F24e99b92bb7Bbf954").transact({'from': '0x65A3D85f2715e7e1C2921b5aF4020e18D76AcC9c'})
    #tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    #rich_logs = deployed_contract.events.AirlineRegistered().processReceipt(tx_receipt)
    #print(rich_logs[0]['args'])
    
    #-----Adding Flight Route
    w3.geth.personal.unlock_account('0x0699E4fAA06C7877f318E3F24e99b92bb7Bbf954', '123456')
    deployed_contract.functions.GetAllFlightRoutes().call({'from': w3.eth.accounts[1]})
    tx_hash=deployed_contract.functions.AddFlightRoute("6E2716", "DEL", "BOM", "02:00:00", "04:15:00",10, 5).transact({'from': '0x0699E4fAA06C7877f318E3F24e99b92bb7Bbf954'})
    tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    print(tx_receipt)
    #rich_logs = deployed_contract.events.FlightSeatsAdded().processReceipt(tx_receipt)
    #print(rich_logs[0]['args'])

    #tx_hash=deployed_contract.functions.AddFlight("6E2716", "2023-02-15", 1676340000, 1676348100).transact({'from': '0x0699E4fAA06C7877f318E3F24e99b92bb7Bbf954'})
    #tx_hash=deployed_contract.functions.AddFlightSeats("6E2716", "2023-02-15", "ECONOMY", 50, 5000000000000000000).transact({'from': '0x0699E4fAA06C7877f318E3F24e99b92bb7Bbf954'})
    #tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    #rich_logs = deployed_contract.events.FlightSeatsAdded().processReceipt(tx_receipt)
    #tx_hash=deployed_contract.functions.RegisterCustomer("Deepak Verma", "deepakv75@gmail.com").transact({'from': '0x8F763acF6Ef91Fe8b55c789A97167E44D681acA6'})
    #tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    #rich_logs = deployed_contract.events.CustomerRegistered().processReceipt(tx_receipt)
    #print(rich_logs[0]['args'])
    #tx_hash=deployed_contract.functions.BuyTicket("6E2716","2023-02-14", "ECONOMY", 4).transact({'from': '0x8F763acF6Ef91Fe8b55c789A97167E44D681acA6', 'value':30000000000000000000})
    #tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    #rich_logs = deployed_contract.events.TicketIssued().processReceipt(tx_receipt)
    #print(rich_logs[0]['args'])
except ContractLogicError as e:
    print(e)
