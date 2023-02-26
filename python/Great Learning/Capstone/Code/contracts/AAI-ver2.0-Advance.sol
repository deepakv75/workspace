//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

// Importing utility contracts

contract AAIAdvance{
    
    //AAI address 
    address owner;
    event Received(address sender, uint value);

    // Airline Data Structures
    uint AirlineCounter=0;
    struct Airline {
        string code; // '6E'
        string name; // 'Indigo'
        address wallet; // airline address
        mapping(string => uint) FlightRoutes;
    }
    mapping(string => uint) AirlineCodeMap; // ['6E'] => AirlineCounter
    mapping(address => uint) AirlineAddressMap; // [address] => AirlineCounter
    mapping(uint => Airline)  Airlines; //AirlineCounter => Airline
    event AirlineRegistered(uint airline_id, string code, string name); // emit when new Airline Register

     // Customer Data Structures
    uint CustomerCounter=0;
    struct Customer {
        string name; // 'Deepak Verma'
        string email; // 'deepakv75@gmail.com'
        address wallet; // stores the address of the customer
        uint32[] tickets; // stores all the tickets of the customer
    }
    mapping(string => uint) CustomerEmailMap; // ['deepakv75@gmail.com'] => CustomerCounter
    mapping(address => uint)  CustomerAddressMap; // [address] => CustomerCounter
    mapping(uint => Customer)  Customers; //CustomerCounter => Customer
    event CustomerRegistered(uint customer_id,string name, string email); // emit when Customer Register

    // Flight Data Structures
    enum FlightStatus {SCHEDULED, ONTIME, DELAYED, CANCELLED, LANDED}
    string[3] SeatCategory = ["ECONOMY", "BUSINESS", "FIRST_CLASS"];
    
    uint FlightRouteCounter=0;
    struct FlightRoute {
            uint airline_id;
            string number; // '6E2716'
            string departure_city; // 'DEL'
            string arrival_city; // 'BOM'
            string departure_time; // '2023-02-14 02:00:00'
            string arrival_time; // '2023-02-14 04:15:00'
            uint8 cancel_penalty_percentage; // cancellation percentage for cnaclling the ticket
            uint8 delay_penalty_percentage; // deplay penalty percentage in case of claim refund when delay
            mapping(string => uint) Flights; //date => int
        }    
    mapping(uint => FlightRoute)  FlightRoutes;
    event FlightRouteAdded(uint flight_route_id, string number, string airline_code, string departure_city, string arrival_city); // emit when Flight Added

    uint FlightCounter=0;
    struct Flight {
        uint flight_route_id;
        string flight_date;
        uint16 total_seats;
        uint16 delay_in_mins;
         uint256 departure_timestamp; // 1676340000 (timestamp) to be calculated and passed from frontend
        uint256 arrival_timestamp; // 1676348100 (timestamp) to be calculated and passed from frontend
        uint256 revised_departure_timestamp; // add in case of delay (departure_timestamo + delay_in_mins
        uint256 actual_arrival_timestamp; // add in case of delay (arrival_timestamp + delay_in_mins
        uint256 duration_in_mins; // 135
        FlightStatus status;
        uint32[] tickets;
        mapping(string => uint) FlightSeats; // economy => int
        bool withdrawn_by_airline;
    }
    mapping(uint => Flight)  Flights;
    event FlightAdded(uint flight_id, string number, string airline_code, string date); // emit when Flight Added Date Wise
    event FlightUpdated(uint flight_id, string number, string airline_code, string date, string status, uint change_in_mins);
    
    uint FlightSeatCounter=0;
    struct FlightSeat {
        uint flight_id;
        string seat_category;
        uint16 total_seats;
        uint16 available_seats;
        uint seat_price;
    }
    mapping(uint => FlightSeat)  FlightSeats;
    event AirlineWithDrawnAmount(string flight_number, string flight_date, uint total_withdrawn_amount);
    
    //For faster Search
    string[] FlightRouteIndex;
    //['6E2176'] => uint;
    mapping(string => uint) FlightRouteArray;
    //['6E2176'] => '2023-02-14' => 'ECONOMY' => unit
    mapping(string => mapping(string => mapping(string => uint))) FlightSeatArray;
    event FlightSeatsAdded(uint flight_seat_id, string flight_number, string flight_date, string seat_category, uint16 total_seats, uint price); // emit when Flight Seats Added
    event FlightUpdatedStatus(string flight_number, string flight_date, FlightStatus  status, uint16 time_in_mins);
    
    // Advance Features
    // Multiple Cancellation and Delay Slots (in %)
    struct CancellationPenaltySlots{
        uint8 cancel_before_2hours;
        uint8 cancel_before_4hours;
        uint8 cancel_before_8hours;
        uint8 cancel_before_16hours;
        uint8 cancel_before_24hours;
    }

    CancellationPenaltySlots cancellation_penalty_slots;
    event CancellationPenaltySlotsAdded(uint8 hours2, uint8 hours4, uint8 hours8, uint8 hours16, uint8 hours24);

    struct DelayPenaltySlots{
        uint8 delay_more_than_2hours;
        uint8 delay_more_than_4hours;
        uint8 delay_more_than_8hours;
        uint8 delay_more_than_16hours;
        uint8 delay_more_than_24hours;
    }
    
    DelayPenaltySlots delay_penalty_slots;
    event DelayPenaltySlotsAdded(uint8 hours2, uint8 hours4, uint8 hours8, uint8 hours16, uint8 hours24);
    
    
    // Ticket  Data Attributes
    enum TicketStatus {ISSUED, CLAIMED, CANCELLED, CANCELLED_BY_AIRLINE, DELAYED, ONTIME, COMPLETED}

    struct Ticket {
        uint32 confirmation_id; // unqiue confirmation id based on current time + customer_address + counter
        address customer; // customer address who owns the ticket
        uint flight_seat_id; // flight number that ticket issued for
        uint seat_price; // price for the tickes in wei
        uint refund; // refunded to customer
        uint penalty; // penalty paid to airline in case of airline
        TicketStatus status; // status of the ticket
    }
    mapping(uint32 => Ticket)  Tickets; //stores the confimation id wise mapping for all the Tickets
    event TicketIssued(uint32 confirmation_id, string flight_number, string flight_date, string seat_category, string departure_time, string arrival_time, uint price); // emit when Ticket Issued
    event TicketCancelled(uint32 confirmation_id, uint seat_price, uint refund_to_customer, uint penalty_to_airline);
    event TicketClaimRefund(uint32 confirmation_id, uint seat_price, uint refund_to_customer, uint penalty_to_airline);
    constructor() {
        owner = msg.sender;
        AddCancellationPenaltySlot(10, 20, 30, 40, 50); // adding cancellation slotts percentage
        AddDeplayPenaltySlot(20, 30, 40, 50, 100); // adding deplay slots percentage
    }

    // Checking AAI
    modifier isAAI(){
        require(owner == msg.sender, "AAI can perform this task");
        _;
    }
    // Checking for Airline Account
    modifier isAirline() {
        require(Airlines[getAirlineID()].wallet == msg.sender, "Register Airline can perform this task");
        _;
    }
    // Checking for Customer Account
    modifier isCustomer() {
        require(Customers[getCustomerID()].wallet == msg.sender, "Register Customer can perform this task");
        _;
    }

    // For Registering Airline
    function RegisterAirline(string memory code, string memory name, address wallet) public isAAI{
        require(AirlineCodeMap[code] == uint(0) && getAirlineID() == uint(0), "Airline Already Registered");
        AirlineCounter++;
        Airlines[AirlineCounter].code = code;
        Airlines[AirlineCounter].name = name;
        Airlines[AirlineCounter].wallet = wallet;
        AirlineAddressMap[wallet]=AirlineCounter;
        AirlineCodeMap[code]=AirlineCounter;
        emit AirlineRegistered(AirlineCounter, code, name);
    }

    // For Registering Airline
    function RegisterCustomer(string memory name, string memory email) public {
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

    // Add FlightRoutes
    // For Adding Flight
    function AddFlightRoute(string memory flight_number, string memory departure_city, string memory arrival_city, string memory departure_time, string memory arrival_time, uint8 cancel_penalty_percentage, uint8 delay_penalty_percentage) public isAirline {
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

    // For Adding Flight Date
    function AddFlight(string memory flight_number, string memory flight_date, uint256 departure_timestamp, uint256 arrival_timestamp) public isAirline {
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

     // For Adding Flight Datewise Seat Category
    function AddFlightSeats(string memory flight_number, string memory flight_date, string memory seat_category, uint16 total_seats, uint seat_price) public isAirline {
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
    
    function AddCancellationPenaltySlot(uint8 hours2, uint8 hours4, uint8 hours8, uint8 hours16, uint8 hours24) public isAAI{
        cancellation_penalty_slots = CancellationPenaltySlots(hours2, hours4, hours8, hours16, hours24);
        emit CancellationPenaltySlotsAdded(hours2, hours4, hours8, hours16, hours24);
    }

    function AddDeplayPenaltySlot(uint8 hours2, uint8 hours4, uint8 hours8, uint8 hours16, uint8 hours24) public isAAI{
        delay_penalty_slots = DelayPenaltySlots(hours2, hours4, hours8, hours16, hours24);
        emit DelayPenaltySlotsAdded(hours2, hours4, hours8, hours16, hours24);
    }

    // Get All FlightRoutes
    function GetAllFlightRoutes() public view returns (string[] memory){
        return FlightRouteIndex;
    }

    // Get Flight Details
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

    // Check Availablity on a particular flight number, date and seat category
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

    // BuyTicket
    function BuyTicket(string memory flight_number, string memory flight_date,  string memory seat_category, uint32 no_of_seats) public payable isCustomer{
        //Check Flight 
        uint flight_seat_id = FlightSeatArray[flight_number][flight_date][seat_category];
        require(flight_seat_id != uint(0), "Flight Seats Not Found");
        uint flight_id =  FlightSeats[flight_seat_id].flight_id;
        uint flight_route_id = Flights[flight_id].flight_route_id;

        // Checking flight departure time should be greator then current time
        //uint current_time = block.timestamp;
        uint current_time = 1676160000; // 2023-02-12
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
        //return the extra ether send
        if(msg.value > total_price)
        {
            uint extra_price=msg.value - total_price;
            payable(msg.sender).transfer(extra_price);
        }

    }

    function GetAllTickets() public view returns (uint32[] memory){
        return Customers[getCustomerID()].tickets;
    }

    // Get Ticket Details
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

    function CancelTicket(uint32 confirmation_id) public payable isCustomer{
        Ticket memory _ticket = Tickets[confirmation_id];
        require(_ticket.confirmation_id != uint32(0), "Confirmation id not found");
        require(_ticket.customer == msg.sender, "Ticket doesn't belong to you");
        require(_ticket.status == TicketStatus.ISSUED || _ticket.status == TicketStatus.ONTIME || _ticket.status == TicketStatus.DELAYED, "Ticket can not be canncelled");
        uint flight_seat_id = _ticket.flight_seat_id;
        uint flight_id = FlightSeats[flight_seat_id].flight_id;
        uint flight_route_id = Flights[flight_id].flight_route_id;
        //uint current_time = block.timestamp;
        uint current_timestamp = 1676334937; // Tuesday, 14 February 2023 00:35:37 
        //uint current_timestamp = 1676419961; // Wednesday, 15 February 2023 00:12:41 more then 24 hrs
        uint revised_departure_timestamp = Flights[flight_id].revised_departure_timestamp;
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

    //Update Flight Status by Airline
    function UpdateFlightStatus(string memory flight_number, string memory flight_date, FlightStatus status, uint16 time_in_mins) public isAirline{
        uint airline_id = getAirlineID();
        uint flight_route_id = getAirlineFlightRouteID(flight_number);
        require(flight_route_id != uint(0),"Flight Route not Found");
        uint flight_id = getAirlineFlightID(flight_number, flight_date);
        require(flight_id != uint(0), "Flight not found");
        //uint current_time = block.timestamp;
        uint current_timestamp = 1676367020; // Wednesday, 15 February 2023 09:30:20
        uint departure_timestamp = Flights[flight_id].departure_timestamp;
        require(current_timestamp > departure_timestamp  && current_timestamp < (departure_timestamp + 24 hours), "Flight can be updated with in 24 hours of departure time");
        FlightStatus current_status = Flights[flight_id].status;
        require(current_status == FlightStatus.SCHEDULED || current_status == FlightStatus.ONTIME || current_status == FlightStatus.DELAYED, "Flight status already updated");
        if(status != FlightStatus.SCHEDULED){
            Flights[flight_id].status = status;
            if(status == FlightStatus.DELAYED || status == FlightStatus.LANDED){
                 if(status != FlightStatus.LANDED){
                    uint revised_departure_timestamp = Flights[flight_id].departure_timestamp + (uint(time_in_mins) * 60);
                    Flights[flight_id].revised_departure_timestamp = revised_departure_timestamp;
                }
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
            emit FlightUpdatedStatus(flight_number, flight_date, Flights[flight_id].status, time_in_mins);
        } 
        string memory status_text = getFlightStatusText(status);
        emit FlightUpdated(flight_id, flight_number, Airlines[airline_id].code, flight_date, status_text, time_in_mins);
        //FlightStatus {SCHEDULED, ONTIME, DELAYED, CANCELLED, LANDED}
        // TicketStatus {ISSUED, CLAIMED, CANCELLED, CANCELLED_BY_AIRLINE, DELAYED, ONTIME, COMPLETED}
    }

    // Withdraw amount for the Airline
    function WithDrawAmount(string memory flight_number, string memory flight_date) public payable isAirline {
        uint airline_id = getAirlineID();
        uint flight_id = getAirlineFlightID(flight_number, flight_date);
        require(flight_id != uint(0), "Flight not found");
        require(Flights[flight_id].withdrawn_by_airline == false, "Amout Already Withdrawn");
        //uint current_time = block.timestamp;
        // putting 48 hours check. Airline can withdraw money after 48 hours of the flight acutal_arrival_timestamp
        require(Flights[flight_id].status == FlightStatus.LANDED, "Flight yet not complete");
        uint current_timestamp = 1676902280; //Monday, 20 February 2023 14:11:20
        uint total_withdrawn_amount=0;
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

    function ClaimRefund(uint32 confirmation_id) public payable isCustomer{
        Ticket memory _ticket = Tickets[confirmation_id];
        require(_ticket.confirmation_id != uint32(0), "Confirmation id not found");
        require(_ticket.customer == msg.sender, "Ticket doesn't belong to you");
        require(_ticket.status != TicketStatus.CLAIMED , "Ticket already claimed");
        uint flight_seat_id = _ticket.flight_seat_id;
        uint flight_id = FlightSeats[flight_seat_id].flight_id;
        uint flight_route_id = Flights[flight_id].flight_route_id;
        //uint current_time = block.timestamp;
        uint current_timestamp = 1676453420; // 15 February 2023 09:30:20
        uint revised_departure_timestamp = Flights[flight_id].revised_departure_timestamp;
        require((revised_departure_timestamp + 24 hours) < current_timestamp, "Claim Refund 24 hours after revised departure time");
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
    
    function getAirlineID() private view returns (uint){
        return AirlineAddressMap[msg.sender];
    }

    function getCustomerID() private view returns (uint){
        return CustomerAddressMap[msg.sender];
    }

    function getAirlineFlightRouteID(string memory flight_number) private view returns (uint){
        return Airlines[getAirlineID()].FlightRoutes[flight_number];
    }

     function getAirlineFlightID(string memory flight_number, string memory flight_date) private view returns (uint){
        return FlightRoutes[getAirlineFlightRouteID(flight_number)].Flights[flight_date];
    }

    function getAirlineFlightSeatID(string memory flight_number, string memory flight_date, string memory seat_category) private view returns (uint){
        return Flights[getAirlineFlightID(flight_number, flight_date)].FlightSeats[seat_category];
    }

    function isValidCategory(string memory seat_category) private view returns (bool) {
        return keccak256(bytes(seat_category)) == keccak256(bytes(SeatCategory[0])) || keccak256(bytes(seat_category)) == keccak256(bytes(SeatCategory[1])) || keccak256(bytes(seat_category)) == keccak256(bytes(SeatCategory[2]));
    }

    receive() external payable {
        emit Received(msg.sender, msg.value);
    }
    
    fallback() external payable { 
        
    }

    function getTicketStatusText(TicketStatus status) private pure returns (string memory status_text){
        if(status == TicketStatus.ISSUED) return "ISSUED";
        if(status == TicketStatus.CLAIMED) return "CLAIMED";
        if(status == TicketStatus.CANCELLED) return "CANCELLED";
        if(status == TicketStatus.CANCELLED_BY_AIRLINE) return "CANCELLED_BY_AIRLINE";
        if(status == TicketStatus.DELAYED) return "DELAYED";
        if(status == TicketStatus.ONTIME) return "ONTIME";
        if(status == TicketStatus.COMPLETED) return "COMPLETED";
    }

    function getFlightStatusText(FlightStatus status) private pure returns (string memory status_text){
        if(status == FlightStatus.SCHEDULED) return "SCHEDULED";
        if(status == FlightStatus.ONTIME) return "ONTIME";
        if(status == FlightStatus.DELAYED) return "DELAYED";
        if(status == FlightStatus.CANCELLED) return "CANCELLED";
        if(status == FlightStatus.LANDED) return "LANDED";
    }

}