import random
import math

# Stores the vnode to node mapping
# Composed within a node so that every node has its own vnode mapping
class VirtualNodeMap:
    def __init__(self, node_names, TOTAL_VIRTUAL_NODES):
        self._vnode_map = {}
        self._node_names = node_names
        self._TOTAL_VIRTUAL_NODES = TOTAL_VIRTUAL_NODES

    @property
    def vnode_map(self):
        return self._vnode_map

    @property
    def node_names(self):
        return self._node_names

    # Populates the Virtual Node Nap, given the set of Node names.
    # Creates a mapping of Virtual Node to corresponding assigned physical Node
    def populate_map(self):

        # Problem statement 1
        # Generate a dict of vnode ids (0 to (TOTAL_VIRTUAL_NODES - 1) mapped randomly 
        # but equally (as far as maths permits) to node names
        #-------Apporach 1 Using Modulo--------#
        vnode_list=list(range(0,self._TOTAL_VIRTUAL_NODES))
        random.shuffle(vnode_list)
        for vnode in vnode_list:
            node = vnode % len(self._node_names)
            self._vnode_map[vnode]=self._node_names[node]

        #-------Apporach 2 Using Modulo--------#
        '''
        for vnode in range(0,self._TOTAL_VIRTUAL_NODES):
            node = vnode % len(self._node_names)
            self._vnode_map[vnode]=self._node_names[node]
        '''
        
        #-------Apporach 3 Using random shuffle--------#
        '''
        vnode_list=list(range(0,self._TOTAL_VIRTUAL_NODES))
        random.shuffle(vnode_list)
        node_id=0
        node_names_len=len(self._node_names)
        for vnode in vnode_list:
           if(node_id<node_names_len):
                self._vnode_map[vnode]=self._node_names[node_id]
                node_id+=1
                if(node_id==node_names_len):
                    node_id=0
        '''

    # Return the vnode name mapped to a particular vnode
    def get_node_for_vnode(self, vnode):
        return self._vnode_map[vnode]

    # Returns the vnode name where a particular key is stored
    # It finds the vnode for the key through modulo mapping, and then looks up the physical node
    def get_assigned_node(self, key):
        vnode = key % self._TOTAL_VIRTUAL_NODES
        return self._vnode_map[vnode]

    # Assign a new node name as mapping for a particular vnode
    # This is useful when vnodes are remapped during node addition or removal
    def set_new_assigned_node(self, vnode, new_node_name):
        self._vnode_map[vnode] = new_node_name

    #Returns the total vnodes assigned to a particular nodes
    #This is just to cross check the near equal assigning of vnodes
    def get_vnode_count(self):
        vnode_count={}
        for key,value in self._vnode_map.items():
            if (value in vnode_count):
                vnode_count[value]+=1
            else:
                vnode_count[value]=1
        return vnode_count