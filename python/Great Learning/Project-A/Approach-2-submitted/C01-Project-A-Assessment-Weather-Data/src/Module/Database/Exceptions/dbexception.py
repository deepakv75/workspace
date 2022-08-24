#Database Exception Class. 
#This exception is use to all the datbase operation exceptions that can occur during the operation

class DBException(Exception):

    def __init__(self, message="Error occurred while perforing an operation"):
        self.message=message
        super().__init__(self.message)