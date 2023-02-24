//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

// Importing utility contracts
import "https://github.com/bokkypoobah/BokkyPooBahsDateTimeLibrary/blob/master/contracts/BokkyPooBahsDateTimeLibrary.sol";

contract Airline {
    string code;
    string name;
    address wallet;
    event AirlineRegistered(string code, string name);

    constructor(string memory _code, string memory _name, address _wallet) {
        code = _code;
        name = _name;
        wallet = _wallet;
        emit AirlineRegistered(code, name);
    }

    function getWallet() public view returns(address){
        return wallet;
    }
    function getAirlineCode() public view returns(string memory){
        return code;
    }
    
    function getAirline() public view returns (string memory, string memory){
        return (code, name);
    }
}

contract Customer {
    string name;
    string email;
    address wallet;
    event CustomerRegistered(string name, string email);

    constructor(string memory _name, string memory _email, address _wallet) {
        name = _name;
        email = _email;
        wallet = _wallet;
        emit CustomerRegistered(name, email);
    }

    function getWallet() public view returns(address){
        return wallet;
    }

    function getCustomer() public view returns (string memory, string memory){
        return (name, email);
    }

}

contract Flight {
    enum FlightStatus {SCHEDULED, ONTIME, DELAYED, CANCELLED, LANDED}

    string flight_number;
    string flight_date;
    string airline_code;
    string departure_city;
    string arrival_city;
    string departure_time;
    string arrival_time;
    uint256 departure_timestamp;
    uint256 arrival_timestamp;
    uint256 duration_in_mins;
    uint8 cancel_penality_percentage;
    uint256 delay_in_mins;
    FlightStatus status;
    uint16 economy_seats;
    uint16 economy_seats_available;
    uint256 economy_seat_price;
    uint16 business_seats;
    uint16 business_seats_available;
    uint256 business_seat_price;
    uint16 first_class_seats;
    uint16 first_class_seats_available;
    uint256 first_class_seat_price;
    uint16 total_seats;
    uint32[] booked_seats;

    event FlightAdded(string number, string airline_code, string departure_city, string arrival_city);

    constructor(string memory _flight_number, string memory _flight_date, string memory _airline_code, string memory _departure_city, string memory _arrival_city, string memory _departure_time, string memory _arrival_time, uint _departure_timestamp, uint _arrival_timestamp, uint8 _cancel_penality_percentage) {
        flight_number = _flight_number;
        flight_date = _flight_date;
        airline_code = _airline_code;
        departure_city = _departure_city;
        arrival_city = _arrival_city;
        departure_time = _departure_time;
        arrival_time = _arrival_time;
        departure_timestamp = _departure_timestamp;
        arrival_timestamp = _arrival_timestamp;
        duration_in_mins = (arrival_timestamp - departure_timestamp)/60;
        cancel_penality_percentage = _cancel_penality_percentage;
        delay_in_mins = 0;
        status = FlightStatus.SCHEDULED;
    }

    function getFlightNumber() public view returns (string memory){
        return flight_number;
    }

    function getAirlineCode() public view returns (string memory){
        return airline_code;
    }

    function getFlight() public view returns (string memory, string memory, string memory, string memory, string memory, string memory, string memory, uint8){
        return (flight_number, flight_date, airline_code, departure_city, arrival_city, departure_time, arrival_time, cancel_penality_percentage);
    }

    function addFlightSeatDetails(string memory _seat_category, uint16 _total_seats, uint _seat_price) public {
        if(keccak256(bytes(_seat_category)) == keccak256(bytes("ECONOMY")) && economy_seats==0){
            economy_seats = _total_seats;
            economy_seats_available = _total_seats;
            economy_seat_price = _seat_price;
            total_seats+=_total_seats;
        }
        else if (keccak256(bytes(_seat_category)) == keccak256(bytes("BUSINESS")) && business_seats==0){
            business_seats = _total_seats;
            business_seats_available = _total_seats;
            business_seat_price = _seat_price;
            total_seats+=_total_seats;
        }
        else if (keccak256(bytes(_seat_category)) == keccak256(bytes("FIRST_CLASS")) && first_class_seats==0){
            first_class_seats = _total_seats;
            first_class_seats_available = _total_seats;
            first_class_seat_price = _seat_price;
            total_seats+=_total_seats;
        }
        else {
            revert("Seat category not found or Seats already allocated");
        }
    }

    function getFlightSeatDeatils(string memory _seat_category) public view returns (string memory, uint16, uint16, uint, uint16, uint){
        if(keccak256(bytes(_seat_category)) == keccak256(bytes("ECONOMY"))){
            return ("ECONOMY", economy_seats, economy_seats_available, economy_seat_price, total_seats, booked_seats.length);
        }
        else if (keccak256(bytes(_seat_category)) == keccak256(bytes("BUSINESS"))){
            return ("BUSINESS", business_seats, business_seats_available, business_seat_price, total_seats, booked_seats.length);
        }
        else if (keccak256(bytes(_seat_category)) == keccak256(bytes("FIRST_CLASS"))){
            return ("FIRST_CLASS", first_class_seats, first_class_seats_available, first_class_seat_price, total_seats, booked_seats.length);
        }
        else {
            revert("Seat category not found or Seats already allocated");
        }
        
    }
}

