//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

import "./Flight.sol";

contract Airline{

    string code; // '6E'
    string name; // 'Indigo'
    address wallet; // airline address
    string[] FlightIndex; // stores the flight number of that airline, 6E2716
    mapping(string => Flight) Flights;

    event AirlineCreated(string code, string name);

    constructor(string memory _code, string memory _name, address _wallet){
        code = _code;
        name = _name;
        wallet = _wallet;
        emit AirlineCreated(code, name);
    }

    function getWallet() public view returns (address){
        return wallet;
    }

    function getCode() public view returns (string memory){
        return code;
    }

    function addFlight(string memory _number, string memory _airline_code, string memory _departure_city, string memory _arrival_city, uint _departure_timestamp, uint _arrival_timestamp, uint8 _cancel_penality_percentage) public returns(string memory){
        require(address(Flights[_number]) == address(0), "Flights is already Added");
        Flights[_number] = new Flight(_number, _airline_code, _departure_city, _arrival_city, _departure_timestamp, _arrival_timestamp, _cancel_penality_percentage);
        FlightIndex.push(_number);
        return (_number);
    }

    function addFlightDate(string memory _number, string memory _flight_date) public returns(string memory){
        require(address(Flights[_number]) != address(0), "Flights is not Found");
        Flights[_number].addFlightDateWise(_flight_date);
        return string.concat(_number,"-",_flight_date);
    }

    function addFlightDateSeats(string memory _number, string memory _flight_date, string memory _category, uint16 _total_seats, uint _seat_price) public{
        require(address(Flights[_number]) != address(0), "Flights is not Found");
        Flights[_number].addFlightDateWiseSeatCategory(_flight_date, _category, _total_seats, _seat_price);
    }

}