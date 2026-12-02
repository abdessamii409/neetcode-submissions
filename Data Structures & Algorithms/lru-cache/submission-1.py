class Node:
    def __init__(self, dict_key, value, infront=None, behind=None):
        self.dict_key = dict_key
        self.value = value
        self.infront = infront
        self.behind = behind

class LRUCache:

    def __init__(self, capacity: int):
        self._capacity = capacity
        self._cache = {}
        self._head = None
        self._tail = None
        

    def get(self, key: int) -> int:
        if key in self._cache:
            self.move_to_head(self._cache[key])
            return self._cache[key].value
        return -1

    def put(self, key: int, value: int) -> None:
        if len(self._cache)==0:
            self._head= Node(key,value)
            self._tail= self._head
            self._cache[key]=self._head
        else:
            if key not in self._cache:
                new_node = Node(key, value)
                new_node.behind=self._head
                new_node.behind.infront=new_node
                self._head= new_node
                self._cache[key]=new_node
            else:
                node = self._cache[key]
                node.value=value
                self.move_to_head(node)
            if len(self._cache)>self._capacity:
                del self._cache[self._tail.dict_key]
                self._tail.infront.behind = None
                self._tail = self._tail.infront

    def move_to_head(self,node):
        if node is self._head:
            return
        if node is self._tail:
            node.infront.behind = None
            self._tail = node.infront
        else:
            node.infront.behind=node.behind
            node.behind.infront=node.infront
        node.behind=self._head
        self._head.infront=node
        self._head=node
        node.infront=None
