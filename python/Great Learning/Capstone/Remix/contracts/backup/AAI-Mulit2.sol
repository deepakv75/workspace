//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

import "./Airline.sol";
import "./Customer.sol";


contract AAI{

    address owner;
    
    // ['6E'] => Airline Address
    mapping(string => address) AirlineCodeAddress;
    // Mapping to store all the instance of the airline
    mapping(address => Airline) Airlines;

    // ['6E'] => Airline Address
    mapping(string => address) CustomerEmailAddress;
    // Mapping to store all the instance of the airline
    mapping(address => Customer) Customers;

    // FlightIndex - to store all the flights
    string[] public FlightIndex;
    string[] public FlightDateIndex;

    // Events
    event ContractDeployed(string message);


    constructor(){
        owner = msg.sender;
        addDummyData();
        emit ContractDeployed("Contract Deployed Successfully");        
    }

   // Checking for AAI account
    modifier isAAI() {
        require(owner == msg.sender, "Only AAI allow to perform this task");
        _;
    }

    // Checking for Airline account
    modifier isAirline() {
        require(address(Airlines[msg.sender]) != address(0) && Airlines[msg.sender].getWallet() == msg.sender, "Only Airline is allow to perform this task");
        _;
    }

    // Checking for Customer Account
    modifier isCustomer() {
        require(address(Customers[msg.sender]) != address(0) && Customers[msg.sender].getWallet() == msg.sender, "Only Register Customer can perform this task");
        _;
    }


    function addDummyData() private{

        //Adding pre-configured airline account for capstone
        address[3] memory airline_address = [0xAb8483F64d9C6d1EcF9b849Ae677dD3315835cb2, 0x4B20993Bc481177ec7E8f571ceCaE8A9e22C02db, 0x78731D3Ca6b7E34aC0F824c42a7cC18A495cabaB];
        registerAirline("6E", "Indigo", airline_address[0]);
        registerAirline("UK", "Vistara", airline_address[1]);
        registerAirline("AI", "Air India", airline_address[2]);

        //Adding pre-configured customer account for capstone
        address[4] memory customer_address = [0x617F2E2fD72FD9D5503197092aC168c91465E7f2, 0x17F6AD8Ef982297579C203069C1DbfFE4348c372, 0x5c6B0f7Bf3E7ce046039Bd8FABdfD3f9F5021678, 0x03C6FcED478cBbC9a4FAB34eF9f40767739D1Ff7];
        registerCustomer("Deepak Verma", "deepakv75@gmail.com", customer_address[0]);
        registerCustomer("Alena Agarwal", "alena.ventures@gmail.com", customer_address[1]);
        registerCustomer("Rahul Verma", "mrrahulverma@gmail.com", customer_address[2]);
        registerCustomer("Rajni Shukla", "rajni.shukla4714@gmail.com", customer_address[3]);

        //Adding pre-configure flights
        addFlight("6E2716", "6E", "DEL", "BOM", 1676340000, 1676348100, 10);
        addFlight("AI678", "AI", "DEL", "BOM", 1676365200, 1676373600, 15);
        addFlight("UK995", "UK", "DEL", "BOM", 1676370000, 1676378100, 4);

        //Adding flights datewise
        addFlightDate("6E2716", "6E", "2023-02-14");
        addFlightDate("AI678", "AI", "2023-02-14");
        addFlightDate("UK995", "UK", "2023-02-14");

        // Adding Flight Seats Details
        addFlightDateSeats("6E2716",  "6E", "2023-02-14", "ECONOMY", 150, 2000000000000000000);
        addFlightDateSeats("6E2716",  "6E", "2023-02-14", "BUSINESS", 50, 5000000000000000000);

        addFlightDateSeats("AI678", "AI", "2023-02-14", "ECONOMY", 150, 2000000000000000000);
        addFlightDateSeats("AI678", "AI",  "2023-02-14", "BUSINESS", 50, 5000000000000000000);
        addFlightDateSeats("AI678", "AI", "2023-02-14", "FIRST_CLASS", 10, 8000000000000000000);

        addFlightDateSeats("UK995", "UK", "2023-02-14", "ECONOMY", 150, 2000000000000000000);
        addFlightDateSeats("UK995", "UK", "2023-02-14", "BUSINESS", 50, 5000000000000000000);
        addFlightDateSeats("UK995", "UK", "2023-02-14", "FIRST_CLASS", 10, 8000000000000000000);
        
    }

    function registerAirline(string memory code, string memory name, address wallet) isAAI public{
        require(AirlineCodeAddress[code] == address(0), "Airline Already Register");
        Airlines[wallet] = new Airline(code, name, wallet);
        AirlineCodeAddress[code] = wallet;
    }

    function registerCustomer(string memory name, string memory email, address wallet) public{
        require(CustomerEmailAddress[email] == address(0), "Customer Already Register");
        Customers[wallet] = new Customer(name, email, wallet);
        CustomerEmailAddress[email] = wallet;
    }
    
    function addFlight(string memory _number, string memory _airline_code, string memory _departure_city, string memory _arrival_city, uint _departure_timestamp, uint _arrival_timestamp, uint8 _cancel_penality_percentage) private isAAI {
        Airline _airline = Airlines[AirlineCodeAddress[_airline_code]];
        FlightIndex.push(_airline.addFlight(_number, _airline_code, _departure_city, _arrival_city, _departure_timestamp, _arrival_timestamp, _cancel_penality_percentage));
    }
    function addFlight(string memory number, string memory departure_city, string memory arrival_city, uint departure_timestamp, uint arrival_timestamp, uint8 cancel_penality_percentage) public isAirline{
        string memory airline_code = Airlines[msg.sender].getCode();   
        Airline _airline = Airlines[AirlineCodeAddress[airline_code]];
        FlightIndex.push(_airline.addFlight(number, airline_code, departure_city, arrival_city, departure_timestamp, arrival_timestamp, cancel_penality_percentage));
    }

    function addFlightDate(string memory _flight_number, string memory _airline_code, string memory _flight_date) private isAAI {
        Airline _airline = Airlines[AirlineCodeAddress[_airline_code]];
        FlightDateIndex.push(_airline.addFlightDate(_flight_number,_flight_date));
    }

    function addFlightDate2(string memory flight_number, string memory flight_date) public isAirline {
        string memory airline_code = Airlines[msg.sender].getCode(); 
        Airline _airline = Airlines[AirlineCodeAddress[airline_code]];
        FlightDateIndex.push(_airline.addFlightDate(flight_number,flight_date));
    }

    function addFlightDateSeats(string memory _flight_number, string memory _airline_code, string memory _flight_date, string memory _category, uint16 _total_seats, uint _seat_price) private isAAI {
        Airline _airline = Airlines[AirlineCodeAddress[_airline_code]];
        _airline.addFlightDateSeats(_flight_number, _flight_date, _category, _total_seats, _seat_price);
    }

    function addFlightDateSeats2(string memory flight_number, string memory flight_date, string memory category, uint16 total_seats, uint seat_price) public isAirline {
        string memory airline_code = Airlines[msg.sender].getCode(); 
        Airline _airline = Airlines[AirlineCodeAddress[airline_code]];
        _airline.addFlightDateSeats(flight_number, flight_date, category, total_seats, seat_price);
    }

}

