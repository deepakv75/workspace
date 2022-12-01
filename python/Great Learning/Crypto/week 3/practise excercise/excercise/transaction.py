import secrets
import random


class Transaction:

    def __init__(self):
        self._tx_hash = 0
        self._block = 0
        self._timestamp = ''
        self._index_in_block = 0
        self._input_value = 0
        self._output_value = 0
        self._fee = 0
        self._mined_value = 0
        self._inputs = 0
        self._outputs = 0
        self._tx_coinbase = False
        self._tx_size = 0
        self._tx_Vsize = 0
        self._tx_Weight = 0
        self._tx_Version = 0
        self._Locktime = 0 
        self._tx_inputs = []
        self._tx_outputs = []
        #self._tx_input_structure = {
        #    'tx_index' : 0,
        #    'Amount' : 0,
        #    'Address' : ''
        #}
        #self._tx_outputs_structure = {
        #    'tx_index' : 0,
        #    'Amount' : 0,
        #    'Type' : '',
        #    'Address' : ''
        #}
    
    def __str__(self):
        return f"Input:{self._tx_inputs}\nOutput:{self._tx_outputs}"

    def __repr__(self):
        return self.__str__

    @property
    def tx_hash(self):
        return self._tx_hash

    def create(self, sender_addr, receiver_add, amount):
        tx_input = {}
        tx_input['tx_index'] = 0
        tx_input['Amount'] = amount
        tx_input['Address'] = sender_addr

        tx_output = {}
        tx_output['tx_index'] = 0
        tx_output['Amount'] = amount
        tx_output['Address'] = receiver_add
        tx_output['Type'] = 'likely_not_change'

        self._tx_inputs.append(tx_input)
        self._tx_outputs.append(tx_output)

        self._transaction_hash()


    def _transaction_hash(self):
        self._tx_hash = self._random_string(64)

    def _random_string(self, length):
        return ''.join([str(y) for x in range(64) for y in random.choice('0123456789abcdef')])
        