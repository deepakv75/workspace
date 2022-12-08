import hashlib
import json
from datetime import datetime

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
        self._signature = ''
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
        return f"Input:{self._tx_inputs}\nOutput:{self._tx_outputs}\nsignature:{self._signature}"

    def __repr__(self):
        return self.__str__()

    @property
    def tx_hash(self):
        return self._tx_hash

    @property
    def signature(self):
        return self._signature

    @signature.setter
    def signature(self, s):
        self._signature = s

    @property
    def sender_addr(self):
        return self._tx_inputs[0]['Address']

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

        self._timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        self._tx_inputs.append(tx_input)
        self._tx_outputs.append(tx_output)

        self._inputs = len(self._tx_inputs)
        self._outputs = len(self._tx_outputs)
        
        for tx_input in self._tx_inputs:
            self._input_value = self._input_value + tx_input['Amount']

        for tx_output in self._tx_outputs:
            self._output_value = self._output_value + tx_output['Amount']

        self._tx_hash=self._transaction_hash(self.get_transaction_content())
        

    def _transaction_hash(self, transaction_content):
        tx_ID=hashlib.sha256(json.dumps(transaction_content).encode('utf-8')).digest()
        tx_ID=hashlib.sha256(tx_ID).hexdigest()
        return tx_ID

    def get_transaction_content(self):
        transaction_content = {}
        attrs = vars(self)
        for (key,value) in attrs.items():
            if (key != "_signature"):
                    transaction_content [key] = value
        return transaction_content

   