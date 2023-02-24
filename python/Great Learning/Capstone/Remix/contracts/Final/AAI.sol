//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

// Importing utility contracts
import "https://github.com/bokkypoobah/BokkyPooBahsDateTimeLibrary/blob/master/contracts/BokkyPooBahsDateTimeLibrary.sol";
import "https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/utils/Strings.sol";

contract AAI{

    //AAI address 
    address owner;

    // Airline Data Structures
    struct Airline {
        string code; // '6E'
        string name; // 'Indigo'
        address wallet; // airline address
        string[] Flights; // stores the flight number of that airline, 6E2716
    }
    mapping(string => address) AirlineRegisteredCodes; // ['6E'] => addresss
    mapping(address => Airline) public Airlines; // stores address wise mapping for Airlines
    event AirlineRegistered(string code, string name); // emit when new Airline Register
    // Customer Data Structures
    struct Customer {
        string name; // 'Deepak Verma'
        string email; // 'deepakv75@gmail.com'
        address wallet; // stores the address of the customer
        uint32[] Tickets; // stores all the tickets of the customer
    }
    mapping(string => address) CustomerRegisteredEmails; // ['6E'] => addresss
    mapping(address => Customer) public Customers; //stores address wise mapping for Customer
    event CustomerRegistered(string name, string email); // emit when Customer Register
    // Flight Data Structures
    string[] FightIndex;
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
    mapping(string => Flight) public Flights; // ['6E'] => Flight
    event FlightAdded(string number, string airline_code, string departure_city, string arrival_city); // emit when Flight Added
    // Fligt DateWise
    enum FlightStatus { SCHEDULED, ONTIME, DELAYED, CANCELLED, LANDED}
    struct FlightDate{
        string number; // '6E2716'
        string flight_date; // '2023-02-14'
        uint256 delay_in_mins; // 10
        uint16 total_seats; // total sets for the seat categories (calculate)
        uint32[] booked_seats; // stores confirmation id of all the tickets issued
        FlightStatus status; // status of the flight
    }
    // ['6E2716'] => ['2023-02-14"] => FlightDateSeats
    mapping(string => mapping(string => FlightDate)) public FlightDateWise;
    event FlightDateAdded(string number, string airline_code, string date); // emit when Flight Added Date Wise
    // Flight Datewise Seat Category
    string[3] SeatCategory = ["ECONOMY", "BUSINESS", "FIRST_CLASS"];
    struct FlightDateSeatCategory{
        string number; // '6E2716'
        string flight_date; // '2023-02-14'
        string seat_category; // Economy
        uint16 total_seats; // 180
        uint16 available_seats; // 180 will minus when ticket booked
        uint32[] booked_seats; // price of seat in wei (wei to eher = wei/(10**18)) and  (ether to wei = ether*(10**18)) 
        uint seat_price; // price of the seat in wei
    }
    mapping(string => mapping(string => mapping(string => FlightDateSeatCategory))) public FlightDateWiseSeatCategories;
    event FlightDateSeatsAdded(string number, string date, string seat_category, uint16 total_seats, uint price); // emit when Flight Seats Added
    // Ticket  Data Attributes
    enum TicketStatus {ISSUED, CLAIMED, CANCELLED, CANCELLED_BY_AIRLINE, DELAYED, ONTIME, COMPLETED}

     struct Ticket {
        uint32 confirmation_id; // unqiue confirmation id based on current time + customer_address + counter
        address customer; // customer address who owns the ticket
        string flight_number; // flight number that ticket issued for
        string flight_date;
        string seat_category; // 'ECONOMY'
        uint price; // price for the tickes in wei
        TicketStatus status; // status of the ticket
    }
    mapping(uint32 => Ticket) public Tickets; //stores the confimation id wise mapping for all the Tickets
    event TicketIssued(uint32 confirmation_id, string flight_number, string departure_time, string arrival_time, uint price); // emit when Ticket Issued
    constructor() {
        owner = msg.sender;
    }
    // Checking AAI
    modifier isAAI(){
        require(owner == msg.sender, "Only AAI can perform this task");
        _;
    }
    // Checking for Airline Account
    modifier isAirline() {
        require(Airlines[msg.sender].wallet == msg.sender, "Only Register Airline can perform this task");
        _;
    }
    // Checking for Customer Account
    modifier isCustomer() {
        require(Customers[msg.sender].wallet == msg.sender, "Only Register Customer can perform this task");
        _;
    }
    // For Registering Airline
    function RegisterAirline(string memory code, string memory name, address wallet) public isAAI{
        require(AirlineRegisteredCodes[code] == address(0), "Airline Already Registered");
        Airlines[wallet] = Airline(code, name, wallet, new string[](0));
        AirlineRegisteredCodes[code]=wallet;
        emit AirlineRegistered(code, name);
    }
    // For Registering Customer
    function RegisterCustomer(string memory name, string memory email) public {
        require(CustomerRegisteredEmails[email] == address(0)  , "Customer Already Register");
        Customers[msg.sender] = Customer(name, email, msg.sender, new uint32[](0));
        CustomerRegisteredEmails[email] = msg.sender;
        emit CustomerRegistered(name, email);
    }
    // For Adding Flight
    function AddFlight(string memory flight_number, string memory departure_city, string memory arrival_city, uint256 departure_timestamp, uint256 arrival_timestamp, uint8 cancel_penality_percentage) public isAirline {
        require(keccak256(bytes(Flights[flight_number].number)) != keccak256(bytes(flight_number)), "Flight Already Added");
        string memory departure_time = getDateTime(departure_timestamp);
        string memory arrival_time = getDateTime(arrival_timestamp);
        Flights[flight_number] = Flight({
            number: flight_number,
            airline_code: Airlines[msg.sender].code,
            departure_city: departure_city,
            arrival_city: arrival_city,
            departure_time: departure_time,
            arrival_time: arrival_time,
            departure_timestamp: departure_timestamp,
            arrival_timestamp: arrival_timestamp,
            duration_in_mins: (arrival_timestamp-departure_timestamp)/60,
            cancel_penality_percentage : cancel_penality_percentage
        });
        FightIndex.push(flight_number); 
        Airlines[msg.sender].Flights.push(flight_number);
        emit FlightAdded(flight_number, Airlines[msg.sender].code, departure_city, arrival_city);
    }
    // For Adding Flight Date
    function AddFlightDate(string memory flight_number, string memory flight_date) public isAirline {
        require(keccak256(bytes(Flights[flight_number].number)) == keccak256(bytes(flight_number)), "Flight Not Found");
        require(keccak256(bytes(Flights[flight_number].airline_code)) == keccak256(bytes(Airlines[msg.sender].code)), "Flight doesn't not belong this Airline"); 
        require(keccak256(bytes(FlightDateWise[flight_number][flight_date].flight_date)) != keccak256(bytes(flight_date)), "Flight For That Date Already Added");
        FlightDateWise[flight_number][flight_date] = FlightDate({
            number: flight_number,
            flight_date: flight_date,
            delay_in_mins: 0,
            total_seats: 0,
            booked_seats: new uint32[](0),
            status: FlightStatus.SCHEDULED
        }); 
        emit FlightDateAdded(flight_number, Airlines[msg.sender].code, flight_date);
    }
    // For Adding Flight Datewise Seat Category
    function AddFlightDateSeats(string memory flight_number, string memory flight_date, string memory seat_category, uint16 total_seats, uint seat_price) public isAirline {
        require(keccak256(bytes(Flights[flight_number].number)) == keccak256(bytes(flight_number)), "Flight Not Found");
        require(keccak256(bytes(Flights[flight_number].airline_code)) == keccak256(bytes(Airlines[msg.sender].code)), "Flight doesn't not belong this Airline"); 
        require(keccak256(bytes(FlightDateWise[flight_number][flight_date].flight_date)) == keccak256(bytes(flight_date)), "Flight Not Found for this Date");
        require(keccak256(bytes(seat_category)) == keccak256(bytes(SeatCategory[0])) || keccak256(bytes(seat_category)) == keccak256(bytes(SeatCategory[1])) || keccak256(bytes(seat_category)) == keccak256(bytes(SeatCategory[2])), "Seat Category not Found");
        require(keccak256(bytes(FlightDateWiseSeatCategories[flight_number][flight_date][seat_category].number)) != keccak256(bytes(flight_number)), "Flight Seat Details Already Added");
        
        FlightDateWiseSeatCategories[flight_number][flight_date][seat_category] = FlightDateSeatCategory({
            number: flight_number,
            flight_date: flight_date,
            seat_category: seat_category,
            total_seats: total_seats,
            available_seats: total_seats,
            booked_seats: new uint32[](0),
            seat_price: seat_price
        });
        FlightDateWise[flight_number][flight_date].total_seats+=total_seats;
        emit FlightDateSeatsAdded(flight_number, flight_date, seat_category, total_seats, seat_price);
    }
    // Get All Flights
    function GetAllFights() public view returns(string[] memory){
        return FightIndex;
    }
    // Get Details About Flihgt
    function GetFlightDetails(string memory flight_number) public view returns (Flight memory){
        return Flights[flight_number];
    }
    // Get Flight Availability
    function GetFlightAvailability(string memory flight_number, string memory flight_date, string memory seat_category, uint32 no_of_seats) public view returns(bool status, uint price, uint total_price){
        FlightDateSeatCategory memory _flightDateSeatCategory = FlightDateWiseSeatCategories[flight_number][flight_date][seat_category];
        status=false;
        price=0;
        total_price=0;
        if(_flightDateSeatCategory.available_seats >= no_of_seats)
        {
            status=true;
            price=_flightDateSeatCategory.seat_price;
            total_price=no_of_seats*price;
        }
    }
    // Buying Ticket
    function buyTicket(string memory flight_number, string memory flight_date,  string memory seat_category, uint32 no_of_seats) public payable isCustomer{
        //Check Flight 
        require(keccak256(bytes(Flights[flight_number].number)) == keccak256(bytes(flight_number)), "Flight Not Found");
        // Checking flight departure time should be greator then current time
        //uint current_time = block.timestamp;
        uint current_time = 1676160000; // 2023-02-12
        require(Flights[flight_number].departure_timestamp > current_time, "Flight departure time is already past then current time, pls select another flight");
        // Checking flight is not cancelled or landed
        require(FlightDateWise[flight_number][flight_date].status != FlightStatus.CANCELLED || FlightDateWise[flight_number][flight_date].status != FlightStatus.LANDED, "Flight is cancelled or landed");
        //Check for Seat Category
        require(keccak256(bytes(seat_category)) == keccak256(bytes(SeatCategory[0])) || keccak256(bytes(seat_category)) == keccak256(bytes(SeatCategory[1])) || keccak256(bytes(seat_category)) == keccak256(bytes(SeatCategory[2])), "Seat Category not Found");
        // Checking Flight Availability
        bool status;
        uint price;
        uint total_price;
        (status, price, total_price) = GetFlightAvailability(flight_number, flight_date, seat_category, no_of_seats);
        require(status==true, "Tickets are not available");
        // Checking the total ether transfered is equal to price for the ticlet
        require(msg.value >= price, "Total Ether should be equal to price");
        for(uint i=0; i< no_of_seats;i++){
            Ticket memory ticket;
            ticket.customer = msg.sender;
            ticket.flight_number=flight_number;
            ticket.flight_date=flight_date;
            ticket.price=price;
            ticket.status=TicketStatus.ISSUED;
            ticket.confirmation_id=uint32(block.timestamp + uint160(msg.sender) + i);
            Tickets[ticket.confirmation_id]=ticket;
            FlightDateWise[flight_number][flight_date].booked_seats.push(ticket.confirmation_id);
            FlightDateWiseSeatCategories[flight_number][flight_date][seat_category].booked_seats.push(ticket.confirmation_id);
            FlightDateWiseSeatCategories[flight_number][flight_date][seat_category].available_seats--;
            Customers[msg.sender].Tickets.push(ticket.confirmation_id);
            emit TicketIssued(ticket.confirmation_id, flight_number, Flights[flight_number].departure_time, Flights[flight_number].arrival_time, ticket.price);
        }
        //return the extra ether send
        if(msg.value > price)
        {
            uint extra_price=msg.value - total_price;
            payable(msg.sender).transfer(extra_price);
        }

    }
    // Get Ticket Details
    function GetTicketDetails(uint32 confirmation_id) public isCustomer view returns (uint32 confirmationId, string memory customer_name, string memory flight_number, string memory flight_date, uint price){
        Ticket memory _ticket = Tickets[confirmation_id];
        confirmationId=confirmation_id;
        customer_name=Customers[_ticket.customer].name;
        flight_number=_ticket.flight_number;
        flight_date=_ticket.flight_date;
        price=_ticket.price;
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


}