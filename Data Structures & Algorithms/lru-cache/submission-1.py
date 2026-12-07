class Node:
    def __init__(self, key=0, val=0, next=None, prev=None):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev
class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {} # key to node map
        self.left, self.right = Node(), Node()
        self.left.next, self.right.prev = self.right, self.left
    
    def remove(self, node):
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev

    def insert(self, node):
        prev, nxt = self.right.prev, self.right
        prev.next = node
        nxt.prev = node
        node.next = nxt
        node.prev = prev

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        return -1
    
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])

        if len(self.cache) > self.cap:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]

    """
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.lru_map = collections.OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.lru_map:
            return -1
        self.lru_map.move_to_end(key)
        return self.lru_map[key]

    def put(self, key: int, value: int) -> None:
        if key in self.lru_map:
            self.lru_map.move_to_end(key)
        self.lru_map[key] = value
        if len(self.lru_map) > self.capacity:
            self.lru_map.popitem(last=False)
    """