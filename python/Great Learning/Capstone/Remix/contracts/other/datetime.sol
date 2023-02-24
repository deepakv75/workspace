//SPDX-License-Identifier: UNLICENSED
pragma solidity ^0.8.17;

import "https://github.com/bokkypoobah/BokkyPooBahsDateTimeLibrary/blob/master/contracts/BokkyPooBahsDateTimeLibrary.sol";
import "@openzeppelin/contracts/utils/Strings.sol";

contract DateTime {


    uint datetimestamp = 1676378134;
    

    function getYear() public view returns(uint) {
        uint year = (block. timestamp / 31557600) + 1970;
        return year;
    }

    
    function dateTime() public view returns (uint year, uint month, uint day, uint hour, uint minute, uint second)
    {
        (year, month, day, hour, minute, second) = BokkyPooBahsDateTimeLibrary.timestampToDateTime(datetimestamp);
    }

    function getFlightDate() public view returns (string memory date){
        uint year; uint month; uint day; uint hr; uint min; uint sec;
        (year, month, day, hr, min, sec) = BokkyPooBahsDateTimeLibrary.timestampToDateTime(datetimestamp);
        string memory flight_date = string.concat(Strings.toString(year),"-", Strings.toString(month),"-", Strings.toString(day));
        return flight_date;
    }


}