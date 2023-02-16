//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

contract Ticket {}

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

    mapping(string => Airline) Airlines;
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

    modifier isAirline(string memory code) {
        require(
            Airlines[code].wallet == msg.sender,
            "Only Register Airline can perform this task"
        );
        _;
    }

    modifier isAAIorAirline(string memory code) {
        require(
            owner == msg.sender || Airlines[code].wallet == msg.sender,
            "Only AAI or Register Airline can perform this task"
        );
        _;
    }

    modifier isAAIorCustomer() {
        require(
            owner == msg.sender ||
                Customers[payable(msg.sender)].wallet == payable(msg.sender),
            "Only AAI or Register Customer can perform this task"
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
            "2023-02-14T02:00:00+00:00",
            "2023-02-14T04:15:00+00:00",
            0,
            135,
            180,
            2
        );
        addFlight(
            "AI678",
            "6E",
            "2023-02-14",
            "DEL",
            "BOM",
            "2023-02-14T09:00:00+00:00",
            "2023-02-14T11:20:00+00:00",
            0,
            140,
            180,
            2
        );
        addFlight(
            "UK995",
            "6E",
            "2023-02-14",
            "DEL",
            "BOM",
            "2023-02-14T10:20:00+00:00",
            "2023-02-14T12:35:00+00:00",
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
        Airlines[code] = Airline({code: code, name: name, wallet: wallet});
        emit AirlineRegistered(code, name);
    }

    function getAirline(
        string memory code
    ) public view isAAIorAirline(code) returns (Airline memory) {
        return Airlines[code];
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

    function getCustomer(
        address payable wallet
    ) public view isAAIorCustomer returns (Customer memory) {
        return Customers[wallet];
    }

    function getCustomer() public view returns (Customer memory) {
        return Customers[payable(msg.sender)];
    }

    function addFlight(
        string memory number,
        string memory arline_code,
        string memory flight_date,
        string memory departure_city,
        string memory arrival_city,
        string memory departure_time,
        string memory arrival_time,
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
        Flights[number] = Flight({
            number: number,
            arline_code: arline_code,
            flight_date: flight_date,
            departure_city: departure_city,
            arrival_city: arrival_city,
            departure_time: departure_time,
            arrival_time: arrival_time,
            delay_in_mins: delay_in_mins,
            duration_in_mins: duration_in_mins,
            total_seats: total_seats,
            seat_price_in_eth: seat_price_in_eth,
            booked_seats: new uint256[](0),
            status: FlightStatus.SCHEDULED
        });
        emit FlightAdded(number, flight_date, departure_city, arrival_city);
    }

    function getBookedSeats(
        string memory flight_number
    ) public view returns (uint256) {
        return Flights[flight_number].booked_seats.length;
    }

    function getAvailableSeats(
        string memory flight_number
    ) public view returns (uint256) {
        return
            Flights[flight_number].total_seats -
            Flights[flight_number].booked_seats.length;
    }
}
