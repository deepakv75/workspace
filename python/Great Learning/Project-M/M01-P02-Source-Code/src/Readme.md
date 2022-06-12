# M01- P02- Project

## Project Structure

* **data_store.py** - This file is the main python script to be exceuted for the project.
* **InfoGenerator.py** - This file is to generate random username, passwords and node names.
* **Node.py** - This file contains Node class which carry out all the nodes operations. Node class has following operations:
    * Setting user data to the node.
    * Getting user data from the node.
    * Removing user data from the node.
    * Initalizing vnodes.
    * Populating nodes.
    * Transferring user data between nodes after adding or removing
    * Adding Node.
    * Removing Node.
* **User.py** - This file is cotains User Data and UserInfo and UserData class to store user metadata and user_id
* **VirtualNodeMap.py** - This file contains VirtualNodeMap class, responsible to dynamically create and map vnodes to nodes.

    ## Run the project 

    ```> python3 data_store.py```

    ### Output

    The output would be printed on the screen, there are 3 scenerios getting printed:
    * Initialze the Nodes
        * VirtualNodeMap dict written to ***"VirtualNodeMap_After_Intialize.txt"***
        * Total Keys stored in each node
        * Random Pickup of various keys on any node
    * Adding the Node
        * VirtualNodeMap dict written to ***"VirtualNodeMap_After_Adding_Node.txt"***
        * Total Keys stored in each node
        * Random Pickup of various keys on any node
    * Removing the Node
        * VirtualNodeMap dict written to ***"VirtualNodeMap_After_Removing_Node.txt"***
        * Total Keys stored in each node
        * Random Pickup of various keys on any node
    * Generated user data
    * Fetched user data
    #### VirtualNodeMap dict saved in a 3 seperate files after each execution of all the above scenerios 
    * ***VirtualNodeMap_After_Intialize.txt*** - Contains following information
        * VirtualNodeMap after intialize 
        * Total vnodes assigned to each nodes after intialize
        * Vnode and Keys transfered from each node to new node
    * ***VirtualNodeMap_After_Adding_Node.txt*** - Contains following information
        * VirtualNodeMap after adding node 
        * Total vnodes assigned to each nodes after adding node
        * Vnodes and Keys transfered from each node to new node
    * ***VirtualNodeMap_After_Removing_Node.txt*** - Contains following information
        * VirtualNodeMap after removing node 
        * Total vnodes assigned to each nodes after removing node
        * Vnode and Keys transfered from deleted node to old nodes

    

    
