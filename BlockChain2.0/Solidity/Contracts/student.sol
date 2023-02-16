// SPDX-License-Identifier: GPL-3.0
// Solidity program to
// demonstrate adding
// values to mapping
pragma solidity ^0.8.15;

// Creating contract
contract mapping_example {
	
	//Defining structure
	struct student {

		//Declaring different
		// structure elements
		string name;
		string subject;
		uint8 marks;
	}

	// Creating mapping
	mapping (address => student) result;
	address[] public student_result;
	
	// Function adding values to
	// the mapping
	function adding_values() public {
		student storage student1 = result[0xDEE7796E89C82C36BAdd1375076f39D69FafE252];

		student1.name = "John";
		student1.subject = "Chemistry";
		student1.marks = 88;
		student_result.push(0xDEE7796E89C82C36BAdd1375076f39D69FafE252);

	}

    // Function to retrieve 
     // values from the mapping
     function get_student_result(
     ) view public returns (student memory) {
        return result[student_result[0]];
    }
  
    // Function to count number 
    // of values in a mapping
    function count_students(
    ) view public returns (uint) {
        return student_result.length;
    }
	
}
