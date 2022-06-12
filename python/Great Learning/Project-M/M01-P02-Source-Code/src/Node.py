import copy
import random
import math
import os
import json

from VirtualNodeMap import VirtualNodeMap


class Node:
    def __init__(self, name, TOTAL_VIRTUAL_NODES, vnode_map=None):
        self._name = name
        self._node_dict = {}
        self._data_store = {}
        self._vnode_map = vnode_map
        self._TOTAL_VIRTUAL_NODES = TOTAL_VIRTUAL_NODES

    def __str__(self):
        return f'Node: {self.name}, Number of Stored Keys: {len(self._data_store)}'

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        self._name = name

    @property
    def node_names(self):
        return list(self._node_dict.keys())

    
    # For a masterless data fetch, any key can be requested from any Node
    # The Node should return the value directly if it has the ownership
    # Otherwise it should find the Node with ownership and act as a proxy to get data from 
    # that node and return to the client
    def get_data(self, key):
        
        # Problem statement 2.a
        # Update this function to return value from local store if exists (assuming it's the owner)
        # Otherwise it should find the owner using get_assigned_node function in _vnode_map
        # and use get_data in that node to return the value
        node_name = self._vnode_map.get_assigned_node(key)
        if(node_name == self._name):
           return self._data_store[key]
        else:
            return self._node_dict[node_name].get_data(key)



    # For a masterless data save/update, any key update can be sent to any Node
    # This node should find the Node with ownership and act as a proxy to set data in 
    # that node
    # Please note that 'force' flag overrides this behaviour
    # 'force' will be used during rebalancing in node addition/deletion
    # This is so that data can be saved first before vnode map update
    def set_data(self, key, value, force=False):
        if (force):
            self._data_store[key] = copy.deepcopy(value)
        else:
            
            # Problem statement 2.b
            # Update this else section to find the owner using get_assigned_node function in _vnode_map
            # and set the value in the correct node. Use direct assignment if its the current node
            # or call set_data in the remote note otherwise
            node_name = self._vnode_map.get_assigned_node(key)
            if(node_name == self._name):
                self._data_store[key] = copy.deepcopy(value)
            else:
                self._node_dict[node_name].set_data(key, value)

    def remove_data(self, key):
        return self._data_store.pop(key, 'Key not found')

    def get_keys(self):
        return self._data_store.keys()

    # This updates the nodes information by doing a new copy
    # However actual node instances are retained to be the same
    def populate_nodes(self, new_node_dict):
        self._node_dict = {}
        for node_name in new_node_dict:
            self._node_dict[node_name] = new_node_dict[node_name]

    def add_node_to_mapping(self, new_node_name, new_node):
        self._node_dict[new_node_name] = new_node
    
    # This clones a complete instance copy for the VirtualNodeMap class to be used in other nodes    
    def clone_vnode_map(self):
        return copy.deepcopy(self._vnode_map)

    # This is triggered in the initial node to actually create a randomized virtual node mapping
    def initialize_vnode_map(self, node_names):
        self._vnode_map = VirtualNodeMap(node_names, self._TOTAL_VIRTUAL_NODES)
        self._vnode_map.populate_map()

    # This changes the mapping of a particular vnode to a new node
    def set_vnode_map_entry(self, vnode, node_name):
        self._vnode_map.set_new_assigned_node(vnode, node_name)

    # Transfers the keys to the new target node, one vnode at a time
    # Each vnode key in the transfer_dict has a dictionary as value
    # which includes a list of keys to transfer, and the target node name
    # Each vnode's mapping change is broadcasted to all the nodes to change
    # after all the relevant keys have been sent to the new owner
    def transfer_keys(self, transfer_dict):
        for vnode, transfer_data in transfer_dict.items():
            target_node_name = transfer_data['target_node']
            target_node = self._node_dict[target_node_name]

            # Transfer all keys for a vnode and remove them from the existing node
            for key in transfer_data['keys']:
                target_node.set_data(key, self._data_store[key], True)
                entry = self.remove_data(key)

            # Update virtual node maps for everyone
            for node in self._node_dict.values():
                node.set_vnode_map_entry(vnode, target_node_name)

    # Called on each node when a new node is added
    # It selects a part of its vnode set to assign to the new node
    # It then creates the transfer_dict for keys from the to-be transferred vnodes
    def add_new_node(self, new_node_name, new_node):
        local_vnode_list = []
        self.add_node_to_mapping(new_node_name, new_node)
        
        # Problem statement 3.a
        # Finds all vnodes mapped to this node and shuffles them
        # Implement this logic and store in local_vnode_list        
        local_vnode_list = [key  for (key, value) in self._vnode_map.vnode_map.items() if value == self._name]
        random.shuffle(local_vnode_list)
        
        # Prepares to select proportional vnodes and their corresponding keys to transfer
        transfer_slice = round(len(local_vnode_list) / len(self._node_dict))
        local_vnode_slice = local_vnode_list[0:transfer_slice]

        transfer_dict = {}

        # Problem statement 3.b
        # Loop over all keys and create the transfer dict structure
        # Only the relevant keys from vnodes in the local_vnode_slice should be considered
        # An example of the structure will look like:
        # transfer_dict{
        #               23: {'target_node': <new_node_name>, 'keys': [<user id list>]}
        #               96: {'target_node': <new_node_name>, 'keys': [<user id list>]}
        #               ...
        #                }
        # Here 23 and 96 are examples of vnode ids
        for vnode_id in local_vnode_slice:
            transfer_dict[vnode_id]={'target_node' : new_node_name, 'keys': []}
 
        for key in self.get_keys():
            vnode_id=key % self._TOTAL_VIRTUAL_NODES
            if (vnode_id in local_vnode_slice):
                transfer_dict[vnode_id]['keys'].append(key)

        # Transfer the remapped keys to the new node
        self.transfer_keys(transfer_dict)
        self.print_vnodes_and_keys_trasfered(transfer_dict,"Adding_Node",True)


    # Called on the to-be removed node
    # Transfers all the content of the node to be deleted
    # by transferring approximately equally among the rest
    def remove_current_node(self, new_node_dict):
        local_vnode_list = []
        self.populate_nodes(new_node_dict)

        # Problem statement 4.a
        # Finds all vnodes mapped to this node and shuffles them
        # Implement this logic and store in local_vnode_list
        local_vnode_list = [key  for (key, value) in self._vnode_map.vnode_map.items() if value == self._name]
        random.shuffle(local_vnode_list)        

        # Prepares to map all vnodes proportionally and their corresponding keys for transfer
        assigned_node_list = list(self._node_dict.keys()) * math.ceil(len(local_vnode_list) / len(self._node_dict))
        assigned_node_list = assigned_node_list[:len(local_vnode_list)]
        transfer_node_mapping = dict(zip(local_vnode_list, assigned_node_list))

        transfer_dict = {}

        # Problem statement 4.b
        # Loop over all keys and create the transfer dict structure
        # An example of the structure will look like:
        # transfer_dict{
        #               23: {'target_node': <nodeA>, 'keys': [<user id list>]}
        #               96: {'target_node': <nodeB>, 'keys': [<user id list>]}
        #               ...
        #                }
        # Here 23 and 96 are examples of vnode ids        
        for vnode_id in transfer_node_mapping:
            transfer_dict[vnode_id]={'target_node' : transfer_node_mapping[vnode_id], 'keys': []}

        for key in self.get_keys():
            vnode_id=key % self._TOTAL_VIRTUAL_NODES
            if (vnode_id in transfer_node_mapping):
                transfer_dict[vnode_id]['keys'].append(key)
                
        # Transfer the remapped keys to the extra nodes
        self.transfer_keys(transfer_dict)
        self.print_vnodes_and_keys_trasfered(transfer_dict,"Removing_Node",True)
     

        # Finally updates the node mappings in all remaining nodes to remove the deleted node
        for node in self._node_dict.values():
            node.populate_nodes(new_node_dict)


    def print_vnodes_and_keys_trasfered(self,transfer_dict,eventname,file=False):
        if(file):
            file = open("VirtualNodeMap_After_"+eventname+"_keys.tmp", "a")
            file.write(f"\nVirtualNodes and Keys trasfered from Node {self._name}:")
            file.write("\n{")
            for vnode, transfer_data in sorted(transfer_dict.items()):
                file.write("\n {:>3}:".format(str(vnode))+" {\n")
                file.write(" {:>20}:".format("target_node: ")+transfer_data["target_node"]+",\n")
                keys=json.dumps(transfer_data["keys"])
                file.write(" {:>12}:".format("keys ")+keys)
                file.write("\n {:>6}".format("}"))
            file.write("\n}\n\n")
            file.close()
        else:
            print(f"\nVirtualNodes and Keys trasfered from Node {self._name}:")
            print("\n{")
            for vnode, transfer_data in sorted(transfer_dict.items()):
                print("\n {:>3}:".format(str(vnode))+" {")
                print(" {:>20}:".format("target_node: ")+transfer_data["target_node"]+",")
                keys=json.dumps(transfer_data["keys"])
                print(" {:>12}:".format("keys ")+keys)
                print(" {:>6}".format("}"))
            print("}\n")
    

     


    # This will write the whole vnode map in the files or print it on the screen
    # Requires eventname and file=True in case of writing to the file and file=False
    # in case of priting on the screen
    def print_vnode_map(self,eventname,file=False):
        vnode_map=copy.deepcopy(self._vnode_map)
        if(file):
            file = open("VirtualNodeMap_After_"+eventname+".tmp", "a")
            print(f"\nWriting VirtualNodeMapping After '{eventname}' To File.... \n",os.path.abspath(file.name),"\n\n")
            file.write(f"[-----VirtualNodeMap_After_{eventname}-----]\n")
            file.write("{\n")
            [file.write(" {:>3}: '{}'\n".format(key,value)) for key, value in sorted(vnode_map.vnode_map.items())]
            file.write("}\n")
            #[file.write(f"\t<3{key}: {value}\n") for key, value in vnode_map.vnode_map.items()]
            #file.write(json.dumps(vnode_map.vnode_map, indent = 3))
            file.write(f"\n\n[-----Total_VirtualNodes_Belong_To_Node_After_{eventname}-----]\n")
            file.write("{\n")
            [file.write(" {}: '{}'\n".format(key,value)) for key, value in sorted(vnode_map.get_vnode_count().items())]
            file.write("}\n")
            #file.write(json.dumps(vnode_map.get_vnode_count().items(), indent = 3))
            file.close()
            data1 = data2 = ""
            file1="VirtualNodeMap_After_"+eventname+"_keys.tmp"
            if os.path.exists(file1):
                with open(file1) as fp:
                    data1 = fp.read()
                os.remove(file1)
            file2="VirtualNodeMap_After_"+eventname+".tmp"
            if os.path.exists(file2):
                with open(file2) as fp:
                    data2 = fp.read()
                os.remove(file2)
            data2 += "\n"
            data2 += data1

            file3="VirtualNodeMap_After_"+eventname+".txt"
            with open (file3, 'w') as fp:
                fp.write(data2)

        else:
            print(f"Printing VirtualNodeMapping After '{eventname}'.....")
            print(f"[-----VirtualNodeMap_After_{eventname}'-----]")
            print("{")
            [print(" {:>3}: '{}'".format(key,value)) for key, value in vnode_map.vnode_map.items()]
            print("}\n")
            #[print(f"\t<3{key}: {value}\n") for key, value in vnode_map.vnode_map.items()]
            #print(json.dumps(vnode_map.vnode_map, indent = 3))
            print(f"\n[-----Total_VirtualNodes_Belong_To_Node_After_{eventname}-----]")
            print("{")
            [print(" {}: '{}'".format(key,value)) for key, value in vnode_map.get_vnode_count().items()]
            print("}\n")
