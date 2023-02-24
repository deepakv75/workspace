//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

// Importing utility contracts
import "https://github.com/bokkypoobah/BokkyPooBahsDateTimeLibrary/blob/master/contracts/BokkyPooBahsDateTimeLibrary.sol";
import "https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/utils/Strings.sol";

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

contract Customer{

    string name; // 'Deepak Verma'
    string email; // 'deepakv75@gmail.com'
    address wallet; // stores the address of the customer
    uint32[] Tickets; // stores all the tickets of the customer

    event CustomerCreated(string name, string email);

    constructor(string memory _name, string memory _email, address _wallet){
        name = _name;
        email = _email;
        wallet = _wallet;
        emit CustomerCreated(name, email);
    }

    function getWallet() public view returns (address){
        return wallet;
    }

}

contract Flight{
    
    string number; // '6E2716'
    string airline_code; // '6E' 
    string departure_city; // 'DEL'
    string arrival_city; // 'BOM'
    string departure_time; // '2023-02-14 02:00:00'
    string arrival_time; // '2023-02-14 04:15:00'
    uint departure_timestamp; // 1676340000 (timestamp) to be calculated and passed from frontend
    uint arrival_timestamp; // 1676348100 (timestamp) to be calculated and passed from frontend
    uint duration_in_mins; // 135
    uint8 cancel_penality_percentage; // 10 in percentage

    enum FlightStatus { SCHEDULED, ONTIME, DELAYED, CANCELED, LANDED}
    enum SeatCategory {ECONOMY, BUSINESS, FIRST_CLASS, NOT_FOUND}

    struct FlightDate{
        string flight_date; // '2023-02-14'
        uint256 delay_in_mins; // 10
        uint16 total_seats; // total sets for the seat categories (calculate)
        uint32[] booked_seats; // stores confirmation id of all the tickets issued
        FlightStatus status; // status of the flight
    }

    // ['2023-02-14"] => FlightDate
    mapping(string => FlightDate) FlightDateWise;

    struct FlightDateSeatCategory{
        string flight_date; // '2023-02-14'
        SeatCategory category; // Economy
        uint16 total_seats; // 180
        uint16 available_seats; // 180 will minus when ticket booked
        uint32[] booked_seats; // price of seat in wei (wei to eher = wei/(10**18)) and  (ether to wei = ether*(10**18)) 
        uint seat_price; // price of the seat in wei
    }

    mapping(string => mapping(SeatCategory => FlightDateSeatCategory)) FlightDateWiseSeatCategories;
    

    event FlightAdded(string number, string airline_code, string departure_city, string arrival_city); // emit when Flight Added
    event FlightDateAdded(string number, string airline_code, string date); // emit when Flight Added Date Wise
    event FlightDateSeatsAdded(string number, string date, string category, uint16 total_seats, uint price); // emit when Flight Seats Added

    constructor(string memory _number, string memory _airline_code, string memory _departure_city, string memory _arrival_city, uint _departure_timestamp, uint _arrival_timestamp, uint8 _cancel_penality_percentage){
        number = _number;
        airline_code = _airline_code;
        departure_city = _departure_city;
        arrival_city = _arrival_city;
        departure_timestamp = _departure_timestamp;
        arrival_timestamp = _arrival_timestamp;
        duration_in_mins = (_arrival_timestamp-_departure_timestamp)/60;
        cancel_penality_percentage = _cancel_penality_percentage;
        departure_time = Utils.getDateTime(departure_timestamp);
        arrival_time = Utils.getDateTime(arrival_timestamp);
        emit FlightAdded(number, airline_code, departure_city, _arrival_city);
    }

    function addFlightDateWise(string memory _flight_date) public{
        require(!Strings.equal(FlightDateWise[_flight_date].flight_date,_flight_date), "Flight For That Date Already Added");
        FlightDate memory flight_date;
        flight_date.flight_date = _flight_date;
        FlightDateWise[_flight_date] = flight_date;
        emit FlightDateAdded(number, airline_code, _flight_date);
    }

    function addFlightDateWiseSeatCategory(string memory _flight_date, string memory _category, uint16 _total_seats, uint _seat_price) public{
        require(Strings.equal(FlightDateWise[_flight_date].flight_date,_flight_date), "Flight Not Found for this Date");
        SeatCategory seat_category = getSeatCategoryEnum(_category);
        require(seat_category != SeatCategory.NOT_FOUND, "Seat Category Not Found");
        FlightDateSeatCategory memory flight_date_seat_category;
        flight_date_seat_category.flight_date = _flight_date;
        flight_date_seat_category.category = seat_category;
        flight_date_seat_category.total_seats = _total_seats;
        flight_date_seat_category.seat_price = _seat_price;
        FlightDateWiseSeatCategories[_flight_date][seat_category] = flight_date_seat_category;
        emit FlightDateSeatsAdded(number, _flight_date, _category, _total_seats, _seat_price);
    }

    function getSeatCategoryEnum(string memory _category) private pure returns(SeatCategory subcategory){
        if(Strings.equal(_category,"ECONOMY")) return SeatCategory.ECONOMY;
        if(Strings.equal(_category,"BUSINESS")) return SeatCategory.BUSINESS;
        if(Strings.equal(_category,"FIRST_CLASS")) return SeatCategory.FIRST_CLASS;
        return SeatCategory.NOT_FOUND;
    }

}


