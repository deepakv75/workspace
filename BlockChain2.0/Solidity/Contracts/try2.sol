//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

// Importing utility contracts
import "https://github.com/bokkypoobah/BokkyPooBahsDateTimeLibrary/blob/master/contracts/BokkyPooBahsDateTimeLibrary.sol";
import "https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/utils/Strings.sol";

/*
    Requirement to run the contract 
    1. AAI - Aviation Authority of India - Owner of the Contract
    2. Airline - 3 Pre-Configured Airline Address
    3. Customer - 4 Pre-Configured Customer Address
    
    Buket List

    1. Create Seat Category
    2. Create Penalty Slabs
    3. Create Colloboration Model

*/

contract AAI {
    // AAI Data Structures
    address payable owner;

    //Airline Data Structures
    struct Airline {
        string code; // '6E'
        string name; // 'Indigo'
        address payable wallet; // airline address
        string[] Flights; // stores the flight number of that airline, 6E2716
    }

    mapping(string => address) AirlineRegisteredCodes; // ['6E'] => addresss
    mapping(address => Airline) Airlines; // stores address wise mapping for Airlines

    // Customer Data Structures
    struct Customer {
        string name; // 'Deepak Verma'
        string email; // 'deepakv75@gmail.com'
        address payable wallet; // stores the address of the customer
        uint32[] Tickets; // stores all the tickets of the customer
    }

    mapping(string => address) CustomerRegisteredEmails; // ['6E'] => addresss
    mapping(address => Customer) Customers; //stores address wise mapping for Customer

    // Flight Data Attributes
    enum FlightStatus { SCHEDULED, ONTIME, DELAYED, CANCELED, LANDED}
    enum SeatCategory {ECONOMY, BUSINESS, FIRST_CLASS}

    struct Flight {
        string number; // '6E2716'
        string airline_code; // '6E'
        string flight_date; // '2023-02-14'
        string departure_city; // 'DEL'
        string arrival_city; // 'BOM'
        string departure_time; // '2023-02-14 02:00:00'
        string arrival_time; // '2023-02-14 04:15:00'
        uint256 departure_timestamp; // 1676340000 (timestamp) to be calculated and passed from frontend
        uint256 arrival_timestamp; // 1676348100 (timestamp) to be calculated and passed from frontend
        uint256 delay_in_mins; // 10
        uint256 duration_in_mins; // 135
        uint16 total_seats; // total sets for the seat categories (calculate)
        uint32[] booked_seats; // stores confirmation id of all the tickets issued
        uint8 cancel_penality_percentage; // cancellation percentage for cnaclling the ticket
        FlightStatus status; // status of the flight
    }

    struct FlightSeatCategory{
        string flight_number;
        SeatCategory category; // Economy
        uint16 total_seats; // 180
        uint16 available_seats; // 180 will minus when ticket booked
        uint32[] booked_seats; // price of seat in wei (wei to eher = wei/(10**18)) and  (ether to wei = ether*(10**18)) 
        uint seat_price; // price of the seat in wei
    }

    // ['6E2716'] => ['ECONOMY'] => FlightCateogory
    mapping(string => mapping(SeatCategory => FlightSeatCategory)) FlightSeatCategories;

    // FlightIndex - To loop through flights
    string[] FlightIndex;

    // ['6E'] => Flight
    mapping(string => Flight) Flights; // stores the flight number wise mapping for the Flights

    // Ticket Event and Data Attributes
    enum TicketStatus { ISSUED, CLAIMED, CANCELLED, CANCELLED_BY_AIRLINE, DELAYED, ONTIME, COMPLETED}

     struct Ticket {
        uint32 confirmation_id; // unqiue confirmation id based on current time + customer_address + counter
        address payable customer; // customer address who owns the ticket
        string flight_number; // flight number that ticket issued for
        SeatCategory category; // 'ECONOMY'
        uint price; // price for the tickes in wei
        TicketStatus status; // status of the ticket
    }

    mapping(uint32 => Ticket) Tickets; //stores the confimation id wise mapping for all the Tickets

    // Events
    event ContractDeployed(string message); // emit when Contract deployment
    event AirlineRegistered(string code, string name); // emit when new Airline Register
    event CustomerRegistered(string name, string email); // emit when Customer Register
    event FlightAdded(string number, string airline_code, string date, string departure_city, string arrival_city); // emit when Flight Added
    event FlightSeatsAdded(string number, SeatCategory category, uint16 total_seats, uint price); // emit when Flight Seats Added
    event TicketIssued(uint32 confirmation_id, string flight_number, string departure_time, string arrival_time, uint price); // emit when Ticket Issued

    /*
        AAI constructor 
        1. Goto Remix Deploy & run transactions
        2. Select AAI contract
        3. Enter Pre Configured Airline Address (3) like this ["0xAb8483F64d9C6d1EcF9b849Ae677dD3315835cb2", "0x4B20993Bc481177ec7E8f571ceCaE8A9e22C02db", "0x78731D3Ca6b7E34aC0F824c42a7cC18A495cabaB"]
        4. Enter Pre Configured Customer Address (4) like this ["0x617F2E2fD72FD9D5503197092aC168c91465E7f2", "0x17F6AD8Ef982297579C203069C1DbfFE4348c372", "0x5c6B0f7Bf3E7ce046039Bd8FABdfD3f9F5021678", "0x03C6FcED478cBbC9a4FAB34eF9f40767739D1Ff7"]
        5. Run _addAirlines function and will add all the Simulated Airline Data
        6. Run _addCustomers function and will add all the Simulated Customer Data
        7. Run _addFlights functions and will add all the Simulated Flight Data
    */
    constructor(address[] memory airlines, address[] memory customers) {
        owner = payable(msg.sender);
        _addAirlines(airlines); // for adding airlines data
        _addCustomers(customers); // for adding customer data
        _addFlightsDetails(); // for adding flight data
        emit ContractDeployed(
            "Contract Deployed Successfully, 3 Airlines and 3 flights of each ariline added"
        );
    }

    /* 
        AAI - Simulated Data for Airline, Customer and Flights. This is the seader data functions can be removed
        in the production release
    */

    // Adding Simulated Airline Data with the Airline Address provided
    function _addAirlines(address[] memory airlines) private {
        registerAirline("6E", "Indigo", airlines[0]);
        registerAirline("UK", "Vistara", airlines[1]);
        registerAirline("AI", "Air India", airlines[2]);
    }

    // Adding Simulated Customer Data with the Customer Address provided
    function _addCustomers(address[] memory customers) private {
        registerCustomer("Deepak Verma", "deepakv75@gmail.com", customers[0]);
        registerCustomer("Alena Agarwal", "alena.ventures@gmail.com", customers[1]);
        registerCustomer("Rahul Verma", "mrrahulverma@gmail.com", customers[2]);
        registerCustomer("Rajni Shukla", "rajni.shukla4714@gmail.com", customers[3]);
    }

    // Adding Simulated Flight Data 
    // (flight_number, airline_code, dep_date, dep_city, arr_city, dep_epoch_time, arr_epoch_time, cancel_penality_percentage )
    function _addFlightsDetails() private {
        // Adding Flights
        addFlight("6E2716", "6E", "2023-02-14", "DEL", "BOM", 1676340000, 1676348100, 10);
        addFlight("AI678", "AI", "2023-02-14", "DEL", "BOM", 1676365200, 1676373600, 15);
        addFlight("UK995", "UK", "2023-02-14", "DEL", "BOM", 1676370000, 1676378100, 4);

        // Adding Flight Seats Details
        addFlightSeat("6E2716",  "6E", SeatCategory.ECONOMY, 150, 2000000000000000000);
        addFlightSeat("6E2716",  "6E", SeatCategory.BUSINESS, 50, 5000000000000000000);

        addFlightSeat("AI678", "AI", SeatCategory.ECONOMY, 150, 2000000000000000000);
        addFlightSeat("AI678", "AI",  SeatCategory.BUSINESS, 50, 5000000000000000000);
        addFlightSeat("AI678", "AI", SeatCategory.FIRST_CLASS, 10, 8000000000000000000);

        addFlightSeat("UK995", "UK", SeatCategory.ECONOMY, 150, 2000000000000000000);
        addFlightSeat("UK995", "UK", SeatCategory.BUSINESS, 50, 5000000000000000000);
        addFlightSeat("UK995", "UK", SeatCategory.FIRST_CLASS, 10, 8000000000000000000);
    }

    // Modifier Details

    // Checking for AAI account
    modifier isAAI() {
        require(owner == msg.sender, "Only AAI allow to perform this task");
        _;
    }

    // Checking for Airline Account
    modifier isAirline() {
        require(Airlines[msg.sender].wallet == msg.sender, "Only Register Airline can perform this task");
        _;
    }

    // Checking for Airline or AAI Account
    modifier isAAIorAirline(string memory arline_code) {
        require(owner == msg.sender || (Airlines[msg.sender].wallet == msg.sender && keccak256(abi.encodePacked(Airlines[msg.sender].code)) == keccak256(abi.encodePacked(arline_code))), "Only AAI or Register Airline can perform this task");
        _;
    }

    // Checking for Customer Account
    modifier isCustomer() {
        require(Customers[msg.sender].wallet == msg.sender, "Only Register Customer can perform this task");
        _;
    }

    // Registering Airline, airline code is unique 
    function registerAirline(string memory code, string memory name, address wallet) private isAAI {
        require(keccak256(abi.encodePacked(Airlines[wallet].code)) != keccak256(abi.encodePacked(code)), "Airline Already Registered");
        Airlines[wallet] = Airline(code, name, payable(wallet), new string[](0));
        AirlineRegisteredCodes[code] = wallet;
        emit AirlineRegistered(code, name);
    }

    function registerAirline(string memory code, string memory name) public isAAI {
        address wallet = msg.sender;
        require(AirlineRegisteredCodes[code] == address(0), "Airline Already Registered");
        Airlines[wallet] = Airline(code, name, payable(wallet), new string[](0));
        AirlineRegisteredCodes[code] = wallet;
        emit AirlineRegistered(code, name);
    }

    // Registering Customer, email is unique
    function registerCustomer(string memory name, string memory email, address wallet) private isAAI{
        require(CustomerRegisteredEmails[email] == address(0)  , "Customer Already Register");
        Customers[wallet] = Customer(name, email, payable(wallet), new uint32[](0));
        CustomerRegisteredEmails[email] = wallet;
        emit CustomerRegistered(name, email);
    }

    function registerCustomer(string memory name, string memory email) public {
        address wallet = msg.sender;
        require(CustomerRegisteredEmails[email] == address(0)  , "Customer Already Register");
        Customers[wallet] = Customer(name, email, payable(wallet), new uint32[](0));
        CustomerRegisteredEmails[email] = wallet;
        emit CustomerRegistered(name, email);
    }

    // Adding Flight, (flight_number + date) is unique
    function addFlight(string memory flight_number, string memory airline_code, string memory flight_date, string memory departure_city, string memory arrival_city, uint256 departure_timestamp, uint256 arrival_timestamp, uint8 cancel_penality_percentage) public isAAIorAirline(airline_code) {
        require(keccak256(abi.encodePacked(Flights[flight_number].flight_date)) !=keccak256(abi.encodePacked(flight_date)), "Flight Already Added");

        string memory departure_time = getDateTime(departure_timestamp);
        string memory arrival_time = getDateTime(arrival_timestamp);

        Flights[flight_number] = Flight({
            number: flight_number,
            airline_code: airline_code,
            flight_date: flight_date,
            departure_city: departure_city,
            arrival_city: arrival_city,
            departure_time: departure_time,
            arrival_time: arrival_time,
            departure_timestamp: departure_timestamp,
            arrival_timestamp: arrival_timestamp,
            delay_in_mins: 0,
            duration_in_mins: (arrival_timestamp-departure_timestamp)/60,
            total_seats: 0,
            booked_seats: new uint32[](0),
            cancel_penality_percentage : cancel_penality_percentage,
            status: FlightStatus.SCHEDULED
        }); 
        Airlines[AirlineRegisteredCodes[airline_code]].Flights.push(flight_number);
        FlightIndex.push(flight_number);
        emit FlightAdded(flight_number, airline_code, flight_date, departure_city, arrival_city);
    }

    // Adding Flight, (flight_number + date) is unique
    function addFlightSeat(string memory flight_number, string memory airline_code, SeatCategory category, uint16 total_seats, uint seat_price) public isAAIorAirline(airline_code) {
        require(keccak256(abi.encodePacked(FlightSeatCategories[flight_number][category].flight_number)) !=keccak256(abi.encodePacked(flight_number)), "Flight Seat Details Already Added");
        
        FlightSeatCategories[flight_number][category] = FlightSeatCategory({
            flight_number: flight_number,
            category: category,
            total_seats: total_seats,
            available_seats: total_seats,
            booked_seats: new uint32[](0),
            seat_price: seat_price
        });
        Flights[flight_number].total_seats+=total_seats;
        emit FlightSeatsAdded(flight_number, category, total_seats, seat_price);
    }

    // Get All Flights 
    function getAllFligts() public view returns (string[] memory){
        return FlightIndex;
    }

    // Get Flight Details
    function getFlight(string memory flight_number) public view returns(Flight memory flight){
        flight = Flights[flight_number];
    }

    // Get Flight Details
    function getFlightAvailability(string memory flight_number,) public view returns(Flight memory flight){
        flight = Flights[flight_number];
    }

    
    //Utils Functions
        
    // Function to covert epoch datetimestamp to Year, month, day, hr, min, sec
    function getDateTime(uint256 timestamp) private pure returns (string memory datetime)
    {
        uint256 year;
        uint256 month;
        uint256 day;
        uint256 hr;
        uint256 min;
        uint256 sec;
        (year, month, day, hr, min, sec) = BokkyPooBahsDateTimeLibrary.timestampToDateTime(timestamp);
        datetime = string.concat(Strings.toString(year), "-", Strings.toString(month), "-", Strings.toString(day), " ", Strings.toString(hr), ":", Strings.toString(min), ":", Strings.toString(sec));
    }

    // Function to covert epoch datetimestamp to Year, month, day
    function getDate(uint256 timestamp) private pure returns (string memory datetime)
    {
        uint256 year;
        uint256 month;
        uint256 day;
        (year, month, day) = BokkyPooBahsDateTimeLibrary.timestampToDate(timestamp);
        datetime = string.concat(Strings.toString(year), "-", Strings.toString(month), "-", Strings.toString(day));
    }
    
}
