//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

contract AAI{

    uint AirlineCounter=0; //PK
    struct Airline{
        string code;
        string name;
        address wallet;
        uint[] flights; //storing pk of all flights
    }

    mapping(string => uint) public AirlineCodeMap;
    mapping(address => uint) public AirlineAddressMap;
    mapping(uint => Airline) public Airlines; //This is main storage

    uint FlightCounter=0;
    struct Flight{
        string number;
        string departure_city;
        string arrival_city;
        uint airline_id;
        uint[] flight_dates;
    }

    uint FlightDateCounter=0;
    struct FlightDate{
        string date;
        uint8 status;
        uint flight_id;
        uint[] flight_date_seats;
    }
    
    struct FlightDateSeat {
        string category;
        uint total_seats;
        uint available_seats;
        uint price;
        uint flight_date_id;
    }

    mapping(uint => Flight) public Flights;
    mapping(uint => FlightDate) public FlightDates;
    mapping(uint => FlightDateSeat) public FlightDateSeats;

    function registerAirline(string memory code, string memory name, address wallet) public {
        require(AirlineCodeMap[code] == uint(0), "Airline already exists");
        AirlineCounter++;
        Airlines[AirlineCounter].code = code;
        Airlines[AirlineCounter].name =  name;
        Airlines[AirlineCounter].wallet =  wallet;
        AirlineCodeMap[code] = AirlineCounter;  //'6E' => 1, 'UK' => 2, "AI" => 3
        AirlineAddressMap[wallet] = AirlineCounter; //'O1' => 1, '02' => 2, '03' => 3

    }

    function registerFlight(string memory number, string memory departure_city, string memory arrival_city) public {
        uint airline_id = AirlineAddressMap[msg.sender];
        FlightCounter++;
        Flights[FlightCounter].number = number;
        Flights[FlightCounter].departure_city = departure_city;
        Flights[FlightCounter].arrival_city = arrival_city;
        Flights[FlightCounter].airline_id = airline_id;
        Airlines[airline_id].flights.push(FlightCounter);

    }

    function getAirline() public view returns(Airline memory){
        uint airline_id = AirlineAddressMap[msg.sender];
        return Airlines[airline_id];

    }

    function getAirlineFlights() public view returns(uint[] memory){
        uint airline_id = AirlineAddressMap[msg.sender];
        return Airlines[airline_id].flights;
    }

    function getFlight(uint flight_id) public view returns(Flight memory){
        return Flights[flight_id];
    }

}