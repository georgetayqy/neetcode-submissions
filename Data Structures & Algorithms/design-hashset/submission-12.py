class MyHashSet:
    def __init__(self):
        self.bucket_size = 11
        self.buckets = [[] for i in range(self.bucket_size)]
    
    def hash(self, key: int) -> int:
        return key % self.bucket_size

    def add(self, key: int) -> None:
        if not self.contains(key):
            self.buckets[self.hash(key)].append(key)

    def remove(self, key: int) -> None:
        if self.contains(key):
            self.buckets[self.hash(key)].remove(key)

    def contains(self, key: int) -> bool:
        bucket = self.buckets[self.hash(key)]
        if not bucket:
            return False
        elif len(bucket) == 1 and bucket[0] == key:
            return True
        else:
            for k in bucket:
                if k == key:
                    return True
        
        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)