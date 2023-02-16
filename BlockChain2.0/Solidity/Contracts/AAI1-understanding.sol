//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

contract AAI {

    address payable airline1;
    address payable airline2;
    

    struct Ticket {
        uint number;
        address payable customer;
        address payable airline;
        uint price;
    }

    uint counter=0;
    mapping(uint => Ticket) Tickets;

    constructor() {
        airline1 = payable(0xAb8483F64d9C6d1EcF9b849Ae677dD3315835cb2);
        airline2 = payable(0x4B20993Bc481177ec7E8f571ceCaE8A9e22C02db);
    }

    function buyTicket1() public payable{
        counter+=1;
        Tickets[counter] = Ticket({
            number : counter,
            customer : payable(msg.sender),
            airline : payable(airline1),
            price : msg.value
        });
    }

    function buyTicket2() public payable{
        counter+=1;
        Tickets[counter] = Ticket({
            number : counter,
            customer : payable(msg.sender),
            airline : payable(airline2),
            price : msg.value
        });
    }

    function withDraw() public payable{
        uint amount_to_withdraw;
        for (uint i=1; i<=counter; i++) {
          if(Tickets[i].airline == msg.sender){
              amount_to_withdraw+=Tickets[i].price;
          }  
        }
        payable(msg.sender).transfer(amount_to_withdraw);
    }

    receive() external payable{

    }
   
}