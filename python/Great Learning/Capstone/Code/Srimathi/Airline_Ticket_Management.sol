////SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.6;
contract Ticket_Booking{
   
    address _AAI;//Aviation autority of India one who deploys the contract
    enum flight_status {SCHEDULED,ONTIME,DELAYED,LANDED,CANCELLED}//
    enum ticket_status {BOOKED,ONTIME,CANCELLED,CLAIMED,DELAYED,CANCELLED_BY_AIRLINE,COMPLETE}//cancelled_by_airline,refunded_ticket,
    uint cancel_penalty_percentage = 20;
    uint delay_penalty_percentage=25;

    struct Customer{
        string name;
        bool isRegistered;
        address customer_Wallet;
        string mail_id;
        string contact_no;    
        uint[] ticket_ids;    
    }
    
    struct Ticket{
        //string customer_name;
        address customer_wallet;
        uint ticket_no;
        uint price;
        string flight_no;
        string seat_type;
        uint no_of_seats;
        ticket_status status_of_ticket;
    }
  
    struct Airline{
        string airline_code;
        string airline_name;
        address airline_wallet;
        bool is_registered;
        //mapping(string=>Flight) Flights;
    }
    mapping(address=>string) Airline_address_code_map ;
    struct Flight{
        address airline_address;
        string flight_no;
        string source;
        string destination;
        uint departuretime;
        uint arrivaltime;
        uint ActualArrivalTime;
        uint ActualDepartureTime;
        string date;
        flight_status status_of_flight;
        uint[] ticket_ids;
        //mapping(string=>mapping(uint=>Seats)) seats;     
    }
    struct Seats{
        string flight_no;
        uint available_seats;
        uint economy_price ;
        uint business_price ;
        uint first_class_price;
    }
    address[] customer_address;
    mapping(address=>Customer) customer; //customer[address_of_customer]
    mapping(uint=>Ticket) ticket;        //ticket[ticket_id]
    mapping(string=>Airline) airlines;   //airlines[airline_code]
    mapping(string=>Flight) flights;     //flight[flight_code]
    mapping(string=>Seats) seats;        //seats[]

    //Modifier only Airline authority of India can register Airlines
    modifier onlyAAI(){
        _AAI = msg.sender;
        require(msg.sender==_AAI,"Only AAI is authourised to register an Airline");
        _;
        }   
    modifier onlyAirline(){
        
        require(airlines[getAirlinecode()].airline_wallet==msg.sender,"Only Airlines can register the flight or the Flight does not belong to the Airline");
        _;
    }
    //Modifier to check only the register customer do Booking
    modifier _onlyRegisteredCustomer(){
        require(customer[msg.sender].isRegistered==true,"Only Registered Customers can book Tickets");
        _;
    }

    function getAirlinecode()private view returns(string memory){
        return Airline_address_code_map[msg.sender];
    }
    event registerAirline(address airline_address,string airline_name,string airline_code);
    event registerFlight(string _flightno,string from,string to,uint departuretime,uint arrivaltime,string _date);
    event buyTicket(address customer_wallet,uint ticket_no,string flight_no,string seat_type,uint no_of_seats,uint price);
    /*----------------------------------------------------------------*/
    //Register the Customer - Customer name,maild_id,contactno,isREgistered
    function registerCustomer(string memory _name,string memory _mailid,string memory _contactno) public {
        require(customer[msg.sender].isRegistered!=true,"Customer is already registered");
        customer[msg.sender].name=_name;
        customer[msg.sender].customer_Wallet=msg.sender;
        customer[msg.sender].mail_id=_mailid;
        customer[msg.sender].isRegistered=true;
        customer[msg.sender].contact_no=_contactno;
        customer_address.push(msg.sender);      
    }
    /*----------------------------------------------------------------
    Airlines registration - airline wallet,airline_code,airline_name,isRegistered
    -----Only AAI can register the Airlines
    
    /* "0xAb8483F64d9C6d1EcF9b849Ae677dD3315835cb2","7E", "Indigo"
       "0x4B20993Bc481177ec7E8f571ceCaE8A9e22C02db","8F","Vistara" */
    function registerAirlines(address _airline,string memory _code,string memory _name) public onlyAAI(){
        require(airlines[_code].is_registered!=true,"The airline is already registered");
        airlines[_code].airline_code=_code;
        airlines[_code].airline_name=_name;
        airlines[_code].airline_wallet=_airline;
        airlines[_code].is_registered=true;
        Airline_address_code_map[_airline]=_code;
        emit registerAirline(_airline,_code,_name);
    }
    /*------------------------------------------------------------------*/
    /*registerFlights()-Function to register the flights with flight_no,source,destination,departuretime,arrivaltime
    ----Only Airline can register the flights

     "7E1111","MAA","BOM",1676696400,1676703600,2023-02-18//Sunday, 18 February 2023 5:00:00 AM
     "8F1111","BLR","CHN",1676692800,1676696400,2023-02-18 //Saturday, 18 February 2023 4:00:00 AM */
    function registerFlights(string memory flight_no,string memory source,string memory destination,uint departuretime,uint arrivaltime,string memory date)public onlyAirline(){
        Flight storage flight=flights[flight_no];
        Seats storage seat=seats[flight_no];
        flight.flight_no=flight_no;
        flight.source=source;
        flight.destination=destination;
        flight.departuretime=departuretime;
        flight.arrivaltime=arrivaltime;
        flight.date=date;
        seat.available_seats=100;
        seat.economy_price=2;
        seat.business_price=4;
        seat.first_class_price=6;
        flight.status_of_flight=flight_status.SCHEDULED;
        flight.airline_address=msg.sender;
        emit registerFlight(flight_no,source,destination,departuretime,arrivaltime,date);
    }
    /*------------------------------------------------------------------*/
    /*buyTickets()-Customer buys ticket by specifying flight_no,source,destination,departuretime,arrivaltime
        --Only registered Customers can buy the tickets.
        --Customer has to enter the exact ethers of Seat_type
        --The flights availablity seats will be updated once customer book tickets

    /*"Srimathi","shreevnr@gmail.com","7760289059" -0x78731D3Ca6b7E34aC0F824c42a7cC18A495cabaB
      "Vadhana","vadhanav@gmail.com","123456789" -0x17F6AD8Ef982297579C203069C1DbfFE4348c372 */
    function buyTickets(string memory _flight_no,uint _ticket_no,string memory _seat_type,uint _no_of_seats)public _onlyRegisteredCustomer() payable{
        Customer storage customers=customer[msg.sender];
        Seats storage seat=seats[_flight_no];
        require(customers.isRegistered==true,"Only registered customer can buy tickets");
        require(flights[_flight_no].status_of_flight==flight_status.SCHEDULED,"Flight is not yet Schduled to Book");
        if(keccak256(bytes(_seat_type))==keccak256(bytes("ECONOMY"))){
            require(msg.value==seat.economy_price*10**18*_no_of_seats,"Please enter the exact ethers to buy the ticket");
        }
        if(keccak256(bytes(_seat_type))==keccak256(bytes("BUSINESS"))){
            require(msg.value==seat.business_price*10**18*_no_of_seats,"Please enter the exact ethers to buy the ticket");
        }
        if(keccak256(bytes(_seat_type))==keccak256(bytes("FIRSTCLASS"))){
            require(msg.value==seat.first_class_price*10**18*_no_of_seats,"Please enter the exact ethers to buy the ticket");
        }
        ticket[_ticket_no].customer_wallet=msg.sender;
        ticket[_ticket_no].ticket_no=_ticket_no;
        ticket[_ticket_no].price=msg.value;
        ticket[_ticket_no].flight_no=_flight_no;
        ticket[_ticket_no].seat_type=_seat_type;
        ticket[_ticket_no].no_of_seats=_no_of_seats;
        ticket[_ticket_no].status_of_ticket=ticket_status.BOOKED;
        seat.available_seats-=_no_of_seats;//update the flight seats availablity
        flights[_flight_no].ticket_ids.push(_ticket_no);
        customers.ticket_ids.push(_ticket_no);
        emit buyTicket(msg.sender,_ticket_no,_flight_no,_seat_type,_no_of_seats,msg.value);
        }
    /*--------------------------------------------------------------------------------------------*/
    /*cancelTickets-Customer cancels the ticket with his ticket_no
        --The ticket should belong to the customer
        --The ticket should not be in cancelled state
        --The time of cancellation(current-time) should be in the cancellation window
        --Calculate refund_amount minus the cancel_penalty_percentage
        --Update the status of the ticket to CANCELLED */
    function cancelTickets(uint _ticket_no)public payable{
        Ticket memory tickets=ticket[_ticket_no];//only for flight
        Flight memory flight=flights[tickets.flight_no];//airline address
        address airline_walllet=flight.airline_address;
        uint current_time = 1676688300;//(Saturday, 18 February 2023 2:45:00 AM)
        require(msg.sender==tickets.customer_wallet,"This Ticket does not belong to this customer");
        require(tickets.status_of_ticket!=ticket_status.CANCELLED,"Ticket is already cancelled");
        require(flight.departuretime - current_time < 2 hours,"It is too late to cancel the ticket");//instead of block_timestamp,use current_time
        uint refund_amount = tickets.price*(100-cancel_penalty_percentage)/100;
        tickets.status_of_ticket=ticket_status.CANCELLED;
        payable(msg.sender).transfer(refund_amount);
        payable(airline_walllet).transfer(tickets.price-refund_amount);
        //bookings[msg.sender][_ticket_no]==false;//release the ticket from the customer
    }
    /*--------------------------------------------------------------------------------------------*/
    /*updateFlightStatus - Airline updates the flight status with flight_no,updatedDepartureTime,updatedArrivalTime
        --Only Airline can update the status
        --Only for scheduled flights status can be updated.
        --To Simply I have considered if the Departure/Arrival time is less than AtcualDEparture/AuctualArriaval time its considered as Delay
        --Update the flight status to LANDED if both Actualdeparturetime and ActualArrivatTime are equal to departuretime  and arrivaltime
        --Update the flight status to DELAYED if either departuretime < Actualdeparturetime or arrivalTime<ActualArrivatTime
        --Update the flight status to ONTIME if departuretime equals to Actualdeparturetime*/     
    function updateFlightStatus(string memory _flight_no,uint _updatedDepartureTime,uint _updatedArrivalTime)public onlyAirline(){
        //Airline storage airline=airlines[_airline_code];
        Flight memory flight = flights[_flight_no];
        flight.ActualArrivalTime=_updatedArrivalTime;
        flight.ActualDepartureTime=_updatedDepartureTime;
        //Ticket storage tickets=ticket[flight.ticket_no];
        require(flight.airline_address==msg.sender,"This flight does not belong to this Airline");
        require(flight.status_of_flight==flight_status.SCHEDULED,"Flight is not scheduled");
        uint no_of_tickets=flight.ticket_ids.length;
        for(uint i=0;i < no_of_tickets;i++){         
            if((flight.departuretime==flight.ActualDepartureTime)&&(flight.arrivaltime==flight.ActualArrivalTime)){
                flight.status_of_flight=flight_status.LANDED;
                ticket[flight.ticket_ids[i]].status_of_ticket=ticket_status.COMPLETE;
            }else if(flight.departuretime < flight.ActualDepartureTime||flight.arrivaltime < flight.ActualArrivalTime){
                flight.status_of_flight=flight_status.DELAYED;
                ticket[flight.ticket_ids[i]].status_of_ticket=ticket_status.DELAYED;
            }else if (flight.departuretime==flight.ActualDepartureTime){
                flight.status_of_flight=flight_status.ONTIME;
                ticket[flight.ticket_ids[i]].status_of_ticket=ticket_status.ONTIME;
            }   
        }
    }
    /****************************************************************************************************/
    /*claimrefund--Customer claims the refund for delayed flights
    --1.Customer claims refund after 24hrs of departureTime
        --Flight status and Ticket status has to be in delayed status
        --claim time should be after 24hrs of the departuretime
        --refund amount should be minus the delay penalty percentage of price
        --transfer the refund to customer and remaining to airline
    --2.Customer claims refund when Flight status not updated within24hrs of the departureTime
        --The flight status and ticket status are SCHEDULED and BOOKED respectively for 24hrs from departuretime
        --Claimtime shouldbe 24 hrs after the departureTime
        --Refund should be full of the price to the customer
        --update the ticket status to cancel_by_airline*/
        
    function claimRefund(uint ticket_no,uint claim_time)public payable{
        //require(bookings[msg.sender][ticket_no]==true,"This ticket is invalid");
        //Customer storage customers = customer[msg.sender];
        Ticket memory tickets=ticket[ticket_no];
        Flight memory flight =flights[tickets.flight_no];
        address airline_address=flight.airline_address;
        if (flight.status_of_flight==flight_status.DELAYED && tickets.status_of_ticket ==ticket_status.DELAYED ){
            require(claim_time - flight.ActualDepartureTime >24 hours,"You can claim the ticket after 24 hours of departureTime");
            //bookings[msg.sender][ticket_no]==false;
            uint refund_amount = tickets.price*(100-delay_penalty_percentage)/100;
            payable(msg.sender).transfer(refund_amount);
            payable(airline_address).transfer(tickets.price-refund_amount);
            tickets.status_of_ticket=ticket_status.CLAIMED;
        }else if (flight.status_of_flight==flight_status.SCHEDULED && tickets.status_of_ticket==ticket_status.BOOKED){
            require(claim_time - flight.ActualDepartureTime >24 hours,"You can claim the ticket after 24 hours of departureTime");
            tickets.status_of_ticket == ticket_status.CANCELLED_BY_AIRLINE;
            uint refund_amt = tickets.price;
            payable(msg.sender).transfer(refund_amt);
        }
    }
    /****************************************************************************************************/
    /*cancelFlight--Customer claims the refund for delayed flights
        --Airline cancels the flight.Flights which are already cancelled can not be cancelled again
        --update the flight status to CANCELLED
        --update status of all the tickets on the flights to CANCELLED_BY_AIRLINE
        --refund the full ethers to Customer who hold the ticket*/
    //623456
    function cancelFlight(string memory _flight_no)public onlyAirline() payable{
    //Airline storage airline=airlines[_airline_code];
        Flight memory flight=flights[_flight_no];
        require(flight.status_of_flight!=flight_status.CANCELLED,"flight is already cancelled");
        flight.status_of_flight=flight_status.CANCELLED;
        uint no_of_tickets=flight.ticket_ids.length;
        for(uint i=0;i < no_of_tickets;i++){
            ticket[flight.ticket_ids[i]].status_of_ticket==ticket_status.CANCELLED_BY_AIRLINE;
            address ticket_customer=ticket[flight.ticket_ids[i]].customer_wallet;
            uint refund_full=ticket[flight.ticket_ids[i]].price;
            payable(ticket_customer).transfer(refund_full);            
        }
                
    }
    /****************************************************************************************************/
    /*withdraw---Airline withdraw the price once the fligh completes it Trip 
        --Flight status has to be in LANDED state to withdraw the money
        --Withdraw all the tickets price to Airline*/
    //8F1111
    function withdraw(string memory flight_no)public payable onlyAirline(){
        //Airline storage airline=Airlines[airline_code];
        Flight memory flight = flights[flight_no];
        //Ticket memory ticket=flight.Tickets[msg.sender];
        require(flight.status_of_flight==flight_status.LANDED,"Flight is not LANDED,you can not WITHDRAW the money");
        uint no_of_tickets=flight.ticket_ids.length;
        for(uint i=0;i < no_of_tickets;i++){
            //require(ticket[flight.ticket_ids[i]].status_of_ticket==ticket_status.COMPLETE);
            uint withdraw_full=ticket[flight.ticket_ids[i]].price;
            payable(flight.airline_address).transfer(withdraw_full);            
        }
    }
    /***************************************************************************************************/
    /*getFlightDetails--get the flight details*/
    function getFlightDetails(string memory flight_no)public view returns(string memory,address,string memory,string memory,uint,uint,string memory,string memory status,uint,uint,uint,uint){
        Flight memory flight=flights[flight_no];
        Seats memory seat=seats[flight_no];
        status=getFlightStatusText(flight.status_of_flight);
        return(flight.flight_no,flight.airline_address,flight.source,flight.destination,flight.departuretime,flight.arrivaltime,flight.date,status,seat.available_seats,seat.economy_price,seat.business_price,seat.first_class_price);
    }
    /*getTicketDetails-get the Ticket Details*/
    function getTicketDetails(uint ticket_no)public view returns(address,uint,uint,string memory,string memory,uint,string memory status){
        Ticket memory tickets=ticket[ticket_no];
        status=getTicketStatusText(tickets.status_of_ticket);
        return(tickets.customer_wallet,tickets.ticket_no,tickets.price,tickets.flight_no,tickets.seat_type,tickets.no_of_seats,status);
    }
    /*get the status info as text and return */
    function getFlightStatusText(flight_status status_of_flight) private pure returns (string memory status_info){
        if(status_of_flight == flight_status.SCHEDULED) return "SCHEDULED";
        if(status_of_flight == flight_status.ONTIME) return "ONTIME";
        if(status_of_flight == flight_status.DELAYED) return "DELAYED";
        if(status_of_flight == flight_status.CANCELLED) return "CANCELLED";
        if(status_of_flight == flight_status.LANDED) return "LANDED";
    }
    function getTicketStatusText(ticket_status status_of_ticket) private pure returns (string memory status_info){
        if(status_of_ticket == ticket_status.BOOKED) return "BOOKED";
        if(status_of_ticket == ticket_status.ONTIME) return "ONTIME";
        if(status_of_ticket == ticket_status.DELAYED) return "DELAYED";
        if(status_of_ticket == ticket_status.CANCELLED) return "CANCELLED";
        if(status_of_ticket == ticket_status.COMPLETE) return "COMPLETE";
    }
    function getCustomerTickets()public view returns(uint[] memory ){
        return customer[msg.sender].ticket_ids;
    }

    
}



