// SPDX-License-Identifier: UNLICENSED
import 'https://github.com/bokkypoobah/BokkyPooBahsDateTimeLibrary/blob/master/contracts/BokkyPooBahsDateTimeLibrary.sol';

pragma solidity 0.8.17;

contract FlightTicket {
    
    enum FlightState{SCHEDULED, CANCELLED, DELAYED, ON_TIME, DEST_REACHED}

    enum TicketState{ISSUED, CLAIMED, CANCELLED, CANCELLED_BY_AIRLINE, DELAYED, ON_TIME, COMPLETED} 

    event LogFlightData(string, string, string, uint, FlightState, uint, uint8, address);
    event LogTicketData(TicketData);
    event LogCustomerCIDMapping(uint);
    event LogRefundAmount(uint, uint);
    event Received(address, uint);
    
    address payable airline_address;
    string flightNo; 
    uint public ticketPrice;
    uint8 seatsAvailable;
	uint8 maxSeatsAvailable;
	string source;
	string destination;
	uint stdTimestampOfDep; 
	uint expTimestampOfArr;
	uint revTimestampOfDep;
	uint actTimestampOfArr;
	FlightState flightState;
	uint16 intYear;
	uint8 intMonth;
	uint8 intDate;
	uint8 intHour;
	uint8 intMin;
	uint8 percentageOfCancelPenalty;
	uint timeOfFlight;
    
    struct TicketData {
        uint pricePaid;
        address payable customerAddress;
        TicketState ticketState;
        uint confirmationID;
    } 

    // mapping of confirmationID to the TicketData
    mapping(uint => TicketData) public CIDtoTicket;
    
    // This will have an array of confirmationID. 
    // This data structure can be used if there is a need to cancel all tickets for the flight.
    // maxSeatsAvailable minus seatsAvailable will give the number of tickets issued.
    uint [] listOfTickets; 

    // The below data structure helps track number of tickets by customer
    mapping(address => uint8) noOfTicketsByCustomer;
    
    // The below data structure helps map customer to their list of tickets
    mapping (address => mapping(uint8 => uint)) customerCIDMapping;
    
    // Modifier to to check whether the address passed is 0 or not
    modifier isAirlineAccount() {
        require(msg.sender == airline_address, "This method can be allowed to be executed from the airline accounts only");
        _;
    }
    
    //Modifier to to check whether the address passed is 0 or not
    modifier isCustomerAddress() {
        require(msg.sender != airline_address, "This method can be allowed to be executed from the customer account only");
        _;
    }

    // Due to the 'stack too deep' problem, we are limited in the number of arguments that can be passed to the constructor.
    // So, the std time of departure is set via the constructor... 
    // The expected time of arrival has to be set by calling another function 'setETA'
    constructor(
		string memory _flightNo, 
		uint _ticketPrice,
		uint8 _maxSeatsAvailable,
		string memory _source, 
		string memory _destination,
		uint16 _year,
		uint8 _month,
		uint8 _date,
		uint8 _hour,
		uint8 _min,
		uint8 _percentageOfCancelPenalty
        ) {
            airline_address = payable(msg.sender);
            flightNo = _flightNo;
            ticketPrice = _ticketPrice*10**18; // The amount input is taken as wei by default. Here it is converted to ether
            seatsAvailable = _maxSeatsAvailable;
            maxSeatsAvailable = _maxSeatsAvailable;
            source = _source;
            destination = _destination;
            actTimestampOfArr = 0;
            flightState = FlightState.SCHEDULED;
            intYear = _year;
            intMonth = _month;
            intDate = _date;
            intHour = _hour;
            intMin = _min;
            stdTimestampOfDep = getStdTime(intYear, intMonth, intDate, intHour, intMin);
            revTimestampOfDep = stdTimestampOfDep;
            percentageOfCancelPenalty = _percentageOfCancelPenalty;
            
    }
    
    // Set ETA
    /// Set the ETA using this function since it is not available via the constructor
    function setETA(uint16 _year, uint8 _month, uint8 _date, uint8 _hour, uint8 _min) public isAirlineAccount(){
        expTimestampOfArr = getStdTime(_year, _month, _date, _hour, _min);
        timeOfFlight = BokkyPooBahsDateTimeLibrary.diffHours(stdTimestampOfDep, expTimestampOfArr);
    }
    
    // Show details of the Flight
    function showFlightDetails() public returns (
        string memory, 
        uint, 
        string memory,
        FlightState,
        string memory, 
        uint, 
        string memory,
        uint,
        string memory,
        address
        ) {
            emit LogFlightData(flightNo, source, destination, stdTimestampOfDep, flightState, ticketPrice, seatsAvailable, airline_address);

            return (
                string(abi.encodePacked(
                    "Flight No: ", flightNo, "\n", 
                    "Source: ", source, "\n", 
                    "Destination: ", destination, "\n", 
                    "STD: "
                    )),
                stdTimestampOfDep, 
                "Current status of Flight (0 - SCHEDULED, 1 - CANCELLED, 2 - DELAYED, 3 - ON_TIME, 4 - DEST_REACHED): ", 
                flightState,
                "Current price per ticket: ", 
                ticketPrice, 
                "Current available seats: ", 
                seatsAvailable, 
                "Flight Address: ",
                airline_address
                );
    }

    // The required timestamps can be received by using the getStdTime function.
    // In this code - anywhere timestamp is used, it is used as Unix format. 
    // This function helps to convert a normal date time to Unix timestamp.
    function getStdTime(uint16 _Year, uint8 _Month, uint8 _Date, uint8 _Hour, uint8 _Minutes) public pure returns (uint) {
        return BokkyPooBahsDateTimeLibrary.timestampFromDateTime(_Year, _Month, _Date, _Hour, _Minutes, 0);
    }

    
    // Actor : Customer 
    // 1) select the customer account 
    // 2) Put amount in ether in VALUE field in remix. This should be greater than or equal to 
    //      flight price which is configured in ether via constructor 
    // 3) Input the number of tickets.  
    // Maintain the ticketdata instance in a single data structure.
    // Whereever other data structures are needed, maintain only the Confirmation ID.
    function ticketPayment(uint8 no_of_tickets) public payable isCustomerAddress() {
        
        require(msg.sender != address(0), "Address of customer cannot be zero.");
        
        // Ensure that the flight is neither CANCELLED nor DEST_REACHED
        require(flightState != FlightState.CANCELLED && flightState != FlightState.DEST_REACHED, 
            "Tickets cannot be purchased for this flight since it is either cancelled or it has reached its destination");

        // Get the current time. Check whether the ticket is within cancellation window.
        uint currentTime = block.timestamp;
        //uint currentTime = 1637281800;
        require(currentTime < stdTimestampOfDep, "ERROR: Tickets can be booked only BEFORE the Std Time of Departure");

        // Ensure seats are available in the flight to book ticket
        require((seatsAvailable >= no_of_tickets), "Requested number of seats are not available in the flight");
        
        // Validate customer input ticket price
        uint pricePaid=ticketPrice*no_of_tickets;
        require((msg.value >=  pricePaid), "Invalid Total Ticket Price input by Customer!!");
        
        //payable(address(this)).transfer(pricePaid);

        // Create the Ticket one by one and store the details in the array.
        for (uint8 i = 0; i < no_of_tickets; i++) {
            TicketData memory ticketData;
            ticketData.pricePaid = ticketPrice;
            ticketData.customerAddress = payable(msg.sender);
            ticketData.ticketState = TicketState.ISSUED;
            ticketData.confirmationID = block.timestamp + uint160(msg.sender) + i; // This will ensure that each  ticket gets a unique ID
            
            // Reduce the number of available seats for the flight            
            seatsAvailable = seatsAvailable - 1;
            
            // Store the details of ticket in below data structures for easy access of other functionalities
            CIDtoTicket[ticketData.confirmationID] = ticketData;
            listOfTickets.push(ticketData.confirmationID);
            
            uint8 existingNoOfTickets = noOfTicketsByCustomer[msg.sender];
            customerCIDMapping[msg.sender][existingNoOfTickets] = ticketData.confirmationID;
            emit LogCustomerCIDMapping(customerCIDMapping[msg.sender][existingNoOfTickets]); // GJ - delete later
            noOfTicketsByCustomer[msg.sender] = existingNoOfTickets + 1;

            emit LogTicketData(ticketData);
        }
        
    }
    
    // Method: Show the list of tickets for the customer
    // Actor: Customer
    // Parameters: None
    // Iterate through the customerTicketMapping and display the details
    // Use noOfTicketsByCustomer for the iteration counter
    function showTicketDetails() public isCustomerAddress() returns (uint[] memory) {

        uint8 noOfTicketsForThisCustomer = noOfTicketsByCustomer[msg.sender];

        // uint[] memory a = new uint[](7); // GJ - delete this line?
        uint[] memory CIDs = new uint[](noOfTicketsForThisCustomer); // This is the max memory required. In case of cancelled and similar tickets, the conf ID will not be stored.
        uint8 j = 0;

        for (uint8 i = 0; i < noOfTicketsForThisCustomer; i++) {
            uint CID = customerCIDMapping[msg.sender][i];

            TicketData memory ticket = CIDtoTicket[CID];
            // Show the list of confirmation IDs for tickets which can be cancelled
            if (ticket.ticketState == TicketState.ISSUED || ticket.ticketState == TicketState.DELAYED || ticket.ticketState == TicketState.ON_TIME) {
                // CIDs.push(ticket.confirmationID);
                CIDs[j] = ticket.confirmationID;
                j = j + 1;
            }
        }
        
        for (uint8 i = 0; i < j; i++) {
            emit LogCustomerCIDMapping(CIDs[i]);
        }
        
        return CIDs;
        
    }
        
    // Actor: Customer
    // Parameters: Ticket contract address
    // if ticket is valid (either ISSUED or DELAYED) and if within 'cancel allowed time' then 
    //      --> cancel it and then return the money;
    function cancelTicket(uint confirmationID) public payable isCustomerAddress(){
        
        require(msg.sender != address(0), "Address of customer cannot be zero.");
        
        // Get the ticket and check whether it is valid ticket 
        TicketData storage ticketToCheck = CIDtoTicket[confirmationID];
        require (ticketToCheck.confirmationID > 0, "Error: Invalid Confirmation ID");
        require (ticketToCheck.ticketState == TicketState.ISSUED || ticketToCheck.ticketState == TicketState.DELAYED || 
            ticketToCheck.ticketState == TicketState.ON_TIME, "ERROR: Only ISSUED or DELAYED tickets can be cancelled");

        
        // Get the current time. Check whether the ticket is within cancellation window.
        uint currentTime = block.timestamp;
        uint windowForCancellation = BokkyPooBahsDateTimeLibrary.addHours(currentTime, 2);
        require(windowForCancellation < revTimestampOfDep, "ERROR: Ticket can be cancelled only if the departure time is at least 2 hours after current time");

        // Now change the ticket state and process the refund.
        ticketToCheck.ticketState = TicketState.CANCELLED;
        CIDtoTicket[confirmationID] = ticketToCheck; 
        
        // Update the number of tickets so that Airline can sell this ticket to someone else
        seatsAvailable = seatsAvailable + 1;

        // Calculate the refund by deducting the penalty
        uint penalty = (ticketToCheck.pricePaid * percentageOfCancelPenalty)/100;
        uint refundAmount = ticketToCheck.pricePaid - penalty;

        // Return the refund due back to the customer
        processPayment(payable(ticketToCheck.customerAddress), refundAmount);
        processPayment(payable(airline_address), penalty);

        emit LogRefundAmount(penalty, refundAmount);

    }


    // Method: Claim Refund
    // Actor: Customer
    // Parameters: Ticket confirmationID
    // 1. If the airline hasn’t updated the status within 24 hours of the flight departure time, 
    //      and a customer claim is made, it should be treated as an airline cancellation case by the contract.
    // 2. Update all other tickets against this flight and process the cancellation penalty for all tickets
    
    // This is allowed only if:
    //      - the flight status is "Issued" or "Delayed". 
    //      - At least 24 hours after the flight departure time 
    function claimRefund(uint confirmationID) public payable isCustomerAddress(){
        
        require(msg.sender != address(0), "Address of customer cannot be zero.");
        
        TicketData storage ticketToCheck = CIDtoTicket[confirmationID];
        require (ticketToCheck.confirmationID > 0, "Error: Invalid Confirmation ID");
        require (ticketToCheck.ticketState == TicketState.ISSUED || ticketToCheck.ticketState == TicketState.DELAYED, "ERROR: Only ISSUED or DELAYED tickets are eligible for CLAIMS");

        // Get the current time. Subtract 24 hours. Departure time should be less that this value.  
        uint currentTime = block.timestamp;
        uint timestampToBeConsidered = BokkyPooBahsDateTimeLibrary.subHours(currentTime, 24);
        require(revTimestampOfDep < timestampToBeConsidered, "ERROR: Claims are allowed only after 24 hours since departure time. ");

        // Now change the ticket state and process the refund.
        ticketToCheck.ticketState = TicketState.CANCELLED_BY_AIRLINE;
        CIDtoTicket[confirmationID] = ticketToCheck; 

        // Return the complete money back to the customer
        processPayment(payable(ticketToCheck.customerAddress), ticketToCheck.pricePaid);
        
        
        emit LogTicketData(ticketToCheck);

    }
    
    // This is an internal function - which can be called only by the Contract
    function processPayment(address payable destinationAddress, uint amount) internal returns (bool success){
        destinationAddress.transfer(amount);
        return true;
    }
    
    function updateFlightData(FlightState updatedState, uint16 year, uint8 month, uint8 date, uint8 hour, uint8 min) public payable isAirlineAccount(){
        uint updatedTimeStamp = getStdTime(year, month, date, hour, min);
        for (uint i = 0; i < listOfTickets.length ; i++){
            TicketData memory currTicket = CIDtoTicket[listOfTickets[i]];
            if (currTicket.ticketState != TicketState.CANCELLED) {
                if (updatedState == FlightState.CANCELLED){
                    currTicket.ticketState = TicketState.CANCELLED_BY_AIRLINE;
                    flightState = FlightState.CANCELLED;
                    processPayment(payable(currTicket.customerAddress), currTicket.pricePaid);
                } else if (updatedState == FlightState.ON_TIME) {
                    flightState = FlightState.ON_TIME;
                    currTicket.ticketState = TicketState.ON_TIME;
                } else if (updatedState == FlightState.DEST_REACHED) {
                    flightState = FlightState.DEST_REACHED;
                    currTicket.ticketState = TicketState.COMPLETED;
                    actTimestampOfArr = BokkyPooBahsDateTimeLibrary.addHours(revTimestampOfDep, timeOfFlight);
                    processPayment(payable(airline_address), currTicket.pricePaid);
                } else if (updatedState == FlightState.DELAYED) {
                    flightState = FlightState.DELAYED;
                    currTicket.ticketState = TicketState.DELAYED;
                    revTimestampOfDep = updatedTimeStamp;
                }
                CIDtoTicket[listOfTickets[i]] = currTicket;
                emit LogTicketData(currTicket);
            }
            else {
                //updateflightdata() will skip the updation if the ticket is already cancelled.
            }
        }
        if (updatedState == FlightState.CANCELLED || updatedState == FlightState.DEST_REACHED){
            delete listOfTickets;
        }
    }
    
    receive() external payable {
        emit Received(msg.sender, msg.value);
    }
    
    fallback() external payable { 
        
    }
    
    function getBalance() public isAirlineAccount() view returns (uint) {
        return address(this).balance;
    }

}