

class InvalidTrasactionException(Exception):

    def __init__(self, message="Transaction details are not correct"):
        self.message = message
        super().__init__(self.message)