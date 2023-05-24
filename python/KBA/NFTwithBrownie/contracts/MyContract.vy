# @version 0.3.7

userName: public(String[100])

@external
def __init__():
    self.userName = "deepak"

@view
@external
def getUserName() -> String[100]:
    return self.userName