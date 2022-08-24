#Database Connection Exception Class. 
#This class use for Dabase Connection Exceptions if any. 
#I have use it for to catch ServerSelectionTimeoutError to make it more user friendly exception
class DBConnectException(Exception):

    def __init__(self, message="Database Server Not Available"):
        self.message=message
        super().__init__(self.message)