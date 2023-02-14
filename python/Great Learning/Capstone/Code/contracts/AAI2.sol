//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

contract Ticket {}

contract AAI {
    // AAI Event and Data Structures
    address payable owner;
    event ContractDeployed(string message);

    //Airline Data Structures

    struct Airline {
        string code;
        string name;
        address payable wallet;
    }

    mapping(address => Airline) Airlines;

    //Flight Data Attributes
    enum FlightStatus {
        SCHEDULED,
        ONTIME,
        DELAYED,
        CANCELED,
        LANDED
    }
    struct Flight {
        string number;
        string flight_date;
        string departure_city;
        string arrival_city;
        string departure_time;
        string arrival_time;
        uint256 delay_in_mins;
        string arline_code;
        uint256 duration_in_mins;
        uint256 total_seats;
        uint256[] booked_seats;
        uint256 seat_price_in_eth;
        FlightStatus status;
    }

    mapping(string => Flight) Flights;

    constructor() {
        owner = payable(msg.sender);
        _addAirlines();
        _addFlights();
        emit ContractDeployed("Contract Deployed Successfully, 3 Airlines and 3 flights of each ariline added");
    }

    modifier isAAI(){
        require(owner==msg.sender, "Only AAI can perform this task");
        _;
    }

    modifier isAirline(){
        require(Airlines[msg.sender].wallet != address(0), "Only Register Airline can perform this task");
        _;
    }

    modifier isAAIorAirline(){
        require(owner==msg.sender || Airlines[msg.sender].wallet != address(0), "Only Register Airline can perform this task");
        _;
    }

    function _addAirlines() private  {
        registerAirline(
            "6E",
            "Indigo",
            payable(0xAb8483F64d9C6d1EcF9b849Ae677dD3315835cb2)
        );
        registerAirline(
            "UK",
            "Vistara",
            payable(0x4B20993Bc481177ec7E8f571ceCaE8A9e22C02db)
        );
        registerAirline(
            "AI",
            "Air India",
            payable(0x78731D3Ca6b7E34aC0F824c42a7cC18A495cabaB)
        );
    }

    function _addFlights() private {
        addFlight("6E2716", "2023-02-14", "DEL", "BOM", "2023-02-14T02:00:00+00:00", "2023-02-14T04:15:00+00:00", 0, 135, 180, 2, FlightStatus.ONTIME);
        addFlight("6E2717", "2023-02-14", "DEL", "BOM", "2023-02-14T02:00:00+00:00", "2023-02-14T04:15:00+00:00", 0, 135, 180, 2, FlightStatus.ONTIME);
        addFlight("6E2718", "2023-02-14", "DEL", "BOM", "2023-02-14T02:00:00+00:00", "2023-02-14T04:15:00+00:00", 0, 135, 180, 2, FlightStatus.ONTIME);
    }

    function registerAirline(
        string memory code,
        string memory name,
        address payable wallet
    ) public isAAI{
        Airlines[wallet] = Airline({
            code: code,
            name: name,
            wallet: wallet
        });
    }

    function addFlight(
        string memory number,
        string memory flight_date,
        string memory departure_city,
        string memory arrival_city,
        string memory departure_time,
        string memory arrival_time,
        uint256 delay_in_mins,
        uint256 duration_in_mins,
        uint256 total_seats,
        uint256 seat_price_in_eth,
        FlightStatus status
    ) public isAAIorAirline{
        require( keccak256(abi.encodePacked(Flights[number].flight_date)) != keccak256(abi.encodePacked(flight_date)), "Flight Already Added");
        Flights[number] = Flight({
            number: number,
            flight_date : flight_date,
            departure_city: departure_city,
            arrival_city: arrival_city,
            departure_time: departure_time,
            arrival_time: arrival_time,
            delay_in_mins: delay_in_mins,
            arline_code: Airlines[msg.sender].code, //this will find the code from the airline address
            duration_in_mins: duration_in_mins,
            total_seats: total_seats,
            seat_price_in_eth: seat_price_in_eth,
            booked_seats: new uint256[](0),
            status: status
        });

    }

    function getBookedSeats(string memory flight_number) public view returns (uint){
        return  Flights[flight_number].booked_seats.length;
    }
}
