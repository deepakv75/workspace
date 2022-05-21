#Authorization class is for doing all authorization checks
from Module.Session.session import Session
from Module.Auth.Exceptions.notautorizeexception import NotAutorizeException

class Authorize:

    # check whether user is allow to perform the action, it will first check for admin. If admin then allow
    # if not admin and device + atype is present then it will check the access on that device. If user not
    #logged in, or logged in user not admin or logged user access doesn't have device and atype then it will
    #raise  'NotAutorizeException'
    @staticmethod
    def allow(device=None,atype=None):
        if(Authorize.__check_user_loggedin()):
            if(Authorize.__check_role() == 'admin'):
                return True
            elif (device and atype):
                user_atype=Authorize.__find_atype(device)
                if(user_atype and atype in user_atype):
                    return True
        raise NotAutorizeException

    #check whether the user is admin user. if user not logged in or logged in user not 'admin' it will
    #raise 'NotAutorizeException'
    @staticmethod 
    def is_admin():
        if(Authorize.__check_user_loggedin()):
            if(Authorize.__check_role() == 'admin'):
                return True
        raise NotAutorizeException
    
    #check whether the user role is admin or regular user
    def __check_role():
        if(Session.get('role')=='admin'):
           return 'admin'
        else:
            return 'default'
    
    #find the atype for the given device in user alist
    def __find_atype(device):
        alist=Session.get('alist')
        if(alist):
            for devices in alist:
                if devices['did']==device:
                    return devices['atype']
        return False 

    #print the access rights for the user in a tabular format. If user not logged in  it will raise 
    #'NotAutorizeException'
    def print_access_rights():
        if(Authorize.__check_user_loggedin()):
            user=Session.get('username')
            if(user):
                print(f"{40 * '-'}")
                print("\u00A6 {:<37}\u00A6".format(("'"+user+"' user logged in").upper()))
                print(f"{40 * '-'}")
                print("\u00A6 {:<17}\u00A6 {:<18}\u00A6".format('Device','Access'))
                print(f"{40 * '-'}")
                alist=Session.get('alist')
                if(alist):
                    for devices in alist:
                        print("\u00A6 {:<17}\u00A6 {:<18}\u00A6".format(devices['did'],"'"+devices['atype']+"'"))
                        print(f"{40 * '-'}")
                elif (Session.get('role') == 'admin'):
                    print("\u00A6 {:<37}\u00A6".format("Admin user has all the access rights"))
                    print(f"{40 * '-'}")
                else:
                    print("\u00A6 {:<37}\u00A6".format("No Access rights found for the user"))
                    print(f"{40 * '-'}")
                return True
        
        raise NotAutorizeException
            
    #check whether user already logged in.       
    def __check_user_loggedin():
        if(Session.get('username')):
            return True
        return False