contract AAI{

    address owner;
    
    // ['6E'] => Airline Address
    mapping(string => address) AirlineCodeAddress;
    // Mapping to store all the instance of the airline
    mapping(address => Airline) Airlines;

    // ['6E'] => Airline Address
    mapping(string => address) CustomerEmailAddress;
    // Mapping to store all the instance of the airline
    mapping(address => Customer) Customers;

    // FlightIndex - to store all the flights
    string[] public FlightIndex;
    string[] public FlightDateIndex;

    // Events
    event ContractDeployed(string message);


    constructor(){
        owner = msg.sender;
        addDummyData();
        emit ContractDeployed("Contract Deployed Successfully");        
    }

   // Checking for AAI account
    modifier isAAI() {
        require(owner == msg.sender, "Only AAI allow to perform this task");
        _;
    }

    // Checking for Airline account
    modifier isAirline() {
        require(address(Airlines[msg.sender]) != address(0) && Airlines[msg.sender].getWallet() == msg.sender, "Only Airline is allow to perform this task");
        _;
    }

    // Checking for Customer Account
    modifier isCustomer() {
        require(address(Customers[msg.sender]) != address(0) && Customers[msg.sender].getWallet() == msg.sender, "Only Register Customer can perform this task");
        _;
    }


    function addDummyData() private{

        //Adding pre-configured airline account for capstone
        address[3] memory airline_address = [0xAb8483F64d9C6d1EcF9b849Ae677dD3315835cb2, 0x4B20993Bc481177ec7E8f571ceCaE8A9e22C02db, 0x78731D3Ca6b7E34aC0F824c42a7cC18A495cabaB];
        registerAirline("6E", "Indigo", airline_address[0]);
        registerAirline("UK", "Vistara", airline_address[1]);
        registerAirline("AI", "Air India", airline_address[2]);

        //Adding pre-configured customer account for capstone
        address[4] memory customer_address = [0x617F2E2fD72FD9D5503197092aC168c91465E7f2, 0x17F6AD8Ef982297579C203069C1DbfFE4348c372, 0x5c6B0f7Bf3E7ce046039Bd8FABdfD3f9F5021678, 0x03C6FcED478cBbC9a4FAB34eF9f40767739D1Ff7];
        registerCustomer("Deepak Verma", "deepakv75@gmail.com", customer_address[0]);
        registerCustomer("Alena Agarwal", "alena.ventures@gmail.com", customer_address[1]);
        registerCustomer("Rahul Verma", "mrrahulverma@gmail.com", customer_address[2]);
        registerCustomer("Rajni Shukla", "rajni.shukla4714@gmail.com", customer_address[3]);

        //Adding pre-configure flights
        addFlight("6E2716", "6E", "DEL", "BOM", 1676340000, 1676348100, 10);
        addFlight("AI678", "AI", "DEL", "BOM", 1676365200, 1676373600, 15);
        addFlight("UK995", "UK", "DEL", "BOM", 1676370000, 1676378100, 4);

        //Adding flights datewise
        addFlightDate("6E2716", "6E", "2023-02-14");
        addFlightDate("AI678", "AI", "2023-02-14");
        addFlightDate("UK995", "UK", "2023-02-14");

        // Adding Flight Seats Details
        addFlightDateSeats("6E2716",  "6E", "2023-02-14", "ECONOMY", 150, 2000000000000000000);
        addFlightDateSeats("6E2716",  "6E", "2023-02-14", "BUSINESS", 50, 5000000000000000000);

        addFlightDateSeats("AI678", "AI", "2023-02-14", "ECONOMY", 150, 2000000000000000000);
        addFlightDateSeats("AI678", "AI",  "2023-02-14", "BUSINESS", 50, 5000000000000000000);
        addFlightDateSeats("AI678", "AI", "2023-02-14", "FIRST_CLASS", 10, 8000000000000000000);

        addFlightDateSeats("UK995", "UK", "2023-02-14", "ECONOMY", 150, 2000000000000000000);
        addFlightDateSeats("UK995", "UK", "2023-02-14", "BUSINESS", 50, 5000000000000000000);
        addFlightDateSeats("UK995", "UK", "2023-02-14", "FIRST_CLASS", 10, 8000000000000000000);
        
    }

    function registerAirline(string memory code, string memory name, address wallet) isAAI public{
        require(AirlineCodeAddress[code] == address(0), "Airline Already Register");
        Airlines[wallet] = new Airline(code, name, wallet);
        AirlineCodeAddress[code] = wallet;
    }

    function registerCustomer(string memory name, string memory email, address wallet) public{
        require(CustomerEmailAddress[email] == address(0), "Customer Already Register");
        Customers[wallet] = new Customer(name, email, wallet);
        CustomerEmailAddress[email] = wallet;
    }
    
    function addFlight(string memory _number, string memory _airline_code, string memory _departure_city, string memory _arrival_city, uint _departure_timestamp, uint _arrival_timestamp, uint8 _cancel_penality_percentage) private isAAI {
        Airline _airline = Airlines[AirlineCodeAddress[_airline_code]];
        FlightIndex.push(_airline.addFlight(_number, _airline_code, _departure_city, _arrival_city, _departure_timestamp, _arrival_timestamp, _cancel_penality_percentage));
    }
    function addFlight(string memory number, string memory departure_city, string memory arrival_city, uint departure_timestamp, uint arrival_timestamp, uint8 cancel_penality_percentage) public isAirline{
        string memory airline_code = Airlines[msg.sender].getCode();   
        Airline _airline = Airlines[AirlineCodeAddress[airline_code]];
        FlightIndex.push(_airline.addFlight(number, airline_code, departure_city, arrival_city, departure_timestamp, arrival_timestamp, cancel_penality_percentage));
    }

    function addFlightDate(string memory _flight_number, string memory _airline_code, string memory _flight_date) private isAAI {
        Airline _airline = Airlines[AirlineCodeAddress[_airline_code]];
        FlightDateIndex.push(_airline.addFlightDate(_flight_number,_flight_date));
    }

    function addFlightDate(string memory flight_number, string memory flight_date) public isAirline {
        string memory airline_code = Airlines[msg.sender].getCode(); 
        Airline _airline = Airlines[AirlineCodeAddress[airline_code]];
        FlightDateIndex.push(_airline.addFlightDate(flight_number,flight_date));
    }

    function addFlightDateSeats(string memory _flight_number, string memory _airline_code, string memory _flight_date, string memory _category, uint16 _total_seats, uint _seat_price) private isAAI {
        Airline _airline = Airlines[AirlineCodeAddress[_airline_code]];
        _airline.addFlightDateSeats(_flight_number, _flight_date, _category, _total_seats, _seat_price);
    }

    function addFlightDateSeats(string memory flight_number, string memory flight_date, string memory category, uint16 total_seats, uint seat_price) public isAirline {
        string memory airline_code = Airlines[msg.sender].getCode(); 
        Airline _airline = Airlines[AirlineCodeAddress[airline_code]];
        _airline.addFlightDateSeats(flight_number, flight_date, category, total_seats, seat_price);
    }

}

