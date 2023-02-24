//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

/*
Changes to be implemented after ver1.o

1. Create Seat Category
2. Create Penalty Slabs
3. Create Colloboration Model

*/

import "https://github.com/bokkypoobah/BokkyPooBahsDateTimeLibrary/blob/master/contracts/BokkyPooBahsDateTimeLibrary.sol";
import "@openzeppelin/contracts/utils/Strings.sol";

contract AAI {
    // AAI Event and Data Structures
    address payable owner;
    event ContractDeployed(string message);

    // Airline Event and Data Structures
    struct Airline {
        string code;
        string name;
        address payable wallet;
    }

    mapping(address => Airline) Airlines;
    mapping(string => string[]) AirlineFlights;
    event AirlineRegistered(string code, string name);

    // Customer Event and Data Structures
    struct Customer {
        string name;
        string email;
        address payable wallet;
    }

    mapping(address => Customer) Customers;
    event CustomerRegistered(string name, string email);

    // Flight Event and Data Attributes
    enum FlightStatus {
        SCHEDULED,
        ONTIME,
        DELAYED,
        CANCELED,
        LANDED
    }
    struct Flight {
        string number;
        string arline_code;
        string flight_date;
        string departure_city;
        string arrival_city;
        string departure_time;
        string arrival_time;
        uint256 departure_timestamp;
        uint256 arrival_timestamp;
        uint256 delay_in_mins;
        uint256 duration_in_mins;
        uint256 total_seats;
        uint256[] booked_seats;
        uint256 seat_price_in_eth;
        FlightStatus status;
    }

    mapping(string => Flight) Flights;
    event FlightAdded(
        string number,
        string date,
        string departure_city,
        string arrival_city
    );

    // Ticket Event and Data Attributes

    enum TicketStatus {
        ISSUED,
        CLAIMED,
        CANCELLED,
        CANCELLED_BY_AIRLINE,
        DELAYED,
        ONTIME,
        COMPLETED
    }

    struct Ticket {
        uint32 confirmation_id;
        address payable customer;
        string flight_number;
        uint256 price;
        TicketStatus status;
    }

    mapping(uint32 => Ticket) Tickets;
    event TicketBookingConfirm(uint32 confirmation_id, string flight_number, string departure_time, string arrival_time, uint price);

    // Constructor adding 3 airlienes and
    constructor(address[] memory airlines, address[] memory customers) {
        owner = payable(msg.sender);
        _addAirlines(airlines);
        _addACustomers(customers);
        _addFlights();
        emit ContractDeployed(
            "Contract Deployed Successfully, 3 Airlines and 3 flights of each ariline added"
        );
    }

    modifier isAAI() {
        require(owner == msg.sender, "Only AAI can perform this task");
        _;
    }

    modifier isAirline() {
        require(
            Airlines[msg.sender].wallet == msg.sender,
            "Only Register Airline can perform this task"
        );
        _;
    }

    modifier isAAIorAirline(string memory arline_code) {
        require(
            owner == msg.sender ||
                (Airlines[msg.sender].wallet == msg.sender &&
                    keccak256(abi.encodePacked(Airlines[msg.sender].code)) ==
                    keccak256(abi.encodePacked(arline_code))),
            "Only AAI or Register Airline can perform this task"
        );
        _;
    }

    modifier isCustomer() {
        require(
            Customers[msg.sender].wallet == msg.sender,
            "Only Register Customer can perform this task"
        );
        _;
    }

    function _addAirlines(address[] memory airlines) private {
        registerAirline("6E", "Indigo", payable(airlines[0]));
        registerAirline("UK", "Vistara", payable(airlines[1]));
        registerAirline("AI", "Air India", payable(airlines[2]));
    }

    function _addACustomers(address[] memory customers) private {
        registerCustomer(
            "Deepak Verma",
            "deepakv75@gmail.com",
            payable(customers[0])
        );
        registerCustomer(
            "Alena Agarwal",
            "alena.ventures@gmail.com",
            payable(customers[1])
        );
        registerCustomer(
            "Rahul Verma",
            "mrrahulverma@gmail.com",
            payable(customers[2])
        );
        registerCustomer(
            "Rajni Shukla",
            "rajni.shukla4714@gmail.com",
            payable(customers[3])
        );
    }

    function _addFlights() private {
        addFlight(
            "6E2716",
            "6E",
            "2023-02-14",
            "DEL",
            "BOM",
            1676340000,
            1676348100,
            0,
            135,
            180,
            2
        );
        addFlight(
            "AI678",
            "AI",
            "2023-02-14",
            "DEL",
            "BOM",
            1676365200,
            1676373600,
            0,
            140,
            180,
            2
        );
        addFlight(
            "UK995",
            "UK",
            "2023-02-14",
            "DEL",
            "BOM",
            1676370000,
            1676378100,
            0,
            135,
            180,
            2
        );
    }

    function registerAirline(
        string memory code,
        string memory name,
        address payable wallet
    ) public isAAI {
        Airlines[wallet] = Airline({code: code, name: name, wallet: wallet});
        emit AirlineRegistered(code, name);
    }

    function getAirline() public view isAirline returns (Airline memory) {
        return Airlines[msg.sender];
    }

    function registerCustomer(
        string memory name,
        string memory email,
        address payable wallet
    ) public {
        Customers[wallet] = Customer({
            name: name,
            email: email,
            wallet: wallet
        });
        emit CustomerRegistered(name, email);
    }

    function getCustomer() public view isCustomer returns (Customer memory) {
        return Customers[payable(msg.sender)];
    }

    function addFlight(
        string memory number,
        string memory arline_code,
        string memory flight_date,
        string memory departure_city,
        string memory arrival_city,
        uint256 departure_timestamp,
        uint256 arrival_timestamp,
        uint256 delay_in_mins,
        uint256 duration_in_mins,
        uint256 total_seats,
        uint256 seat_price_in_eth
    ) public isAAIorAirline(arline_code) {
        require(
            keccak256(abi.encodePacked(Flights[number].flight_date)) !=
                keccak256(abi.encodePacked(flight_date)),
            "Flight Already Added"
        );

        string memory departure_time = getDateTime(departure_timestamp);
        string memory arrival_time = getDateTime(arrival_timestamp);

        Flights[number] = Flight({
            number: number,
            arline_code: arline_code,
            flight_date: flight_date,
            departure_city: departure_city,
            arrival_city: arrival_city,
            departure_time: departure_time,
            arrival_time: arrival_time,
            departure_timestamp: departure_timestamp,
            arrival_timestamp: arrival_timestamp,
            delay_in_mins: delay_in_mins,
            duration_in_mins: duration_in_mins,
            total_seats: total_seats,
            seat_price_in_eth: seat_price_in_eth,
            booked_seats: new uint256[](0),
            status: FlightStatus.SCHEDULED
        });
        AirlineFlights[arline_code].push(number);
        emit FlightAdded(number, flight_date, departure_city, arrival_city);
    }

    function getAirlineFlights()
        public
        view
        isAirline
        returns (string[] memory flights)
    {
        string memory arline_code = Airlines[msg.sender].code;
        flights = AirlineFlights[arline_code];
    }

    function getFlightDetails(string memory number)
        public
        view
        returns (Flight memory)
    {
        return Flights[number];
    }

    function getFlightAvalibityAndPrice(
        string memory flight_number,
        uint8 no_of_seats
    )
        public
        view
        returns (
            bool seat_available,
            uint256 total_seat_available,
            uint256 price
        )
    {
        total_seat_available =
            Flights[flight_number].total_seats -
            Flights[flight_number].booked_seats.length;
        price = Flights[flight_number].seat_price_in_eth * no_of_seats;
        seat_available = false;
        if (total_seat_available >= no_of_seats) {
            seat_available = true;
        }
    }

    function getBookedSeats(string memory flight_number)
        public
        view
        returns (uint256)
    {
        return Flights[flight_number].booked_seats.length;
    }

    function getAvailableSeats(string memory flight_number)
        public
        view
        returns (uint256)
    {
        return
            Flights[flight_number].total_seats -
            Flights[flight_number].booked_seats.length;
    }

    function buyTicket(string memory flight_number, uint8 no_of_seats)
        public
        payable
        isCustomer
    {

        // Checking for seat availabilty 
        uint total_seat_available =Flights[flight_number].total_seats - Flights[flight_number].booked_seats.length;
        require(total_seat_available >= no_of_seats, "Seats are not Avaibale");

        // Checking flight departure time is greator then current time
        // for demo purpose it's been done 12-Feb-2023
        //for current time use bock.timestamp
        uint current_time = block.timestamp;
        //uint current_time = 1676160000; 
        
        require(Flights[flight_number].departure_timestamp > current_time, "Flight departure time is already past then current time, pls select another flight");
        
        // Checking the total ether transfered is equal to price for the ticlet
        uint price = Flights[flight_number].seat_price_in_eth * no_of_seats;
        uint ethers_transfered = msg.value/(10**18);
        require(ethers_transfered >= price, "Total Ether should be equat to price");
        if(ethers_transfered > price)
            price=ethers_transfered - price;

        payable(msg.sender).transfer(price*10**18);

    }



    function getDateTime(uint256 timestamp)
        private
        pure
        returns (string memory datetime)
    {
        uint256 year;
        uint256 month;
        uint256 day;
        uint256 hr;
        uint256 min;
        uint256 sec;
        (year, month, day, hr, min, sec) = BokkyPooBahsDateTimeLibrary
            .timestampToDateTime(timestamp);
        datetime = string.concat(
            Strings.toString(year),
            "-",
            Strings.toString(month),
            "-",
            Strings.toString(day),
            " ",
            Strings.toString(hr),
            ":",
            Strings.toString(min),
            ":",
            Strings.toString(sec)
        );
    }

    function getDate(uint256 timestamp)
        private
        pure
        returns (string memory date)
    {
        uint256 year;
        uint256 month;
        uint256 day;
        (year, month, day) = BokkyPooBahsDateTimeLibrary.timestampToDate(
            timestamp
        );
        date = string.concat(
            Strings.toString(year),
            "-",
            Strings.toString(month),
            "-",
            Strings.toString(day)
        );
    }

    event Received(address, uint);

    receive() external payable {
       emit Received(msg.sender, msg.value);
    }
    
    fallback() external payable { 
        emit Received(msg.sender, msg.value);
    }
}
