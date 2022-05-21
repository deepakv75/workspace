#Setting Class for loading setting from config.ini
from configparser import ConfigParser
import os

class Setting(type):

    #config.ini path
    __CONFIG_PATH = "/Config/" 

    #config.ini file name
    __CONFIG_FILENAME = "config.ini"

    #config array to load all the configurations
    __CONFIG = {}

    #load all the configurations
    @staticmethod
    def load_all():
        config_object = ConfigParser()
        config_object.optionxform = str
        config_object.read(os.path.realpath('.')+Setting.__CONFIG_PATH+Setting.__CONFIG_FILENAME)
        for sect in config_object.sections():
            for k,v in config_object.items(sect):
                Setting.__CONFIG[k]=v
    
    @staticmethod
    def get(item):
        return Setting.__CONFIG[item]
    

    def __getattr__(self,item):
        return Setting.__CONFIG[item]


#Meta class for setting in order to access all the settings statically
class Configuration(metaclass=Setting):
    pass 



