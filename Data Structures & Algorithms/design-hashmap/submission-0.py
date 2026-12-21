class MyHashMap:

    def __init__(self):
        self.hashmap = []

    def put(self, key: int, value: int) -> None:
        for pair in self.hashmap:
            if key == pair[0]:
                pair[0], pair[1] = key, value
                break
        else:
            self.hashmap.append([key, value])

    def get(self, key: int) -> int:
        for pair in self.hashmap:
            if key == pair[0]:
                return pair[1]
        return -1

    def remove(self, key: int) -> None:
        for idx, pair in enumerate(self.hashmap):
            if key == pair[0]:
                self.hashmap.pop(idx)


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)