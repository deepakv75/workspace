#Database Exception Class. This class created as wrapper for all the pymongo exceptions to be translated as
#Database connetion Exception

class NotAutorizeException(Exception):

    def __init__(self, message="User not authorize to perfomr this action"):
        self.message=message
        super().__init__(self.message)