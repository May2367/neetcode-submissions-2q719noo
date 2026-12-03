class LRUCache:

    class Node:
        def __init__(self, key, data, prev, next_node):
            self.key = key
            self.data = data
            self.prev = prev
            self.next_node = next_node

    def __init__(self, capacity: int):
        self.hash_set = {}
        self.head = None
        self.tail = None
        self.capacity = capacity
        self.count = 0

    def get(self, key: int) -> int:
        if key in self.hash_set:
            temp = self.hash_set[key]

            if temp == self.tail:
                return temp.data

            if temp != self.head:
                temp.prev.next_node = temp.next_node
                temp.next_node.prev = temp.prev
            else:
                self.head = self.head.next_node
                if self.head:
                    self.head.prev = None
                temp.next_node = None

            temp.prev = self.tail
            self.tail.next_node = temp
            temp.next_node = None
            self.tail = temp
            
            return temp.data
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.hash_set:
            temp = self.hash_set[key]
            temp.data = value

            if temp == self.tail:
                return

            if temp != self.head:
                temp.prev.next_node = temp.next_node
                temp.next_node.prev = temp.prev
            else:
                self.head = self.head.next_node
                if self.head:
                    self.head.prev = None
                temp.next_node = None

            temp.prev = self.tail
            self.tail.next_node = temp
            temp.next_node = None
            self.tail = temp
        else:
            if self.count == self.capacity:
                self.hash_set.pop(self.head.key)

                self.head = self.head.next_node
                if self.head:
                    self.head.prev = None

                self.count -= 1

                if self.count == 0:
                    self.tail = None
            
            new_node = self.Node(key, value, self.tail, None)

            if self.tail:
                self.tail.next_node = new_node

            self.hash_set[key] = new_node
            self.tail = new_node
            self.count += 1

            if self.count == 1:
                self.head = new_node

# O(1) average get and put, O(capacity) space
