#NotAuthorizeException Class. This exception class created to tell the user that he doest have the required access
#while acessing the methods/actions

class NotAutorizeException(Exception):

    def __init__(self, message="User not authorize to perform this action"):
        self.message=message
        super().__init__(self.message)