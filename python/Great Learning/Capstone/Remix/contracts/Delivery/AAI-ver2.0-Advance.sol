//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

/*  
 *  Contract - AAI (Avialtion Authority of India)
 * 
 *  Capstone Project - BlockChain Based Ticket Management
 * 
 *  Submitted By -  Srimathi Chanrasekaran (shreevnr@gmail.com)
 *                  Huzefa I Rangwala (huzefar@gmail.com)
 *                  Sudershan Shastri (sudershanshastri@gmail.com)
 *                  Abhinay Kumar (abhinayrevuru@gmail.com)
 *                  Deepak Verma (deepakv75@gmail.com)
 *
 *  Submiitted On -  13-March-2023 
 *  @auther Blockchain Capstone Group 1 (ADDS - Mar 22)
 *  @title BlockChain Based Ticket Management
 *  @notice Solidity Smart Contract for Implementing Airline Ticket Booking System
 *  @dev This simulation planned around these days '2023-02-14' in month of Feb 2023
 *  @dev We have tried to take actual Flight Data for 3 Airlines (Indigo, Vistara and Air India)
 *  @dev Implemented Adavance Feature of multiple cancellation penalty and multiple delay penalty slots
 */
contract AAI{
    
    //  AAI Address 
    address owner;
    //  Event emit after Receiving Ethers
    event Received(address sender, uint value);

    /*
     *  Relationship (1) - one and (M) - Many   
     *  
     *  Airline (1) has (M) FlightRoutes
     *  '6E' + '6E2176' => FlightRoute of Airline (Indigo) operating on DEL to BOM
     *  '6E' + '6E2175' => FlightRoute of Airline (Indigo) operation on DEL to IXC
     *  FlightRoute has composite key (airline_code + flight_number)  
     *
     *  FlightRoute (1) has (M) Flights
     *  '6E2176' flight route can have many flights on different dates like:
     *  '6E2716' + '2023-02-14' => Flight on '2023-02-14' 
     *  '6E2716' + '2023-02-15' => Flight on '2023-02-15'
     *  Flight has composite key (flight_number + date)
     *  
     *  Flight (1) has (M) FlightSeats
     *  '6E2176' + '2023-02-14' flight can have may flight seat category with total seats in each category like:
     *  '6E2176' + '2023-02-14' + 'ECONOMY' => FlightSeats on  Flight '6E2176' + '2023-02-14'
     *  '6E2176' + '2023-02-14' + 'BUSINESS' => FlightSeats on  Flight '6E2176' + '2023-02-14'
     *  '6E2176' + '2023-02-14' + 'FIRST_CLASS' => FlightSeats on  Flight '6E2176' + '2023-02-14'
     *  FligtSeat has composite key (flight_number + date + seat_category)    
     *  
     *  Customer (1) has (M) Tickets
     *  Customer 'address' can have many Tickets of differnt flights:
     *  'address1' + 'confirmation_id1' => Ticket of  'address1'
     *  'address2' + 'confirmation_id2' => Ticket of  'address2'
     *  Ticket has composite key ('address' + 'confirmation_id')
     *  
     *  FlightSeat (1) has (M) Tickets
     *  FlightSeat 'flight_seat_id' can have many Tickets:
     *  'flight_seat_id1' + 'confirmation_id1' => Ticket of  'flight_seat_id1'
     *  'flight_seat_id2' + 'confirmation_id3' => Ticket of  'flight_seat_id2'
     *  Ticket has composite key ('address' + 'confirmation_id')
     *  
     */
    
    //  Customer Data Structures and Events

    //  Customer Counter for generating unique key (primary key) for storing in Customer Mapping    
    uint CustomerCounter=0;

    //  Customer struct for storing individual Customer data
    struct Customer {
        string name; // 'Deepak Verma'
        string email; // 'deepakv75@gmail.com'
        address wallet; // stores the address of the customer
        uint32[] tickets; // stores all the ticket confirmation id of the customer
    }

    //  Customer Email to Customer unique key (primary key) map - for quick access of Customer data by its email
    mapping(string => uint) CustomerEmailMap; // ['deepakv75@gmail.com'] => CustomerCounter

    //  Customer Address to Customer unqiue key (primary key) map - for quick access of Customer data by its address
    mapping(address => uint)  CustomerAddressMap; // [address] => CustomerCounter

    //  Customer unquie key to Customer struct object map - for stroing all the customers
    mapping(uint => Customer)  Customers; // CustomerCounter => Customer

    //  Customer event emits when Customer Register
    event CustomerRegistered(uint customer_id,string name, string email); 

    //  Airline Data Structures and Events

    //  Airline Counter for generating unique key (primary key) for storing in Airlines Mapping
    uint AirlineCounter=0;

    //  Airline struct for storing individual Airline data
    struct Airline {
        string code; // '6E'
        string name; // 'Indigo'
        address wallet; // airline address
        mapping(string => uint) FlightRoutes; // ['6E2176'] => flight_route_id (FlightSeatCounter)
    }
    
    //  Airline Code to Airline unique key (primary key) map - for quick access of Airline data by its Code
    mapping(string => uint) AirlineCodeMap; // ['6E'] => AirlineCounter
   
    //  Airline Address to Airline unique key (primary key) map - for quikc access of Airline data by its Address
    mapping(address => uint) AirlineAddressMap; // [address] => AirlineCounter
    
    //  Airline unique key (primary key) to Airline struct Object map - to store data for all the Airlines 
    mapping(uint => Airline)  Airlines; // '1' => Airline

    //  Airline event emits when Airline successfully register
    event AirlineRegistered(uint airline_id, string code, string name); 

    //  Airline event emits when Airline Withdraw the amount
    event AirlineWithDrawnAmount(string flight_number, string flight_date, uint total_withdrawn_amount);

    //  Flight Data Structures and Events
    
    //  Flight status enum - for setting status for the flight
    enum FlightStatus {SCHEDULED, ONTIME, DELAYED, CANCELLED, LANDED}

    //  Flight Seat Category constanst for various seat categories
    string[3] SeatCategory = ["ECONOMY", "BUSINESS", "FIRST_CLASS"];
    
    //  FlightRoute Counter for generating unique key (primary key) for storing in FlightRoute Mapping   
    uint FlightRouteCounter=0;

    //  FligthRoute struct for storing individual FlightRoute data
    struct FlightRoute {
        uint airline_id; // AirlineCounter
        string number; // '6E2716'
        string departure_city; // 'DEL'
        string arrival_city; // 'BOM'
        string departure_time; // '2023-02-14 02:00:00'
        string arrival_time; // '2023-02-14 04:15:00'
        uint8 cancel_penalty_percentage; // cancellation percentage for cnaclling the ticket
        uint8 delay_penalty_percentage; // deplay penalty percentage in case of claim refund when delay
        mapping(string => uint) Flights; // ['2023-02-14'] => flight_id (FileCouter)
    }

    //  FlightRoute unquie key to FlightRoute struct object map - for stroing all the FlightRoutes
    mapping(uint => FlightRoute) FlightRoutes;

    // FlightRoute event emits when FlightRoute added 
    event FlightRouteAdded(uint flight_route_id, string number, string airline_code, string departure_city, string arrival_city); // emit when Flight Added

    //  Flight Counter for generating unique key (primary key) for storing in Flight Mapping 
    uint FlightCounter=0;

    //  Flight struct for storing individual Flight data
    struct Flight {
        uint flight_route_id; // FlightRouteCounter
        string flight_date; // '2023-02-14'
        uint16 total_seats; // '150'
        uint16 delay_in_mins; // '120'
        uint256 departure_timestamp; // 1676340000 (timestamp) to be calculated and passed from frontend
        uint256 arrival_timestamp; // 1676348100 (timestamp) to be calculated and passed from frontend
        uint256 revised_departure_timestamp; // add in case of delay (departure_timestamo + delay_in_mins
        uint256 actual_arrival_timestamp; // add in case of delay (arrival_timestamp + delay_in_mins
        uint256 duration_in_mins; // 135
        FlightStatus status; // FlightStatus enum
        uint32[] tickets; // storing confimration_id's of tickets
        mapping(string => uint) FlightSeats; // ['ECONOMY'] => flight_seat_id (FlightSeatCounter)
        bool withdrawn_by_airline; // true - if money withdrawn, false - if not
    }

    //  Flight unquie key to Flight struct object map - for stroing all the Flights
    mapping(uint => Flight) Flights;

    // Flight event emits when Fligh added 
    event FlightAdded(uint flight_id, string number, string airline_code, string date); // emit when Flight Added Date Wise
    
    // Flight event emits when Fligh Status Updated 
    event FlightStatusUpdated(uint flight_id, string number, string airline_code, string date, string status, uint change_in_mins);
    
    //  FlightSeat Counter for generating unique key (primary key) for storing in FlightSeats 
    uint FlightSeatCounter=0;

    //  FlightSeat struct for storing individual FlightSeat data
    struct FlightSeat {
        uint flight_id; // FlightSeatCounter
        string seat_category; // 'ECONOMY'
        uint16 total_seats; // '140'
        uint16 available_seats; // '140'
        uint seat_price; // price in wei
    }

    //  FlightSeat unquie key to FlightSeat struct object map - for stroing all the FlightSeats
    mapping(uint => FlightSeat) FlightSeats;

    //  FlightSeat event emits when FlighSeat added 
    event FlightSeatsAdded(uint flight_seat_id, string flight_number, string flight_date, string seat_category, uint16 total_seats, uint price); // emit when Flight Seats Added

    //  FlightRoute Index for storing all the FlightRoutes - help in finding total FilghtRoutes and displaying all Flight Routes
    string[] FlightRouteIndex; // ['6E2176', '6E2175']

    //  FlightRoute flight number to FlightRoute unique key map - for accessing Flight routes by flight number
    mapping(string => uint) FlightRouteArray; //['6E2176'] => flight_route_id (FlightRouteCounter);

    //  FlightSeat flight_number to flight_date to flight_seat_category to FlightSeatCategory unique key map - for accesssing Flight seats by flight_number + date + seat_category
    mapping(string => mapping(string => mapping(string => uint))) FlightSeatArray; //['6E2176'] => '2023-02-14' => 'ECONOMY' => flight_seat_id (FlightSeatCounter)

    //  Ticket  Data Attributes and Events

    //  Ticket status enum - for setting status for the Ticket    
    enum TicketStatus {ISSUED, CLAIMED, CANCELLED, CANCELLED_BY_AIRLINE, DELAYED, ONTIME, COMPLETED}

    //  Ticket struct for storing individual Ticket data
    struct Ticket {
        uint32 confirmation_id; // Unqiue confirmation id based on current time + customer_address + counter
        address customer; // customer address
        uint flight_seat_id; // FlightSeatCounter
        uint seat_price; // price in wei for ticket
        uint refund; // refunded amount in wei to customer
        uint penalty; // penalty amout in wei to airline
        TicketStatus status; // TicketStatus enum
    }

    //  Ticket confirmation id to Ticket struct object map - for stroing all the Tickets
    mapping(uint32 => Ticket)  Tickets;

    //  Ticket event emits when Ticket issued 
    event TicketIssued(uint32 confirmation_id, string flight_number, string flight_date, string seat_category, string departure_time, string arrival_time, uint price); // emit when Ticket Issued
    
    //  Ticket event emits when Ticket cancelled 
    event TicketCancelled(uint32 confirmation_id, uint seat_price, uint refund_to_customer, uint penalty_to_airline);
    
    //  Ticket event emits when Ticket claimed 
    event TicketClaimRefund(uint32 confirmation_id, uint seat_price, uint refund_to_customer, uint penalty_to_airline);
    
    //  Advance Features
    //  Multiple Cancellation Penalty Struct storing delay slots (in %)
    struct CancellationPenaltySlots{
        uint8 cancel_before_2hours;
        uint8 cancel_before_4hours;
        uint8 cancel_before_8hours;
        uint8 cancel_before_16hours;
        uint8 cancel_before_24hours;
    }

    //  Object for CancellationPenaltySlots struct
    CancellationPenaltySlots cancellation_penalty_slots;

    //  CancellationPenaltySlots event emits when Cancel Penalty slots added
    event CancellationPenaltySlotsAdded(uint8 hours2, uint8 hours4, uint8 hours8, uint8 hours16, uint8 hours24);

    //  Advance Features
    //  Multiple Deplay Penalty Struct storing delay slots (in %)
    struct DelayPenaltySlots{
        uint8 delay_more_than_2hours;
        uint8 delay_more_than_4hours;
        uint8 delay_more_than_8hours;
        uint8 delay_more_than_16hours;
        uint8 delay_more_than_24hours;
    }
    
    //  Object for DelayPenaltySlots struct
    DelayPenaltySlots delay_penalty_slots;

    //  DelayPenaltySlotsAdded event emits when Delay Penalty slots added
    event DelayPenaltySlotsAdded(uint8 hours2, uint8 hours4, uint8 hours8, uint8 hours16, uint8 hours24);
    

    //  @notice AAI Contract Constructor - setting AAI address as owner address
    //  @dev Calling AddCancellationPenaltySlot and AddDeplayPenaltySlot set the percentage
    constructor() {
        owner = msg.sender;
        owner = msg.sender;
        AddCancellationPenaltySlot(10, 20, 30, 40, 50); // adding cancellation slotts percentage
        AddDeplayPenaltySlot(20, 30, 40, 50, 100); // adding deplay slots percentage
    }

    // @notice Modifier to check for AAI account
    modifier isAAI(){
        require(owner == msg.sender, "AAI can only perform this task");
        _;
    }

    // @notice Modifier to check for Airline account
    modifier isAirline() {
        require(Airlines[getAirlineID()].wallet == msg.sender, "Register Airline can only perform this task");
        _;
    }

    // @notice Modifier to check for Customer account
    modifier isCustomer() {
        require(Customers[getCustomerID()].wallet == msg.sender, "Register Customer can only perform this task");
        _;
    }
/*  Actor - AAI
     *  @notice Airline Registration to be done by AAI
     *  
     *  @dev BusinessRule-1 - Airline code is IATA code and can register only once 
     *  @dev BusinessRule-2 - Two Airlines can not register with same address  
     *
     *  @param code Airline code '6E'
     *  @param name Airline name 'Indigo'
     *  @param wallet Airline addres '0x'
     *
     *  @return AirlineRegistered event
     */
    function RegisterAirline(string memory code, string memory name, address wallet) public isAAI{
        require(bytes(code).length != 0 && bytes(name).length != 0 && wallet != address(0), "All fields are mandatory");
        require(wallet != owner, "AAI address can not register for Airline");
        require(AirlineCodeMap[code] == uint(0) && AirlineAddressMap[wallet] == uint(0), "Airline Already Registered");
        AirlineCounter++;
        Airlines[AirlineCounter].code = code;
        Airlines[AirlineCounter].name = name;
        Airlines[AirlineCounter].wallet = wallet;
        AirlineAddressMap[wallet]=AirlineCounter;
        AirlineCodeMap[code]=AirlineCounter;
        emit AirlineRegistered(AirlineCounter, code, name);
    }

    /*  Actor - Customer
     *  @notice Customer Registration to be done by Customer
     *  
     *  @dev BusinessRule-1 - Customer email can register only once 
     *  @dev BusinessRule-2 - Two Customer can not register with same address  
     *
     *  @param name Customer name 'Deepak Verma'
     *  @param email Airline name 'deepakv75@gmail.com'
     *
     *  @return CustomerRegistered event
     */
    function RegisterCustomer(string memory name, string memory email) public {
        require(bytes(name).length != 0 && bytes(email).length != 0, "All fields are mandatory");
        require(msg.sender != owner, "AAI address can not register for Customer");
        address wallet=msg.sender;
        require(CustomerEmailMap[email] == uint(0) && getCustomerID() == uint(0), "Customer Already Registered");
        CustomerCounter++;
        Customers[CustomerCounter].name = name;
        Customers[CustomerCounter].email = email;
        Customers[CustomerCounter].wallet = wallet;
        CustomerAddressMap[wallet]=CustomerCounter;
        CustomerEmailMap[email]=CustomerCounter;
        emit CustomerRegistered(CustomerCounter, name, email);
    }

    /*  Actor - Airline
     *  @notice Flight Route to be added by Airline
     *  
     *  @dev BusinessRule-1 - FlightRoute flight_number is unique and can be added only once for a particular airline
     *
     *  @param flight_number Flight route flight name '6E2176'
     *  @param departure_city Departure city of the Flight Route 'DEL'
     *  @param arrival_city Arrival city of the Flight Route 'BOM'
     *  @param departure_time Departure time of the Flight Route '02:00'
     *  @param arrival_time Arrival time of the Flight Route '04:00'
     *  @param cancel_penalty_percentage Cancel penalty of the Flight Route '10'
     *  @param delay_penalty_percentage Delay penalty of the Flight Route '5'
     *
     *  @return FlightRouteAdded event
     */
    function AddFlightRoute(string memory flight_number, string memory departure_city, string memory arrival_city, string memory departure_time, string memory arrival_time, uint8 cancel_penalty_percentage, uint8 delay_penalty_percentage) public isAirline {
        require(bytes(flight_number).length != 0 && bytes(departure_city).length != 0 && bytes(arrival_city).length != 0 && bytes(departure_time).length != 0 && bytes(arrival_time).length != 0 && cancel_penalty_percentage != uint8(0) && delay_penalty_percentage != uint8(0), "All fields are mandatory");
        uint airline_id = getAirlineID();
        require(getAirlineFlightRouteID(flight_number) == uint(0), "Flight Route Already Added");
        FlightRouteCounter++;
        FlightRoutes[FlightRouteCounter].airline_id = airline_id;
        FlightRoutes[FlightRouteCounter].number = flight_number;
        FlightRoutes[FlightRouteCounter].departure_city = departure_city;
        FlightRoutes[FlightRouteCounter].arrival_city = arrival_city;
        FlightRoutes[FlightRouteCounter].departure_time = departure_time;
        FlightRoutes[FlightRouteCounter].arrival_time = arrival_time;
        FlightRoutes[FlightRouteCounter].cancel_penalty_percentage = cancel_penalty_percentage;
        FlightRoutes[FlightRouteCounter].delay_penalty_percentage = delay_penalty_percentage;
        FlightRouteIndex.push(flight_number);
        Airlines[airline_id].FlightRoutes[flight_number]=FlightRouteCounter;
        FlightRouteArray[flight_number]=FlightRouteCounter;
        emit FlightRouteAdded(FlightRouteCounter, flight_number, Airlines[airline_id].code, departure_city, arrival_city);
    }

    /*  Actor - Airline
     *  @notice Flights for a Flight Route to be added by Airline
     *  
     *  @dev BusinessRule-1 - Check flight route already added for that Airline
     *  @dev BusinessRule-2 - Flight composite key (flight_number + date) is unique and can be added once
     *
     *  @param flight_number Flight route flight name '6E2176'
     *  @param flight_date Flight date '2023-02-14'
     *  @param departure_timestamp Departure timestamp in epoch time '1676340000' - Tuesday, 14 February 2023 02:00:00
     *  @param arrival_timestamp Arrival timestamp in epoch time '1676348100' - Tuesday, 14 February 2023 04:15:00
     *
     *  @return FlightAdded event
     */
    function AddFlight(string memory flight_number, string memory flight_date, uint256 departure_timestamp, uint256 arrival_timestamp) public isAirline {
        require(bytes(flight_number).length != 0 && bytes(flight_date).length != 0 && departure_timestamp != uint(0) && arrival_timestamp != uint(0), "All fields are mandatory");
        uint airline_id = getAirlineID();
        uint flight_route_id = getAirlineFlightRouteID(flight_number);
        require(flight_route_id != uint(0), "Flight Route Not Found");
        require(getAirlineFlightID(flight_number, flight_date) == uint(0), "Flight Already Added");
        FlightCounter++;
        Flights[FlightCounter].flight_route_id = flight_route_id;
        Flights[FlightCounter].flight_date = flight_date;
        Flights[FlightCounter].withdrawn_by_airline = false;
        Flights[FlightCounter].departure_timestamp = departure_timestamp;
        Flights[FlightCounter].arrival_timestamp = arrival_timestamp;
        Flights[FlightCounter].duration_in_mins = (arrival_timestamp-departure_timestamp)/60;
        Flights[FlightCounter].revised_departure_timestamp = departure_timestamp ; 
        Flights[FlightCounter].actual_arrival_timestamp = arrival_timestamp; 
        Flights[FlightCounter].status = FlightStatus.SCHEDULED;
        FlightRoutes[flight_route_id].Flights[flight_date]=FlightCounter;
        emit FlightAdded(FlightCounter, flight_number, Airlines[airline_id].code, flight_date);
    }

    /*  Actor - Airline
     *  @notice FlightSets for a Flight for a particular Flight Route to be added by Airline
     *  
     *  @dev BusinessRule-1 - Check flight route already added for that Airline
     *  @dev BusinessRule-2 - Check flight (flight_number + flight_date) already added for that Flight route
     *  @dev BusinessRule-3 - FlightSeat composite key (flight_number + flight_date + seat_category) is unique and can be added only once
     *
     *  @param flight_number Flight route flight name '6E2176'
     *  @param flight_date Flight date '2023-02-14'
     *  @param seat_category Seat category 'ECONONY'
     *  @param total_seats Total seats for the category '150'
     *  @param seat_price Seat price in wei for the category '2000000000000000000'
     *
     *  @return FlightSeatsAdded event
     */
    function AddFlightSeats(string memory flight_number, string memory flight_date, string memory seat_category, uint16 total_seats, uint seat_price) public isAirline {
        require(bytes(flight_number).length != 0 && bytes(flight_date).length != 0 && bytes(seat_category).length != 0 && total_seats != uint16(0) && seat_price != uint(0), "All fields are mandatory");
        uint flight_route_id = getAirlineFlightRouteID(flight_number);
        require(flight_route_id != uint(0), "Flight Route Not Found");
        uint flight_id = getAirlineFlightID(flight_number, flight_date);
        require(flight_id != uint(0), "Flight Not Found");
        require(getAirlineFlightSeatID(flight_number, flight_date, seat_category)== uint(0), "Flight Seat Details Already Added");
        require(isValidCategory(seat_category), "Seat Category not Found");
        FlightSeatCounter++;
        FlightSeats[FlightSeatCounter].flight_id = flight_id;
        FlightSeats[FlightSeatCounter].seat_category = seat_category;
        FlightSeats[FlightSeatCounter].total_seats = total_seats;
        FlightSeats[FlightSeatCounter].available_seats = total_seats;
        FlightSeats[FlightSeatCounter].seat_price = seat_price;
        Flights[flight_id].FlightSeats[seat_category]=FlightSeatCounter;
        Flights[flight_id].total_seats+=total_seats;
        FlightSeatArray[flight_number][flight_date][seat_category] = FlightSeatCounter;
        emit FlightSeatsAdded(FlightSeatCounter, flight_number, flight_date, seat_category, total_seats, seat_price);
    }

    /*  Actor - AAI
     *  @notice AAI register cancel penalty percentage in various time slots;
     *
     *  @param hours2 Cancel penalty percentage before 2 hours 
     *  @param hours4 Cancel penalty percentage before 4 hours 
     *  @param hours8 Cancel penalty percentage before 8 hours 
     *  @param hours16 Cancel penalty percentage before 16 hours 
     *  @param hours24 Cancel penalty percentage before 24 hours 
     *
     *  @return CancellationPenaltySlotsAdded event
     */
    function AddCancellationPenaltySlot(uint8 hours2, uint8 hours4, uint8 hours8, uint8 hours16, uint8 hours24) public isAAI{
        require(hours2 != uint8(0) && hours4 != uint8(0) && hours8 != uint8(0) && hours16 != uint8(0) && hours24 != uint8(0), "All fields are mandatory");
        cancellation_penalty_slots = CancellationPenaltySlots(hours2, hours4, hours8, hours16, hours24);
        emit CancellationPenaltySlotsAdded(hours2, hours4, hours8, hours16, hours24);
    }

    /*  Actor - AAI
     *  @notice AAI register delay penalty percentage in various time slots;
     *
     *  @param hours2 delay penalty percentage after 2 hours 
     *  @param hours4 delay penalty percentage after 4 hours 
     *  @param hours8 delay penalty percentage after 8 hours 
     *  @param hours16 delay penalty percentage after 16 hours 
     *  @param hours24 delay penalty percentage after 24 hours 
     *
     *  @return DelayPenaltySlotsAdded event
     */
    function AddDeplayPenaltySlot(uint8 hours2, uint8 hours4, uint8 hours8, uint8 hours16, uint8 hours24) public isAAI{
        require(hours2 != uint8(0) && hours4 != uint8(0) && hours8 != uint8(0) && hours16 != uint8(0) && hours24 != uint8(0), "All fields are mandatory");
        delay_penalty_slots = DelayPenaltySlots(hours2, hours4, hours8, hours16, hours24);
        emit DelayPenaltySlotsAdded(hours2, hours4, hours8, hours16, hours24);
    }
    
    /*  Actor - Anyone
     *  @notice Get all the flight routes register in AAI contract by all airlines
     *
     *  @return FlightRouteIndex Flight route array of flight numbers
     */
    function GetAllFlightRoutes() public view returns (string[] memory){
        return FlightRouteIndex;
    }

    /*  Actor - Anyone
     *  @notice Get a flight detail for a particular flight
     *  
     *  @dev BusinessRule-1 - Check flight route  added for that Airline
     *  @dev BusinessRule-2 - Check flight (flight_number + flight_date)  added for that Flight route
     *
     *  @param flight_number Flight route flight name '6E2176'
     *  @param flight_date Flight date '2023-02-14'
     *
     *  @return number Flight number
     *  @return date Flight date
     *  @return departure_city Departure city
     *  @return arrival_city Arrival city
     *  @return departure_time Departure time
     *  @return cancel_penalty_percentage Flight cancel penalty percentage
     *  @return delay_penalty_percentage Flight delay penalty percentage
     *  @return total_seats Flight total seats
     *  @return available_seats Flight available seats
     */
    function GetFlightDetails(string memory flight_number, string memory flight_date) public view returns (string memory number, string memory date, string memory departure_city, string memory arrival_city, string memory departure_time, string memory arrival_time, FlightStatus status, uint8 cancel_penalty_percentage, uint8 delay_penalty_percentage, uint total_seats, uint available_seats){
        uint flight_route_id = FlightRouteArray[flight_number];
        require(flight_route_id != uint(0), "Flight Route Not Found");
        number=flight_number;
        date=flight_date;
        uint flight_id = FlightRoutes[flight_route_id].Flights[flight_date];
        require(flight_id != uint(0), "Flight Not Found");
        uint flight_seat_id_for_economy = Flights[flight_id].FlightSeats[SeatCategory[0]];
        uint flight_seat_id_for_business = Flights[flight_id].FlightSeats[SeatCategory[1]];
        uint flight_seat_id_for_first_class = Flights[flight_id].FlightSeats[SeatCategory[2]];
        departure_city=FlightRoutes[flight_route_id].departure_city;
        arrival_city=FlightRoutes[flight_route_id].arrival_city;
        departure_time=FlightRoutes[flight_route_id].departure_time;
        arrival_time=FlightRoutes[flight_route_id].arrival_time;
        status=Flights[flight_id].status;
        cancel_penalty_percentage = FlightRoutes[flight_route_id].cancel_penalty_percentage;
        delay_penalty_percentage = FlightRoutes[flight_route_id].delay_penalty_percentage;
        total_seats = FlightSeats[flight_seat_id_for_economy].total_seats + FlightSeats[flight_seat_id_for_business].total_seats + FlightSeats[flight_seat_id_for_first_class].total_seats;
        available_seats = FlightSeats[flight_seat_id_for_economy].available_seats + FlightSeats[flight_seat_id_for_business].available_seats + FlightSeats[flight_seat_id_for_first_class].available_seats;
    }

    /*  Actor - Anyone
     *  @notice Checking for flight seat availability for a particular seat category in a particular flight
     *  
     *  @dev BusinessRule-1 - Check flight seats  added for flight for a particular date
     *
     *  @param flight_number Flight route flight name '6E2176'
     *  @param flight_date Flight date '2023-02-14'
     *  @param seat_category Seat category 'ECONOMY'
     *  @param no_of_seats Number of seat required '2'
     *
     *  @return status Flight seat availablity 'true' - available and 'false' - not available
     *  @return seat_price Flight seat price 
     *  @return total_price Flight total seat price required
     */
    function GetFlightAvailability(string memory flight_number, string memory flight_date, string memory seat_category, uint16 no_of_seats) public view returns(bool status, uint seat_price, uint total_price){
        uint flight_seat_id = FlightSeatArray[flight_number][flight_date][seat_category];
        require(flight_seat_id != uint(0), "Flight Seats Not Found");
        uint flight_id =  FlightSeats[flight_seat_id].flight_id;
        require(Flights[flight_id].status != FlightStatus.CANCELLED && Flights[flight_id].status != FlightStatus.LANDED, "Flight is cancelled or landed");
        if(FlightSeats[flight_seat_id].available_seats >= no_of_seats){
            status=true;
            seat_price=FlightSeats[flight_seat_id].seat_price;
            total_price=no_of_seats*seat_price;
        }
    }

    /*  Actor - Customer
     *  @notice Customer can buy ticket for a particular seat category on a particular flight
     *  
     *  @dev BusinessRule-1 - Check flight seats added for flight for a particular date
     *  @dev BusinessRule-2 - Check flight details are not of previous date check with current time
     *  @dev BusinessRule-3 - Check flight is not cancelled or already landed
     *  @dev BusinessRule-4 - Check valid seat category is enter
     *  @dev BusinessRule-5 - Check no of seats available which customer desire to buy
     *  @dev BusinessRule-6 - Check total ether passed (msg.value) is greator then equal to total price required
     *  @dev BusinessRule-7 - Return extra ether to the customer
     *
     *  @dev ForTesting - For testing setting current_time to Sunday, 12 February 2023 00:00:00
     *
     *  @param flight_number Flight route flight name '6E2176'
     *  @param flight_date Flight date '2023-02-14'
     *  @param seat_category Seat category 'ECONOMY'
     *  @param no_of_seats Number of seat required '2'
     *
     *  @return TicketIssued event for all the tickets (if 2 tickets it would emit twice)
     */
    function BuyTicket(string memory flight_number, string memory flight_date,  string memory seat_category, uint32 no_of_seats) public payable isCustomer{
        //Check Flight 
        uint flight_seat_id = FlightSeatArray[flight_number][flight_date][seat_category];
        require(flight_seat_id != uint(0), "Flight Seats Not Found");
        uint flight_id =  FlightSeats[flight_seat_id].flight_id;
        uint flight_route_id = Flights[flight_id].flight_route_id;

        // Checking flight departure time should be greator then current time
        // uint current_time = block.timestamp;
        uint current_time = 1676160000; // Sunday, 12 February 2023 00:00:00
        require(Flights[flight_id].departure_timestamp > current_time, "Flight is of previous date");
        
        // Checking flight is not cancelled or landed
        require(Flights[flight_id].status != FlightStatus.CANCELLED && Flights[flight_id].status != FlightStatus.LANDED, "Flight is cancelled or landed");
        
        //Check for Seat Category
        require(isValidCategory(seat_category), "Seat Category not Found");
        
        // Checking Flight Availability
        require(FlightSeats[flight_seat_id].available_seats >= no_of_seats, "Tickets are not available");
        
        uint seat_price = FlightSeats[flight_seat_id].seat_price;
        uint total_price = no_of_seats * seat_price;
        
        // Checking the total ether transfered is equal to price for the ticlet
        require(msg.value >= total_price, "Total Ether should be equal to price");
        
        uint32 confirmation_id;
        for(uint i=0; i< no_of_seats;i++){
            confirmation_id = uint32(block.timestamp + uint160(msg.sender) + i);
            Tickets[confirmation_id].confirmation_id = confirmation_id;
            Tickets[confirmation_id].customer = msg.sender;
            Tickets[confirmation_id].flight_seat_id = flight_seat_id;
            Tickets[confirmation_id].seat_price = seat_price;
            if(Flights[flight_id].status == FlightStatus.SCHEDULED)
                Tickets[confirmation_id].status = TicketStatus.ISSUED;
            else if(Flights[flight_id].status == FlightStatus.DELAYED)
                Tickets[confirmation_id].status = TicketStatus.DELAYED;
            else if(Flights[flight_id].status == FlightStatus.ONTIME)
                Tickets[confirmation_id].status = TicketStatus.ONTIME;
            Flights[flight_id].tickets.push(confirmation_id);
            Customers[getCustomerID()].tickets.push(confirmation_id);   
            FlightSeats[flight_seat_id].available_seats--;
            emit TicketIssued(confirmation_id, flight_number, flight_date, seat_category, FlightRoutes[flight_route_id].departure_time, FlightRoutes[flight_route_id].arrival_time, seat_price);
        }
        // return the extra ether send
        if(msg.value > total_price)
        {
            uint extra_price=msg.value - total_price;
            payable(msg.sender).transfer(extra_price);
        }

    }

    /*  Actor - Customer
     *  @notice Get all the ticket of the customer
     *  
     *  @return ticket[] all the ticket for that customer
     */
    function GetAllTickets() public view isCustomer returns (uint32[] memory){
        return Customers[getCustomerID()].tickets;
    }

    /*  Actor - Customer
     *  @notice Get a ticket details of the Customer
     *  
     *  @dev BusinessRule-1 - Check for valid confimration id
     *  @dev BusinessRule-2 - Check confirmation id belongs to the same customer
     *
     *  @param confirmation_id Ticket confirmation id
     *
     *  @return ticket_id Ticket id
     *  @return customer_name Customer name
     *  @return flight_number Fligh number
     *  @return flight_date Flight date
     *  @return departure_city Departure city
     *  @return arrival_city Arrival city
     *  @return departure_time Scheduled departure time
     *  @return arrival_time Scheduled arrival time
     *  @return seat_price Seat price
     *  @return refund event Refund if any
     *  @return status Ticket Status
     */
    function GetTicketDetails(uint32 confirmation_id) public isCustomer view returns (uint32 ticket_id, string memory customer_name, string memory flight_number, string memory seat_category, string memory flight_date, string memory departure_city, string memory arrival_city, string memory departure_time, string memory arrival_time, uint seat_price, uint refund, string memory status){
        Ticket memory _ticket = Tickets[confirmation_id];
        require(_ticket.confirmation_id != uint32(0), "Confirmation id not found");
        ticket_id = confirmation_id;
        address customer = _ticket.customer;
        require(_ticket.customer == msg.sender, "Ticket doesn't belong to you");
        uint customer_id = CustomerAddressMap[customer];
        customer_name = Customers[customer_id].name;
        uint flight_seat_id=_ticket.flight_seat_id;
        uint flight_id = FlightSeats[flight_seat_id].flight_id;
        uint flight_route_id=Flights[flight_id].flight_route_id;
        flight_number = FlightRoutes[flight_route_id].number;
        seat_category = FlightSeats[flight_seat_id].seat_category;
        flight_date = Flights[flight_id].flight_date;
        departure_city = FlightRoutes[flight_route_id].departure_city;
        arrival_city = FlightRoutes[flight_route_id].arrival_city;
        departure_time = FlightRoutes[flight_route_id].departure_time;
        arrival_time = FlightRoutes[flight_route_id].arrival_time;
        seat_price = _ticket.seat_price;
        refund = _ticket.refund;
        status = getTicketStatusText(_ticket.status);
    }

    /*  Actor - Customer
     *  @notice Cancel Ticket can be done by Customer for his tickets
     *  
     *  @dev BusinessRule-1 - Check for valid confimration id
     *  @dev BusinessRule-2 - Check confirmation id belongs to the same customer
     *  @dev BusinessRule-3 - Customer can cancel ticket before 2 hours of schedule or revised departure time
     *  @dev BusinessRule-4 - Customer can not cancel tickets which are already cancelled, claimed or completed
     *  @dev BusinessRule-5 - Customer should get a refund minus the cancelation panelity as per the cancellation penalty slots define by AAI
     *
     *  @dev ForTesting - For testing setting current_time to Tuesday, 14 February 2023 00:35:37
     *
     *  @param confirmation_id Ticket confirmation id
     *
     *  @return TicketCancelled event 
     */
    function CancelTicket(uint32 confirmation_id) public payable isCustomer{
        Ticket memory _ticket = Tickets[confirmation_id];
        require(_ticket.confirmation_id != uint32(0), "Confirmation id not found");
        require(_ticket.customer == msg.sender, "Ticket doesn't belong to you");
        require(_ticket.status == TicketStatus.ISSUED || _ticket.status == TicketStatus.ONTIME || _ticket.status == TicketStatus.DELAYED, "Ticket can not be canncelled");
        uint flight_seat_id = _ticket.flight_seat_id;
        uint flight_id = FlightSeats[flight_seat_id].flight_id;
        uint flight_route_id = Flights[flight_id].flight_route_id;
        // uint current_time = block.timestamp;
        uint current_timestamp = 1676334937; // Tuesday, 14 February 2023 00:35:37
        uint revised_departure_timestamp = Flights[flight_id].revised_departure_timestamp;
        // checking cancellation not passed the 2 hours window
        require(revised_departure_timestamp > (current_timestamp + 2 hours), "Cancellation passed 2 hours window");
        uint cancel_penalty_percentage=1;
        if(current_timestamp <= (revised_departure_timestamp - 24 hours))
            cancel_penalty_percentage = cancellation_penalty_slots.cancel_before_24hours;
        else if(current_timestamp <= (revised_departure_timestamp -  16 hours))
            cancel_penalty_percentage = cancellation_penalty_slots.cancel_before_16hours;
        else if(current_timestamp <= (revised_departure_timestamp -  8 hours))
            cancel_penalty_percentage = cancellation_penalty_slots.cancel_before_8hours;
        else if(current_timestamp <= (revised_departure_timestamp -  4 hours))
            cancel_penalty_percentage = cancellation_penalty_slots.cancel_before_4hours;
        else if(current_timestamp <= (revised_departure_timestamp -  2 hours))
            cancel_penalty_percentage = cancellation_penalty_slots.cancel_before_2hours;    
        //uint cancel_penalty_percentage = FlightRoutes[flight_route_id].cancel_penalty_percentage;
        address airline_address = Airlines[FlightRoutes[flight_route_id].airline_id].wallet;
        uint penalty = _ticket.seat_price * cancel_penalty_percentage/100;
        uint refund = _ticket.seat_price - penalty;
        Tickets[confirmation_id].refund = refund;
        Tickets[confirmation_id].penalty = penalty;
        Tickets[confirmation_id].status = TicketStatus.CANCELLED;
        payable(_ticket.customer).transfer(refund);
        payable(airline_address).transfer(penalty);
        FlightSeats[flight_seat_id].available_seats++;
        emit TicketCancelled(confirmation_id, _ticket.seat_price, refund, penalty);

    }

    /*  Actor - Airline
     *  @notice Airline can update the status of a particular flight
     *  
     *  @dev BusinessRule-1 - Check flight route added for flight for a particular date
     *  @dev BusinessRule-2 - Check flight (flight_number + flight_date) added for that flight route
     *  @dev BusinessRule-3 - Check flight can be update within 24 hours of scheduled departure time
     *  @dev BusinessRule-4 - Flight status can not update for flights which are cancelled or landed 
     *  @dev BusinessRule-5 - In case of 'Delay' delay mins to be added in schedule departure time and schedule arrival time to get revised departure time and actual arrival time
     *  @dev BusinessRule-6 - In case of 'Landed' and delay is there in landing then delay mins to be added in schedule arrival time to get actual arrival time
     *  @dev BusinessRule-7 - Ticket status should be marked according for all the booked tickets for that flight (pre processing the ticket data for claim and withdrawn purpose)
     *
     *  @dev ForTesting - For testing setting current_time to Wednesday, 15 February 2023 09:30:20
     *
     *  @param flight_number Flight route flight name '6E2176'
     *  @param flight_date Flight date '2023-02-14'
     *  @param status FlightStatus 'DELAY'
     *  @param time_in_mins Delay time in case of 'DELAY' or 'LANDED' if actual arrival time is greator then schedule arrival time 
     *
     *  @return FlightStatusUpdated event
     */
    function UpdateFlightStatus(string memory flight_number, string memory flight_date, FlightStatus status, uint16 time_in_mins) public isAirline{
        uint airline_id = getAirlineID();
        uint flight_route_id = getAirlineFlightRouteID(flight_number);
        require(flight_route_id != uint(0),"Flight Route not Found");
        uint flight_id = getAirlineFlightID(flight_number, flight_date);
        require(flight_id != uint(0), "Flight not found");
        //uint current_time = block.timestamp;
        uint current_timestamp = 1676367020; // Wednesday, 15 February 2023 09:30:20
        uint departure_timestamp = Flights[flight_id].departure_timestamp;
        // checking flight is getting update within 24 hours of schedule departure time
        require(current_timestamp > departure_timestamp  && current_timestamp < (departure_timestamp + 24 hours), "Flight can be updated with in 24 hours of departure_time");
        FlightStatus current_status = Flights[flight_id].status;
        // checking the flight status not already cancelled or landed
        require(current_status == FlightStatus.SCHEDULED || current_status == FlightStatus.ONTIME || current_status == FlightStatus.DELAYED, "Flight status already updated");
        if(status != FlightStatus.SCHEDULED){
            Flights[flight_id].status = status;
            if(status == FlightStatus.DELAYED || status == FlightStatus.LANDED){
                if(status != FlightStatus.LANDED){
                    // calculating revised departure time
                    uint revised_departure_timestamp = Flights[flight_id].departure_timestamp + (uint(time_in_mins) * 60);
                    Flights[flight_id].revised_departure_timestamp = revised_departure_timestamp;
                }
                // calculating actual arrival time
                uint arrival_timestamp = Flights[flight_id].arrival_timestamp + (uint(time_in_mins) * 60);
                Flights[flight_id].actual_arrival_timestamp = arrival_timestamp;
                Flights[flight_id].delay_in_mins = time_in_mins;
            }
            for(uint i=0; i< Flights[flight_id].tickets.length; i++){
                Ticket memory _ticket = Tickets[Flights[flight_id].tickets[i]];
                if(_ticket.status == TicketStatus.ISSUED || _ticket.status == TicketStatus.DELAYED || _ticket.status == TicketStatus.ONTIME){
                    if(status == FlightStatus.DELAYED){
                        Tickets[Flights[flight_id].tickets[i]].status = TicketStatus.DELAYED;
                    }
                    else if(status == FlightStatus.CANCELLED){
                        Tickets[Flights[flight_id].tickets[i]].status = TicketStatus.CANCELLED_BY_AIRLINE;
                        //Tickets[Flights[flight_id].tickets[i]].refund = _ticket.seat_price;
                        //payable(_ticket.customer).transfer(_ticket.seat_price);
                    }
                    else if(status == FlightStatus.ONTIME){
                        Tickets[Flights[flight_id].tickets[i]].status = TicketStatus.ONTIME;
                    }
                    else if(status == FlightStatus.LANDED){
                        Tickets[Flights[flight_id].tickets[i]].status = TicketStatus.COMPLETED;
                        //payable(Airlines[airline_id].wallet).transfer(_ticket.seat_price);
                    }
                }
            }
        } 
        string memory status_text = getFlightStatusText(status);
        emit FlightStatusUpdated(flight_id, flight_number, Airlines[airline_id].code, flight_date, status_text, time_in_mins);
        //FlightStatus {SCHEDULED, ONTIME, DELAYED, CANCELLED, LANDED}
        // TicketStatus {ISSUED, CLAIMED, CANCELLED, CANCELLED_BY_AIRLINE, DELAYED, ONTIME, COMPLETED}
    }

    /*  Actor - Airline
     *  @notice Airline withdraw ammount for a particular flight from AAI contract after its completed
     *  
     *  @dev BusinessRule-1 - Check flight (flight_number + flight_date) added for that flight route
     *  @dev BusinessRule-2 - Check if Airline already withdrawn the amount
     *  @dev BusinessRule-3 - Check if Flight status is landed, airline can withdraw amount for completed flights
     *  @dev BusinessRule-4 - Airline can withdraw the amount after 48 hours of flight actual arrival time (SET BY US)
     *
     *  @dev ForTesting - For testing setting current_time to Monday, 20 February 2023 14:11:20
     *
     *  @param flight_number Flight route flight name '6E2176'
     *  @param flight_date Flight date '2023-02-14'
     *
     *  @return AirlineWithDrawnAmount event with total amout withdawn
     */
    function WithDrawAmount(string memory flight_number, string memory flight_date) public payable isAirline {
        uint airline_id = getAirlineID();
        uint flight_id = getAirlineFlightID(flight_number, flight_date);
        require(flight_id != uint(0), "Flight not found");
        require(Flights[flight_id].withdrawn_by_airline == false, "Amout Already Withdrawn");
        // uint current_time = block.timestamp;
        // checking flight is landed or not
        require(Flights[flight_id].status == FlightStatus.LANDED, "Flight yet not complete");
        uint current_timestamp = 1676902280; //Monday, 20 February 2023 14:11:20
        uint total_withdrawn_amount=0;
        // putting 48 hours check. Airline can withdraw money after 48 hours of the flight acutal_arrival_timestamp
        require((Flights[flight_id].actual_arrival_timestamp + 48 hours) < current_timestamp, "Flight withdrawn not allowed before 48 hours of actual arrival time");
        for(uint i=0; i<Flights[flight_id].tickets.length;i++){
            uint32 confirmation_id = Flights[flight_id].tickets[i];
            Ticket memory _ticket = Tickets[confirmation_id];
            if(_ticket.status == TicketStatus.COMPLETED){
                total_withdrawn_amount+=_ticket.seat_price;
                payable(Airlines[airline_id].wallet).transfer(_ticket.seat_price);
            }
        }
        Flights[flight_id].withdrawn_by_airline = true;
        emit AirlineWithDrawnAmount(flight_number, flight_date, total_withdrawn_amount);
    }

    /*  Actor - Customer
     *  @notice Customer can claim refund of the ticket
     *  
     *  @dev BusinessRule-1 - Check cofirmation id is valid
     *  @dev BusinessRule-2 - Check confirmation id belongs to the same customer
     *  @dev BusinessRule-3 - Check if ticket already claimed
     *  @dev BusinessRule-4 - Can claim refund, 24 after the revised departure time
     *  @dev BusinessRule-5 - If flight is cancelled by airline than customer should get a full refund
     *  @dev BusinessRule-6 - If flight is delay than customer should get refund minus delay penalty as per delay penality slot defined by AAI
     *  @dev BusinessRule-7 - If flight is landed but delay in arrival time more than 30 mins then would be treated as cancel (SET BY US)
     *  @dev BusinessRule-8 - If status is not updated by airline within 24 hours of departure time then would be treated as full return to customer
     *
     *  @dev ForTesting - For testing setting current_time to Wednesday, 15 February 2023 09:30:20
     *
     *  @param confirmation_id Ticket confirmation id
     *
     *  @return TicketClaimRefund event with refund and penalty details
     */
    function ClaimRefund(uint32 confirmation_id) public payable isCustomer{
        Ticket memory _ticket = Tickets[confirmation_id];
        require(_ticket.confirmation_id != uint32(0), "Confirmation id not found");
        require(_ticket.customer == msg.sender, "Ticket doesn't belong to you");
        require(_ticket.status != TicketStatus.CLAIMED , "Ticket already claimed");
        uint flight_seat_id = _ticket.flight_seat_id;
        uint flight_id = FlightSeats[flight_seat_id].flight_id;
        uint flight_route_id = Flights[flight_id].flight_route_id;
        //uint current_time = block.timestamp;
        uint current_timestamp = 1676453420; // Wednesday, 15 February 2023 09:30:20
        uint revised_departure_timestamp = Flights[flight_id].revised_departure_timestamp;
        // checking claim refunct 24 hours after revised departure time
        require((revised_departure_timestamp + 24 hours) < current_timestamp, "Claim Refund, 24 hours after revised departure time");
        if(_ticket.status == TicketStatus.CANCELLED_BY_AIRLINE){
            Tickets[confirmation_id].refund = _ticket.seat_price;
            payable(_ticket.customer).transfer(_ticket.seat_price);

        }
        else if(_ticket.status == TicketStatus.DELAYED || _ticket.status == TicketStatus.COMPLETED){
            uint delay_penalty_percentage=1;
            uint arrival_timestamp = Flights[flight_id].arrival_timestamp;
            uint actual_arrival_timestamp = Flights[flight_id].actual_arrival_timestamp;
            if(actual_arrival_timestamp <= (arrival_timestamp + 24 hours))
                delay_penalty_percentage = delay_penalty_slots.delay_more_than_24hours;
            else if(actual_arrival_timestamp <= (arrival_timestamp + 16 hours))
                delay_penalty_percentage = delay_penalty_slots.delay_more_than_16hours;
            else if(actual_arrival_timestamp <= (arrival_timestamp + 8 hours))
                delay_penalty_percentage = delay_penalty_slots.delay_more_than_8hours;
            else if(actual_arrival_timestamp <= (arrival_timestamp + 4 hours))
                delay_penalty_percentage = delay_penalty_slots.delay_more_than_4hours;
            else if(actual_arrival_timestamp <= (arrival_timestamp + 2 hours))
                delay_penalty_percentage = delay_penalty_slots.delay_more_than_2hours;
            else if(actual_arrival_timestamp <= (arrival_timestamp + 30 minutes))
                delay_penalty_percentage = FlightRoutes[flight_route_id].delay_penalty_percentage; 
            //uint delay_penalty_percentage = FlightRoutes[flight_route_id].delay_penalty_percentage;
            address airline_address = Airlines[FlightRoutes[flight_route_id].airline_id].wallet;
            uint penalty = _ticket.seat_price * delay_penalty_percentage/100;
            uint refund = _ticket.seat_price - penalty;
            Tickets[confirmation_id].refund = refund;
            Tickets[confirmation_id].penalty = penalty;
             payable(_ticket.customer).transfer(refund);
            payable(airline_address).transfer(penalty);
            FlightSeats[flight_seat_id].available_seats++;
        }
        else if(current_timestamp > (revised_departure_timestamp + 24 hours) && Flights[flight_id].status == FlightStatus.SCHEDULED){
            Tickets[confirmation_id].refund = _ticket.seat_price;
            payable(_ticket.customer).transfer(_ticket.seat_price);
            Tickets[confirmation_id].status = TicketStatus.CANCELLED_BY_AIRLINE;
        }
        Tickets[confirmation_id].status = TicketStatus.CLAIMED;
        emit TicketClaimRefund(confirmation_id, _ticket.seat_price,  Tickets[confirmation_id].refund, Tickets[confirmation_id].penalty);
    }
    
    /*  Actor - Airline
     *  @notice Getting airline id of current select wallet
     *
     *  @return airline_id Airline airline id (AirlineCounter)
     */
    function getAirlineID() private view returns (uint){
        return AirlineAddressMap[msg.sender];
    }

    /*  Actor - Customer
     *  @notice Getting customer id of current select wallet
     *
     *  @return customer_id Airline customer id (CustomerCounter)
     */
    function getCustomerID() private view returns (uint){
        return CustomerAddressMap[msg.sender];
    }

    /*  Actor - Airline
     *  @notice Getting flight route id for select wallet for a particular flight number
     *
     *  @param flight_number Flight route flight number
     *
     *  @return flight_route_id FlightRoute flight route id (FlightRouteCounter)
     */
    function getAirlineFlightRouteID(string memory flight_number) private view returns (uint){
        return Airlines[getAirlineID()].FlightRoutes[flight_number];
    }

    /*  Actor - Airline
     *  @notice Getting flight id for select wallet for a particular flight number and flight date
     *
     *  @param flight_number Flight route flight number
     *  @param flight_date Flight  flight date
     *
     *  @return flight_id Flight flight id (FlightCounter)
     */
    function getAirlineFlightID(string memory flight_number, string memory flight_date) private view returns (uint){
        return FlightRoutes[getAirlineFlightRouteID(flight_number)].Flights[flight_date];
    }

    /*  Actor - Airline
     *  @notice Getting flight seat id for select wallet for a particular flight number, flight date and seat category
     *
     *  @param flight_number Flight route flight number
     *  @param flight_date Flight  flight date
     *  @param seat_category Flight seat category
     *
     *  @return flight_seat_id Fligh flight seat id (FlightSeatCounter)
     */
    function getAirlineFlightSeatID(string memory flight_number, string memory flight_date, string memory seat_category) private view returns (uint){
        return Flights[getAirlineFlightID(flight_number, flight_date)].FlightSeats[seat_category];
    }

    /*  Actor - Anyone
     *  @notice Checking for valid seat category
     *
     *  @param seat_category SeatCategory 
     *
     *  @return bool - true if exit or false if doesn't
     */
    function isValidCategory(string memory seat_category) private view returns (bool) {
        return keccak256(bytes(seat_category)) == keccak256(bytes(SeatCategory[0])) || keccak256(bytes(seat_category)) == keccak256(bytes(SeatCategory[1])) || keccak256(bytes(seat_category)) == keccak256(bytes(SeatCategory[2]));
    }

    /*  Actor - Anyone
     *  @notice Solidity receive function to receive ether function with out data
     *
     *  @param msg.sender Sender address 
     *  @param msg.value Send ether 
     *
     *  @return Received event
     */
    receive() external payable {
        emit Received(msg.sender, msg.value);
    }

    /*  Actor - Anyone
     *  @notice Solidity fallback function to receive ether or no function found
     */
    fallback() external payable { 
        
    }

    /*  Actor - Anyone
     *  @notice Getting text of the Ticket status
     *
     *  @param status TicketStatus status
     *
     *  @return status_text 
     */
    function getTicketStatusText(TicketStatus status) private pure returns (string memory status_text){
        if(status == TicketStatus.ISSUED) return "ISSUED";
        if(status == TicketStatus.CLAIMED) return "CLAIMED";
        if(status == TicketStatus.CANCELLED) return "CANCELLED";
        if(status == TicketStatus.CANCELLED_BY_AIRLINE) return "CANCELLED_BY_AIRLINE";
        if(status == TicketStatus.DELAYED) return "DELAYED";
        if(status == TicketStatus.ONTIME) return "ONTIME";
        if(status == TicketStatus.COMPLETED) return "COMPLETED";
    }

    /*  Actor - Anyone
     *  @notice Getting text of the Flight status
     *
     *  @param status FlightStatus status
     *
     *  @return status_text 
     */
    function getFlightStatusText(FlightStatus status) private pure returns (string memory status_text){
        if(status == FlightStatus.SCHEDULED) return "SCHEDULED";
        if(status == FlightStatus.ONTIME) return "ONTIME";
        if(status == FlightStatus.DELAYED) return "DELAYED";
        if(status == FlightStatus.CANCELLED) return "CANCELLED";
        if(status == FlightStatus.LANDED) return "LANDED";
    }
}