contract AAI {
    //AAI address
    address owner;

    mapping(string => address) AirlineRegisteredCodes;
    mapping(address => Airline)  Airlines;

    mapping(string => address) CustomerRegisteredEmails;
    mapping(address => Customer) Customers;

    // Flight Data Structures

    string[] FightIndex;
    mapping(string => Flight) Flights;

    // Fligt DateWise

    // Checking AAI
    modifier isAAI() {
        require(owner == msg.sender, "Only AAI can perform this task");
        _;
    }
    // Checking for Airline Account
    modifier isAirline() {
        require(address(Airlines[msg.sender]) != address(0) && Airlines[msg.sender].getWallet() == msg.sender, "Only Register Airline can perform this task");
        _;
    }

    // Checking for Customer Account
    modifier isCustomer() {
        require(address(Customers[msg.sender]) != address(0) && Customers[msg.sender].getWallet() == msg.sender, "Only Register Customer can perform this task");
        _;
    }

    constructor() {
        owner = msg.sender;
    }

    // For Registering Airline
    function RegisterAirline(string memory code, string memory name, address wallet) public isAAI {
        require(AirlineRegisteredCodes[code] == address(0), "Airline Already Registered");
        Airlines[wallet] = new Airline(code, name, wallet);
        AirlineRegisteredCodes[code] = wallet;
    }

    // For Registering Customer
    function RegisterCustomer(string memory name, string memory email) public {
        require(CustomerRegisteredEmails[email] == address(0), "Customer Already Register");
        Customers[msg.sender] = new Customer(name, email, msg.sender);
        CustomerRegisteredEmails[email] = msg.sender;
    }

    // Add Flight
    // For Adding Flight
    function AddFlight(string memory flight_number, string memory flight_date, string memory departure_city, string memory arrival_city, string memory departure_time, string memory arrival_time, uint256 departure_timestamp, uint256 arrival_timestamp, uint8 cancel_penality_percentage) public isAirline {
        require(address(Flights[flight_number]) == address(0), "Flight Already Added");
        string memory airline_code = Airlines[msg.sender].getAirlineCode();
        Flights[flight_number] = new Flight(flight_number, flight_date, airline_code, departure_city, arrival_city, departure_time, arrival_time, departure_timestamp, arrival_timestamp, cancel_penality_percentage);
        FightIndex.push(flight_number);
    }

    // For Adding Flight
    function AddFlightSeatDetails(string memory flight_number, string memory seat_category, uint16 total_seats, uint seat_price) public isAirline {
        require(address(Flights[flight_number]) != address(0), "Flight Not Found");
        require(keccak256(bytes(Flights[flight_number].getAirlineCode())) == keccak256(bytes(Airlines[msg.sender].getAirlineCode())), "Flight doesn't belong to this Airline");
        Flights[flight_number].addFlightSeatDetails(seat_category, total_seats, seat_price);
        FightIndex.push(flight_number);
    }

    function getAirlines(address wallet) public view returns (string memory, string memory){
        return Airlines[wallet].getAirline();
    }

    function getCustomer(address wallet) public view returns (string memory, string memory){
        return Customers[wallet].getCustomer();
    }

    function getFlight(string memory flight_number) public view returns(string memory number, string memory flight_date, string memory airline_code, string memory departure_city, string memory arrival_city, string memory departure_time, string memory arrival_time, uint8 _cancel_penality_percentage){
        return Flights[flight_number].getFlight();
    }

    function getFlightSeatDeatils(string memory flight_number, string memory seat_category) public view returns (string memory category, uint16 seats, uint16 seats_available, uint seat_price, uint16 flight_total_seats, uint flight_booked_seats){
        require(address(Flights[flight_number]) != address(0), "Flight Not Found");
        return Flights[flight_number].getFlightSeatDeatils(seat_category);
    }

}
