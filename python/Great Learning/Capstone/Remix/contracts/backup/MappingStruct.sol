//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

contract ABC{

    struct Airline{
        string code;
        string name;
        address wallet;
        uint32[] scheduled_flight;
    }

    Airlines[address].scheduled_flight.push(123456)
     Airlines[address].scheduled_flight.push(123457)
     
    //[address] => Airline
    mapping(address => Airline) public Airlines;

    struct Flight{
        uint32 number;
        string name;
        uint32[] booked_tickets;
    }

    struct customer{
        string email;
        uint32[] booked_tickets;
    }

    booked_tickets = new uint32[](0);

    //['6E]] => [12] => Flight
    mapping(string => mapping(uint32 => Flight)) Flights;

    struct Ticket{
        uint32 confirmation_id;
    }
    
    //[123456] = > Ticket
    mapping(uint32 => Ticket) Tickets;

   

    constructor(){
        address ar_address = 0xAb8483F64d9C6d1EcF9b849Ae677dD3315835cb2;
        Airlines[ar_address].code = "6E";
        Airlines[ar_address].name = "Indigo";
        Airlines[ar_address].wallet = msg.sender;
    }

    function addFlight() public{
        require(Airlines[msg.sender].wallet == msg.sender, "Not a register airline");
        string memory code = Airlines[msg.sender].code;
        Flights[code][12].number =12;
        Flights[code][12].name ="ABC";
    }


    



}