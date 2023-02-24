//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

// Importing utility contracts
import "https://github.com/bokkypoobah/BokkyPooBahsDateTimeLibrary/blob/master/contracts/BokkyPooBahsDateTimeLibrary.sol";
import "https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/utils/Strings.sol";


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