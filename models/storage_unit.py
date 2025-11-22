class StorageUnit:
    def __init__(self, capacity):
        self.capacity = capacity
        self.free_space = capacity

    def occupy_space(self, amount):
        if amount <= self.free_space:
            self.free_space -= amount
            return True
        return False

    def release_space(self, amount):
        self.free_space += amount
        if self.free_space > self.capacity:
            self.free_space = self.capacity

