//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

contract Ticket{

        uint number;
        address payable customer;
        address payable airline;
        uint price;

        event amoutRec(uint price);

        constructor(uint number1, address payable customer1, address payable airline1, uint price1) payable{
            number= number1;
            customer = customer1;
            airline = airline1;
            price = price1;
            emit amoutRec(address(this).balance);
        }

        function withDraw() public payable{
            airline.transfer(price);
        }

        function getAirline() public view returns (address airline1){
            return payable(airline);
        }

        receive() external payable{
            emit amoutRec(msg.value);
        }
}

contract AAI {

    address payable airline1;
    address payable airline2;
    
    uint counter=0;
    mapping(uint => Ticket) Tickets;

    constructor() {
        airline1 = payable(0xAb8483F64d9C6d1EcF9b849Ae677dD3315835cb2);
        airline2 = payable(0x4B20993Bc481177ec7E8f571ceCaE8A9e22C02db);
    }

    function buyTicket1() public payable{
        counter+=1;
        Tickets[counter] = new Ticket{value : msg.value}(counter, payable(msg.sender), payable(airline1), msg.value);
    }

    function buyTicket2() public payable{
        counter+=1;
       Tickets[counter] = new Ticket{value : msg.value}(counter, payable(msg.sender), payable(airline2), msg.value);
    }

    function withDraw() public payable{
        for (uint i=1; i<=counter; i++) {
          if(Tickets[i].getAirline() == payable(msg.sender)){
              Tickets[i].withDraw();
          }  
        }
    }

    receive() external payable{

    }
   
}