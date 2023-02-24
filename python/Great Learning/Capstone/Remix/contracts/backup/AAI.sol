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
    enum SeatCategory {ECONOMY, BUSINESS, FIRST_CLASS, NOT_FOUND}

    struct Flight {
        string number; // '6E2716'
        string airline_code; // '6E' 
        string departure_city; // 'DEL'
        string arrival_city; // 'BOM'
        string departure_time; // '2023-02-14 02:00:00'
        string arrival_time; // '2023-02-14 04:15:00'
        uint256 departure_timestamp; // 1676340000 (timestamp) to be calculated and passed from frontend
        uint256 arrival_timestamp; // 1676348100 (timestamp) to be calculated and passed from frontend
        uint256 duration_in_mins; // 135
        uint8 cancel_penality_percentage; // cancellation percentage for cnaclling the ticket
    }

    struct FlightDate{
        string number; // '6E2716'
        string flight_date; // '2023-02-14'
        uint256 delay_in_mins; // 10
        uint16 total_seats; // total sets for the seat categories (calculate)
        uint32[] booked_seats; // stores confirmation id of all the tickets issued
        FlightStatus status; // status of the flight
    }

    struct FlightDateSeatCategory{
        string number; // '6E2716'
        string flight_date; // '2023-02-14'
        SeatCategory category; // Economy
        uint16 total_seats; // 180
        uint16 available_seats; // 180 will minus when ticket booked
        uint32[] booked_seats; // price of seat in wei (wei to eher = wei/(10**18)) and  (ether to wei = ether*(10**18)) 
        uint seat_price; // price of the seat in wei
    }

    // ['6E2716'] => ['2023-02-14"] => FlightDateSeats
    mapping(string => mapping(string => FlightDate)) FlightDateWise;

    // ['6E2716'] => ['2023-02-14"] => ['ECONOMY'] => FlightCateogory
    mapping(string => mapping(string => mapping(SeatCategory => FlightDateSeatCategory))) FlightDateWiseSeatCategories;

    // FlightIndex - To loop through flights
    string[] FlightIndex;

    // FlightDateIndex - To loop through flights Date wise with nested for loop i=FlightIndex.length and j=FlightDateIndex.length
    string[] FlightDateIndex;

    // ['6E'] => Flight
    mapping(string => Flight) Flights; // stores the flight number wise mapping for the Flights

    // Ticket Event and Data Attributes
    enum TicketStatus {ISSUED, CLAIMED, CANCELLED, CANCELLED_BY_AIRLINE, DELAYED, ONTIME, COMPLETED}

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
    event FlightAdded(string number, string airline_code, string departure_city, string arrival_city); // emit when Flight Added
    event FlightDateAdded(string number, string airline_code, string date); // emit when Flight Added Date Wise
    event FlightDateSeatsAdded(string number, string date, SeatCategory category, uint16 total_seats, uint price); // emit when Flight Seats Added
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
        addFlight("6E2716", "6E", "DEL", "BOM", 1676340000, 1676348100, 10);
        addFlightDate("6E2716", "6E", "2023-02-14");
        addFlight("AI678", "AI", "DEL", "BOM", 1676365200, 1676373600, 15);
        addFlightDate("AI678", "AI", "2023-02-14");
        addFlight("UK995", "UK", "DEL", "BOM", 1676370000, 1676378100, 4);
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
        require(owner == msg.sender || (Airlines[msg.sender].wallet == msg.sender && Strings.equal(Airlines[msg.sender].code, arline_code)), "Only AAI or Register Airline can perform this task");
        _;
    }

    // Checking for Customer Account
    modifier isCustomer() {
        require(Customers[msg.sender].wallet == msg.sender, "Only Register Customer can perform this task");
        _;
    }

    // Registering Airline, airline code is unique 
    function registerAirline(string memory code, string memory name, address wallet) public isAAI {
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
        registerCustomer(name, email, wallet);
    }

    // Adding Flight, (flight_number) is unique
    function addFlight(string memory flight_number, string memory airline_code, string memory departure_city, string memory arrival_city, uint256 departure_timestamp, uint256 arrival_timestamp, uint8 cancel_penality_percentage) private isAAIorAirline(airline_code) {
        require(!Strings.equal(Flights[flight_number].number,flight_number), "Flight Already Added");

        string memory departure_time = getDateTime(departure_timestamp);
        string memory arrival_time = getDateTime(arrival_timestamp);

        Flights[flight_number] = Flight({
            number: flight_number,
            airline_code: airline_code,
            departure_city: departure_city,
            arrival_city: arrival_city,
            departure_time: departure_time,
            arrival_time: arrival_time,
            departure_timestamp: departure_timestamp,
            arrival_timestamp: arrival_timestamp,
            duration_in_mins: (arrival_timestamp-departure_timestamp)/60,
            cancel_penality_percentage : cancel_penality_percentage
        }); 
        Airlines[AirlineRegisteredCodes[airline_code]].Flights.push(flight_number);
        FlightIndex.push(flight_number);
        emit FlightAdded(flight_number, airline_code, departure_city, arrival_city);
    }

    function addFlight(string memory flight_number, string memory departure_city, string memory arrival_city, uint256 departure_timestamp, uint256 arrival_timestamp, uint8 cancel_penality_percentage) public isAirline {
        string memory airline_code = Airlines[msg.sender].code;
        addFlight(flight_number, airline_code, departure_city, arrival_city, departure_timestamp, arrival_timestamp, cancel_penality_percentage);
    }

    // Adding Flight Date, (flight_number+date) is unique
    function addFlightDate(string memory flight_number, string memory airline_code, string memory flight_date) private isAAIorAirline(airline_code) {
        require(!Strings.equal(FlightDateWise[flight_number][flight_date].flight_date,flight_date), "Flight For That Date Already Added");

        FlightDateWise[flight_number][flight_date] = FlightDate({
            number: flight_number,
            flight_date: flight_date,
            delay_in_mins: 0,
            total_seats: 0,
            booked_seats: new uint32[](0),
            status: FlightStatus.SCHEDULED
        }); 
        FlightDateIndex.push(string.concat(flight_number,"-",flight_date));
        emit FlightDateAdded(flight_number, airline_code, flight_date);
    }

    function addFlightDate(string memory flight_number, string memory flight_date) public isAirline {
        string memory airline_code = Airlines[msg.sender].code;
        addFlightDate(flight_number, airline_code, flight_date);
    }

    // Adding Flight, (flight_number) is unique
    function addFlightDateSeats(string memory flight_number, string memory airline_code, string memory flight_date, string memory category, uint16 total_seats, uint seat_price) private isAAIorAirline(airline_code) {
        require(Strings.equal(FlightDateWise[flight_number][flight_date].flight_date,flight_date), "Flight Not Found for this Date");
        require(Strings.equal(Flights[flight_number].airline_code, airline_code), "Flight doesn't belong to this Airline");
        SeatCategory seat_category = getSeatCategoryEnum(category);
        require(seat_category != SeatCategory.NOT_FOUND, "Seat Category Not Found");
        require(!Strings.equal(FlightDateWiseSeatCategories[flight_number][flight_date][seat_category].number, flight_number), "Flight Seat Details Already Added");
        
        FlightDateWiseSeatCategories[flight_number][flight_date][seat_category] = FlightDateSeatCategory({
            number: flight_number,
            flight_date: flight_date,
            category: seat_category,
            total_seats: total_seats,
            available_seats: total_seats,
            booked_seats: new uint32[](0),
            seat_price: seat_price
        });
        FlightDateWise[flight_number][flight_date].total_seats+=total_seats;
        emit FlightDateSeatsAdded(flight_number, flight_date, seat_category, total_seats, seat_price);
    }

    function addFlightDateSeats(string memory flight_number, string memory flight_date, string memory category, uint16 total_seats, uint seat_price) public isAirline {
        string memory airline_code = Airlines[msg.sender].code;
        addFlightDateSeats(flight_number, airline_code, flight_date, category, total_seats, seat_price);
    }

    // Get All Flights 
    function getAllFligts() public view returns (string[] memory){
        return FlightDateIndex;
    }


    // Get Flight Details by flight number
    function getFlight(string memory flight_number, string memory flight_date) public view returns(Flight memory flight, FlightDate memory flightDate){
        flight = Flights[flight_number];
        flightDate=FlightDateWise[flight_number][flight_date];
    }

    // Get Fligt Seat Availabity by flight_numer, seat_category and no of seats
    function getFlightAvailability(string memory flight_number, string memory flight_date, string memory category, uint32 no_of_seats) public view returns(bool status, string memory message, uint price){
        SeatCategory seat_category = getSeatCategoryEnum(category);
        require(seat_category != SeatCategory.NOT_FOUND, "Seat Category Not Found");
        FlightDateSeatCategory memory FDSC = FlightDateWiseSeatCategories[flight_number][flight_date][seat_category];
        status=false;
        message="Not Available";
        price=0;
        if(FDSC.available_seats >= no_of_seats)
        {
            status=true;
            message="Avaiable";
            price=no_of_seats*FDSC.seat_price;
        }
    }

    // Buying Ticket
    function buyTicket(string memory flight_number, string memory date,  string memory category, uint32 no_of_seats) public payable isCustomer{
        // Checking Flight Availability
        bool status;
        string memory message;
        uint price;
        (status, message, price) = getFlightAvailability(flight_number, date, category, no_of_seats);
        require(status==true, "Tickets are not available");

        // Checking flight departure time should be greator then current time
        //uint current_time = block.timestamp;
        uint current_time = 1676160000; 
        require(Flights[flight_number].departure_timestamp > current_time, "Flight departure time is already past then current time, pls select another flight");
        
        // Checking the total ether transfered is equal to price for the ticlet
        require(msg.value >= price, "Total Ether should be equal to price");

        

        //return the extra ether send
        if(msg.value > price)
        {
            price=msg.value - price;
            payable(msg.sender).transfer(price*10**18);
        }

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
        string memory yearStr = Strings.toString(year);
        string memory monthStr = Strings.toString(month);
        string memory dayStr = Strings.toString(day);
        string memory hrStr = Strings.toString(hr);
        string memory minStr = Strings.toString(min);
        string memory secStr = Strings.toString(sec);
        if(month<10) monthStr = string.concat("0",Strings.toString(month));
        if(day<10) dayStr = string.concat("0",Strings.toString(day));
        if(hr<10) hrStr = string.concat("0",Strings.toString(hr));
        if(min<10) minStr = string.concat("0",Strings.toString(min));
        if(sec<10) secStr = string.concat("0",Strings.toString(sec));
        datetime = string.concat(yearStr, "-", monthStr, "-", dayStr, " ", hrStr, ":", minStr, ":", secStr);
    }

    // Function to covert epoch datetimestamp to Year, month, day
    function getDate(uint256 timestamp) private pure returns (string memory datetime)
    {
        uint256 year;
        uint256 month;
        uint256 day;
        (year, month, day) = BokkyPooBahsDateTimeLibrary.timestampToDate(timestamp);
        string memory yearStr = Strings.toString(year);
        string memory monthStr = Strings.toString(month);
        string memory dayStr = Strings.toString(day);
        if(month<10) monthStr = string.concat("0",Strings.toString(month));
        if(day<10) dayStr = string.concat("0",Strings.toString(day));
        datetime = string.concat(yearStr, "-", monthStr, "-", dayStr);
    
    }

    function getSeatCategoryEnum(string memory category) private pure returns(SeatCategory subcategory){
        if(Strings.equal(category,"ECONOMY")) return SeatCategory.ECONOMY;
        if(Strings.equal(category,"BUSINESS")) return SeatCategory.BUSINESS;
        if(Strings.equal(category,"FIRST_CLASS")) return SeatCategory.FIRST_CLASS;
        return SeatCategory.NOT_FOUND;
    }
    
    
}
