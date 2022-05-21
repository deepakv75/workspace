#Authorization class is for doing all authrozation checks
from Module.Session.session import Session
from Module.Auth.Exceptions.notautorizeexception import NotAutorizeException

class Authorize:

    # check whether user is allow to perform the action, it will first check for admin. If admin then allow
    # if not admin and device + atype is present then it will check the access on that device
    @staticmethod
    def allow(device=None,atype=None):
        if(Authorize.__check_role() == 'admin'):
            return True
        elif (device and atype):
            user_atype=Authorize.__find_atype(device)
            if(user_atype and atype in user_atype):
                return True
        raise NotAutorizeException

    #check whether the user is admin user
    @staticmethod 
    def is_admin():
        if(Authorize.__check_role() == 'admin'):
           return True
        raise NotAutorizeException

    def __check_role():
        if(Session.get('role')=='admin'):
           return 'admin'
        return 'default'

    
    # find the atype for the given device in user alist
    def __find_atype(device):
        alist=Session.get('alist')
        if(alist):
            for devices in alist:
                if devices['did']==device:
                    return devices['atype']
        return False            


