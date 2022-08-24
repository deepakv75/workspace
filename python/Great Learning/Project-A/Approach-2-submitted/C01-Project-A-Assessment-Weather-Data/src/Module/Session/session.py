#Session Dummy class to store logged in user in the session. It is to aviod passing username to the
#construct of each data model
class Session:
    __store={}
    
    #set value in the session
    @staticmethod
    def set(key,value):
        Session.__store[key]=value

    #get value form the session
    @staticmethod
    def get(key):
        if key in Session.__store.keys():
            return Session.__store[key]
        return None

    #delete value in the session
    @staticmethod
    def delete(key):
        if key in Session.__store.keys():
            return Session.__store.pop(key)
        return None

    #delete all values in the session
    @staticmethod
    def clear():
        Session.__store.clear()

    #get value form the session
    @staticmethod
    def get_all():
        return Session.__store