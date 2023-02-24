//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

// Importing utility contracts
import "https://github.com/bokkypoobah/BokkyPooBahsDateTimeLibrary/blob/master/contracts/BokkyPooBahsDateTimeLibrary.sol";

contract AAI{
    
    //AAI address 
    address owner;

    // Airline Data Structures
    uint AirlineCounter=0;
    struct Airline {
        string code; // '6E'
        string name; // 'Indigo'
        address wallet; // airline address
        mapping(string => uint) Flights;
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
    mapping(address => uint) CustomerAddressMap; // [address] => CustomerCounter
    mapping(uint => Customer) Customers; //CustomerCounter => Customer
    event CustomerRegistered(uint customer_id,string name, string email); // emit when Customer Register

    // Flight Data Structures
    enum FlightStatus {SCHEDULED, ONTIME, DELAYED, CANCELLED, LANDED}
    string[3] SeatCategory = ["ECONOMY", "BUSINESS", "FIRST_CLASS"];
    
    uint FlightCounter=0;
    struct Flight {
        uint airline_id;
        string number; // '6E2716'
        string departure_city; // 'DEL'
        string arrival_city; // 'BOM'
        string departure_time; // '2023-02-14 02:00:00'
        string arrival_time; // '2023-02-14 04:15:00'
        uint256 departure_timestamp; // 1676340000 (timestamp) to be calculated and passed from frontend
        uint256 arrival_timestamp; // 1676348100 (timestamp) to be calculated and passed from frontend
        uint256 duration_in_mins; // 135
        uint8 cancel_penality_percentage; // cancellation percentage for cnaclling the ticket
        mapping(string => uint) FlightDates; //date => int
    }    
    mapping(uint => Flight) Flights;
    event FlightAdded(uint flight_id, string number, string airline_code, string departure_city, string arrival_city); // emit when Flight Added

    uint FlightDateCounter=0;
    struct FlightDate{
        uint flight_id;
        string flight_date;
        uint16 total_seats;
        uint16 delay_in_mins;
        uint256 revised_departure_timestamp; // add in case of delay (departure_timestamo + delay_in_mins
        uint256 actual_arrival_timestamp; // add in case of delay (arrival_timestamp + delay_in_mins
        FlightStatus status;
        uint32[] tickets;
        mapping(string => uint) FlightSeats; // economy => int
    }
    mapping(uint => FlightDate) FlightDates;
    event FlightDateAdded(uint flight_date_id, string number, string airline_code, string date); // emit when Flight Added Date Wise
    event FlightUpdated(uint flight_date_id, string number, string airline_code, string date, string status, uint change_in_mins);
    
    uint FlightDateSeatCounter=0;
    struct FlightDateSeat{
        uint flight_date_id;
        string seat_category;
        uint16 total_seats;
        uint16 available_seats;
        uint seat_price;
    }
    mapping(uint => FlightDateSeat) FlightDateSeats;
    
    //For faster Search
    string[] FlightArray;
    event FlightDateSeatsAdded(uint flight_date_seat_id, string flight_number, string flight_date, string seat_category, uint16 total_seats, uint price); // emit when Flight Seats Added

    // Ticket  Data Attributes
    enum TicketStatus {ISSUED, CLAIMED, CANCELLED, CANCELLED_BY_AIRLINE, DELAYED, ONTIME, COMPLETED}

     struct Ticket {
        uint32 confirmation_id; // unqiue confirmation id based on current time + customer_address + counter
        address customer; // customer address who owns the ticket
        uint flight_date_seat_id; // flight number that ticket issued for
        uint seat_price; // price for the tickes in wei
        uint refund; // refunded to customer
        TicketStatus status; // status of the ticket
    }
    mapping(uint32 => Ticket) Tickets; //stores the confimation id wise mapping for all the Tickets
    event TicketIssued(uint32 confirmation_id, string flight_number, string seat_category, string departure_time, string arrival_time, uint price); // emit when Ticket Issued
    event TicketCancelled(uint32 confirmation_id, uint seat_price, uint refund_to_customer, uint penality_to_airline);

    constructor() {
        owner = msg.sender;
    }

    // Checking AAI
    modifier isAAI(){
        require(owner == msg.sender, "AAI can perform this task");
        _;
    }
    // Checking for Airline Account
    modifier isAirline() {
        require(Airlines[AirlineAddressMap[msg.sender]].wallet == msg.sender, "Register Airline can perform this task");
        _;
    }
    // Checking for Customer Account
    modifier isCustomer() {
        require(Customers[CustomerAddressMap[msg.sender]].wallet == msg.sender, "Register Customer can perform this task");
        _;
    }

    // For Registering Airline
    function RegisterAirline(string memory code, string memory name, address wallet) public isAAI{
        require(AirlineCodeMap[code] == uint(0), "Airline Already Registered");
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
        require(CustomerEmailMap[email] == uint(0), "Customer Already Registered");
        CustomerCounter++;
        Customers[CustomerCounter].name = name;
        Customers[CustomerCounter].email = email;
        Customers[CustomerCounter].wallet = wallet;
        CustomerAddressMap[wallet]=CustomerCounter;
        CustomerEmailMap[email]=CustomerCounter;
        emit CustomerRegistered(CustomerCounter, name, email);
    }

    // Add Flights
    // For Adding Flight
    function AddFlight(string memory flight_number, string memory departure_city, string memory arrival_city, string memory departure_time, string memory arrival_time, uint256 departure_timestamp, uint256 arrival_timestamp, uint8 cancel_penality_percentage) public isAirline {
        uint airline_id = getAirlineID();
        require(getFlightID(flight_number) == uint(0), "Flight Already Added");
        FlightCounter++;
        Flights[FlightCounter].airline_id = airline_id;
        Flights[FlightCounter].number = flight_number;
        Flights[FlightCounter].departure_city = departure_city;
        Flights[FlightCounter].arrival_city = arrival_city;
        Flights[FlightCounter].departure_time = departure_time;
        Flights[FlightCounter].arrival_time = arrival_time;
        Flights[FlightCounter].departure_timestamp = departure_timestamp;
        Flights[FlightCounter].arrival_timestamp = arrival_timestamp;
        Flights[FlightCounter].duration_in_mins = (arrival_timestamp-departure_timestamp)/60;
        Flights[FlightCounter].cancel_penality_percentage = cancel_penality_percentage;
        FlightArray.push(flight_number);
        Airlines[airline_id].Flights[flight_number]=FlightCounter;
        emit FlightAdded(FlightCounter, flight_number, Airlines[airline_id].code, departure_city, arrival_city);
    }

    // For Adding Flight Date
    function AddFlightDate(string memory flight_number, string memory flight_date) public isAirline {
        uint airline_id = getAirlineID();
        uint flight_id = getFlightID(flight_number);
        require(flight_id != uint(0), "Flight Not Found");
        require(getFlightDateID(flight_number, flight_date) == uint(0), "Flight For That Date Already Added");
        FlightDateCounter++;
        FlightDates[FlightDateCounter].flight_id = flight_id;
        FlightDates[FlightDateCounter].flight_date = flight_date;
        FlightDates[FlightDateCounter].status = FlightStatus.SCHEDULED;
        Flights[flight_id].FlightDates[flight_date]=FlightDateCounter;
        emit FlightDateAdded(FlightDateCounter, flight_number, Airlines[airline_id].code, flight_date);
    }

     // For Adding Flight Datewise Seat Category
    function AddFlightDateSeats(string memory flight_number, string memory flight_date, string memory seat_category, uint16 total_seats, uint seat_price) public isAirline {
        uint flight_id = getFlightID(flight_number);
        require(flight_id != uint(0), "Flight Not Found");
        uint flight_date_id = getFlightDateID(flight_number, flight_date);
        require(Flights[flight_id].FlightDates[flight_date] != uint(0), "Flight Not Found for this Date");
        require(getFlightDateSeatID(flight_number, flight_date, seat_category) == uint(0), "Flight Seat Details Already Added");
        require(isValidCategory(seat_category), "Seat Category not Found");
        FlightDateSeatCounter++;
        FlightDateSeats[FlightDateSeatCounter].flight_date_id = flight_date_id;
        FlightDateSeats[FlightDateSeatCounter].seat_category = seat_category;
        FlightDateSeats[FlightDateSeatCounter].total_seats = total_seats;
        FlightDateSeats[FlightDateSeatCounter].available_seats = total_seats;
        FlightDateSeats[FlightDateSeatCounter].seat_price = seat_price;
        FlightDates[flight_date_id].FlightSeats[seat_category]=FlightDateSeatCounter;
        FlightDates[flight_date_id].total_seats+=total_seats;
        emit FlightDateSeatsAdded(FlightDateSeatCounter, flight_number, flight_date, seat_category, total_seats, seat_price);
    }
    
    function getAirlineID() private view returns (uint){
        return AirlineAddressMap[msg.sender];
    }

    function getCustomerID() private view returns (uint){
        return CustomerAddressMap[msg.sender];
    }

    function getFlightID(string memory flight_numer) private view returns (uint){
        return Airlines[getAirlineID()].Flights[flight_numer];
    }

    function getFlightDateID(string memory flight_number, string memory flight_date) private view returns (uint){
        return Flights[getFlightID(flight_number)].FlightDates[flight_date];
    }

    function getFlightDateSeatID(string memory flight_number, string memory flight_date, string memory seat_category) private view returns (uint){
        return FlightDates[getFlightDateID(flight_number, flight_date)].FlightSeats[seat_category];
    }

    function isValidCategory(string memory seat_category) private view returns (bool) {
        return keccak256(bytes(seat_category)) == keccak256(bytes(SeatCategory[0])) || keccak256(bytes(seat_category)) == keccak256(bytes(SeatCategory[1])) || keccak256(bytes(seat_category)) == keccak256(bytes(SeatCategory[2]));
    }

    // Get All Flights
    function GetAllFlights() public view returns (string[] memory){
        return FlightArray;
    }

    // Check Availablity on a particular flight number, date and seat category
    function GetFlightAvailability(string memory flight_number, string memory flight_date, string memory seat_category, uint16 no_of_seats) public view returns(bool status, uint seat_price, uint total_price){
        uint flight_date_seat_id = FlightDateSeatArray[flight_number][flight_date][seat_category];
        if(FlightDateSeats[flight_date_seat_id].available_seats >= no_of_seats){
            status=true;
            seat_price=FlightDateSeats[flight_date_seat_id].seat_price;
            total_price=no_of_seats*seat_price;
        }
    }

    // BuyTicket
    function BuyTicket(string memory flight_number, string memory flight_date,  string memory seat_category, uint32 no_of_seats) public payable isCustomer{
        //Check Flight 
        uint flight_date_seat_id = getFlightDateSeatID(flight_number, flight_date, seat_category);
        require(flight_date_seat_id != uint(0), "Flight Date Seats Not Found");
        uint flight_date_id =  getFlightDateID(flight_number, flight_date);
        uint flight_id = getFlightID(flight_number);

        // Checking flight departure time should be greator then current time
        //uint current_time = block.timestamp;
        uint current_time = 1676160000; // 2023-02-12
        require(Flights[flight_id].departure_timestamp > current_time, "Flight is of previous date");
        
        // Checking flight is not cancelled or landed
        require(FlightDates[flight_date_id].status != FlightStatus.CANCELLED || FlightDates[flight_date_id].status != FlightStatus.LANDED, "Flight is cancelled or landed");
        
        //Check for Seat Category
        require(keccak256(bytes(seat_category)) == keccak256(bytes(SeatCategory[0])) || keccak256(bytes(seat_category)) == keccak256(bytes(SeatCategory[1])) || keccak256(bytes(seat_category)) == keccak256(bytes(SeatCategory[2])), "Seat Category not Found");
        
        // Checking Flight Availability
        require(FlightDateSeats[flight_date_seat_id].available_seats >= no_of_seats, "Tickets are not available");
        
        uint seat_price = FlightDateSeats[flight_date_seat_id].seat_price;
        uint total_price = no_of_seats * seat_price;
        
        // Checking the total ether transfered is equal to price for the ticlet
        require(msg.value >= total_price, "Total Ether should be equal to price");
        
        uint32 confirmation_id;
        for(uint i=0; i< no_of_seats;i++){
            confirmation_id = uint32(block.timestamp + uint160(msg.sender) + i);
            Tickets[confirmation_id].confirmation_id = confirmation_id;
            Tickets[confirmation_id].customer = msg.sender;
            Tickets[confirmation_id].flight_date_seat_id = flight_date_seat_id;
            Tickets[confirmation_id].seat_price = seat_price;
            if(FlightDates[flight_date_id].status == FlightStatus.SCHEDULED)
                Tickets[confirmation_id].status = TicketStatus.ISSUED;
            else if(FlightDates[flight_date_id].status == FlightStatus.DELAYED)
                Tickets[confirmation_id].status = TicketStatus.DELAYED;
            else if(FlightDates[flight_date_id].status == FlightStatus.ONTIME)
                Tickets[confirmation_id].status = TicketStatus.ONTIME;
            FlightDates[flight_date_id].tickets.push(confirmation_id);
            Customers[getCustomerID()].tickets.push(confirmation_id);   
            FlightDateSeats[flight_date_seat_id].available_seats--;
            emit TicketIssued(confirmation_id, flight_number, seat_category, Flights[flight_id].departure_time, Flights[flight_id].arrival_time, seat_price);
        }
        //return the extra ether send
        if(msg.value > total_price)
        {
            uint extra_price=msg.value - total_price;
            payable(msg.sender).transfer(extra_price);
        }

    }

    // Get Ticket Details
    function GetTicketDetails(uint32 confirmation_id) public isCustomer view returns (uint32 ticket_id, string memory customer_name, string memory flight_number, string memory seat_category, string memory flight_date, string memory departure_city, string memory arrival_city, string memory departure_time, string memory arrival_time, uint seat_price, uint refund, string memory status){
        Ticket memory _ticket = Tickets[confirmation_id];
        require(_ticket.confirmation_id != uint32(0), "Confirmation id not found");
        ticket_id = confirmation_id;
        address customer = _ticket.customer;
        require(customer == msg.sender, "Ticket doesn't belong to you");
        uint customer_id = CustomerAddressMap[customer];
        customer_name = Customers[customer_id].name;
        uint flight_date_seat_id=_ticket.flight_date_seat_id;
        uint flight_date_id = FlightDateSeats[flight_date_seat_id].flight_date_id;
        uint flight_id=FlightDates[flight_date_id].flight_id;
        flight_number = Flights[flight_id].number;
        seat_category = FlightDateSeats[flight_date_seat_id].seat_category;
        flight_date = FlightDates[flight_date_id].flight_date;
        departure_city = Flights[flight_id].departure_city;
        arrival_city = Flights[flight_id].arrival_city;
        departure_time = Flights[flight_id].departure_time;
        arrival_time = Flights[flight_id].arrival_time;
        seat_price = _ticket.seat_price;
        refund = _ticket.refund;
        status = getTicketStatusText(_ticket.status);
    }

    function CancelTicket(uint32 confirmation_id) public payable isCustomer{
        Ticket memory _ticket = Tickets[confirmation_id];
        require(_ticket.confirmation_id != uint32(0), "Confirmation id not found");
        require(_ticket.customer == msg.sender, "Ticket doesn't belong to you");
        require(_ticket.status == TicketStatus.ISSUED || _ticket.status == TicketStatus.ONTIME || _ticket.status == TicketStatus.DELAYED, "Ticket can not be canncelled");
        uint flight_date_seat_id = _ticket.flight_date_seat_id;
        uint flight_date_id = FlightDateSeats[flight_date_seat_id].flight_date_id;
        uint flight_id = FlightDates[flight_date_id].flight_id;
        //uint current_time = block.timestamp;
        uint current_timestamp = 1676334937; // Tuesday, 14 February 2023 00:35:37
        uint departure_timestamp = Flights[flight_id].departure_timestamp;
        require((current_timestamp + 2 hours) < departure_timestamp, "Cancellation passed 2 hours window");
        uint cancel_penality_percentage = Flights[flight_id].cancel_penality_percentage;
        address airline_address = Airlines[Flights[flight_id].airline_id].wallet;
        uint penality = _ticket.seat_price * cancel_penality_percentage/100;
        uint refund = _ticket.seat_price - penality;
        Tickets[confirmation_id].refund = refund;
        Tickets[confirmation_id].status = TicketStatus.CANCELLED;
        payable(_ticket.customer).transfer(refund);
        payable(airline_address).transfer(penality);
        FlightDateSeats[flight_date_seat_id].available_seats++;
        emit TicketCancelled(confirmation_id, _ticket.seat_price, refund, penality);

    }

    //Update Flight Status by Airline
    function UpdateFlightStatus(string memory flight_number, string memory flight_date, FlightStatus status, uint16 time_in_mins) public payable{
        uint airline_id = getAirlineID();
        uint flight_id = getFlightID(flight_number);
        require(flight_id != uint(0),"Flight not Found");
        uint flight_date_id = getFlightDateID(flight_number, flight_date);
        require(flight_date_id != uint(0), "Flight for that Date not found");
        FlightStatus current_status = FlightDates[flight_date_id].status;
        require(current_status == FlightStatus.SCHEDULED || current_status == FlightStatus.ONTIME || current_status == FlightStatus.DELAYED, "Flight status already updated");
        if(status != FlightStatus.SCHEDULED){
            FlightDates[flight_date_id].status = status;
            if(status == FlightStatus.DELAYED || status == FlightStatus.LANDED){
                uint departure_timestamp = Flights[flight_id].departure_timestamp + (uint(time_in_mins) * 60 * 1000);
                uint arrlival_timestamp = Flights[flight_id].arrival_timestamp + (uint(time_in_mins) * 60 * 1000);
                FlightDates[flight_date_id].revised_departure_timestamp = departure_timestamp;
                FlightDates[flight_date_id].actual_arrival_timestamp = arrlival_timestamp;
                FlightDates[flight_date_id].delay_in_mins = time_in_mins;
            }
            for(uint i=0; i< FlightDates[flight_date_id].tickets.length; i++){
                Ticket memory _ticket = Tickets[FlightDates[flight_date_id].tickets[i]];
                if(_ticket.status == TicketStatus.ISSUED || _ticket.status == TicketStatus.DELAYED || _ticket.status == TicketStatus.ONTIME){
                    if(status == FlightStatus.DELAYED){
                        Tickets[FlightDates[flight_date_id].tickets[i]].status = TicketStatus.DELAYED;
                    }
                    else if(status == FlightStatus.CANCELLED){
                        Tickets[FlightDates[flight_date_id].tickets[i]].status = TicketStatus.CANCELLED_BY_AIRLINE;
                        Tickets[FlightDates[flight_date_id].tickets[i]].refund = _ticket.seat_price;
                        payable(_ticket.customer).transfer(_ticket.seat_price);
                    }
                    else if(status == FlightStatus.ONTIME){
                        Tickets[FlightDates[flight_date_id].tickets[i]].status = TicketStatus.ONTIME;
                    }
                    else if(status == FlightStatus.LANDED){
                        Tickets[FlightDates[flight_date_id].tickets[i]].status = TicketStatus.COMPLETED;
                        payable(Airlines[airline_id].wallet).transfer(_ticket.seat_price);
                    }
                }
            }
        } 
        string memory status_text = getFlightStatusText(status);
        emit FlightUpdated(flight_date_id, flight_number, Airlines[airline_id].code, flight_date, status_text, time_in_mins);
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