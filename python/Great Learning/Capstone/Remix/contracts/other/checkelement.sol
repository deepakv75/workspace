pragma solidity ^0.8.0;
contract BookLibNew{

    address public owner;

    constructor() public{
        owner = msg.sender;
    }
    modifier onlyOwner(){
        require(msg.sender == owner);
        _;
    }

    struct bookDet{
        uint bookId;
        string bookTitle;
        string bookAuthor;
    }

    mapping (uint8 => bookDet) public bookLib;
    function addBookLib(uint8 _bookId, string memory _bookTitle, string memory _bookAuthor) 
    public onlyOwner {
        require(bookLib(_bookId) == false, "Error: Book already exists");
        bookLib[_bookId].bookTitle = _bookTitle;
        bookLib[_bookId].bookAuthor = _bookAuthor;
    }

    function readBookDetails(uint8 _bookId) public view returns(string memory, string memory){
        return(bookLib[_bookId].bookTitle, bookLib[_bookId].bookAuthor);
    }
}