library Utils{
    // Function to covert epoch datetimestamp to Year, month, day, hr, min, sec
    function getDateTime(uint256 timestamp) public pure returns (string memory datetime)
    {
        uint256 year;
        uint256 month;
        uint256 day;
        uint256 hr;
        uint256 min;
        uint256 sec;
        (year, month, day, hr, min, sec) = BokkyPooBahsDateTimeLibrary.timestampToDateTime(timestamp);
        string memory yearStr = Strings.toString(year);
        string memory monthStr = Strings.toString(month);
        string memory dayStr = Strings.toString(day);
        string memory hrStr = Strings.toString(hr);
        string memory minStr = Strings.toString(min);
        string memory secStr = Strings.toString(sec);
        if(month<10) monthStr = string.concat("0",Strings.toString(month));
        if(day<10) dayStr = string.concat("0",Strings.toString(day));
        if(hr<10) hrStr = string.concat("0",Strings.toString(hr));
        if(min<10) minStr = string.concat("0",Strings.toString(min));
        if(sec<10) secStr = string.concat("0",Strings.toString(sec));
        datetime = string.concat(yearStr, "-", monthStr, "-", dayStr, " ", hrStr, ":", minStr, ":", secStr);
    }

    // Function to covert epoch datetimestamp to Year, month, day
    function getDate(uint256 timestamp) public pure returns (string memory datetime)
    {
        uint256 year;
        uint256 month;
        uint256 day;
        (year, month, day) = BokkyPooBahsDateTimeLibrary.timestampToDate(timestamp);
        string memory yearStr = Strings.toString(year);
        string memory monthStr = Strings.toString(month);
        string memory dayStr = Strings.toString(day);
        if(month<10) monthStr = string.concat("0",Strings.toString(month));
        if(day<10) dayStr = string.concat("0",Strings.toString(day));
        datetime = string.concat(yearStr, "-", monthStr, "-", dayStr);
    
    }
}