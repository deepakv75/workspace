#Authenticate is a dummy class for seperate the authenticate logic and session
from Module.Session.session import Session
from Models.user import UserModel

class Authenticate:

    #Login method to make user loggedin and create session
    @staticmethod
    def login(username):
        user_model=UserModel()
        user=user_model.authenticate(username)
        if(user == -1):
            return False
        elif(user):
            Session.clear()
            Session.set('id', user['_id'])
            Session.set('username', user['username'])
            Session.set('email', user['email'])
            Session.set('role', user['role'])
            if 'alist' in user.keys():
                Session.set('alist', user['alist'])
            return True
        else:
            return False

    #Logout method to logout logged in user
    @staticmethod
    def logout():
        Session.clear()


