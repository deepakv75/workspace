
class Coins(type):

    _total_coins_generated = 0
    _total_coins_limit = 21000000
    _current_reward_limit = 6.5
    _total_coinbase = 0
    
    @staticmethod
    def generate_coins():
        if(Coins._total_coins_generated < Coins._total_coins_limit):
            Coins._total_coinbase = Coins._total_coinbase + Coins._current_reward_limit
            Coins._total_coins_generated = Coins._total_coins_generated + Coins._current_reward_limit     

    @staticmethod
    def get(item):
        return vars(Coins)['_'+item]

    def __getattr__(self,item):
        return vars(Coins)['_'+item]


#Meta class for setting in order to access all the settings statically
class Bitcoins(metaclass=Coins):
    pass 

#Bitcoins.generate_coins()
#Bitcoins.generate_coins()
#Bitcoins.generate_coins()
#print(Bitcoins.total_coins_generated)
#print(Bitcoins.get('total_coins_generated'))