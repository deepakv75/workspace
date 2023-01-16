// SPDX-License-Identifier: MIT
pragma solidity 0.8.17;

contract certi {
    address admin;

    constructor() {
        admin = msg.sender;
    }

    struct certificate {
        string courseName;
        string candidateName;
        string grade;
        string date;
    }

    mapping(string => certificate) public certificateDetails;

    function newCertificate(
        string memory _certifiateID,
        string memory _courseName,
        string memory _candidateName,
        string memory _grade,
        string memory _date
    ) public {
        require(msg.sender == admin, "Insufficent Privilege");
        certificateDetails[_certifiateID] = certificate(
            _courseName,
            _candidateName,
            _grade,
            _date
        );
    }
}
