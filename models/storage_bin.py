from models.storage_unit import StorageUnit

class StorageBin(StorageUnit):
    def __init__(self, bin_id, capacity, location_code):
        super().__init__(capacity)
        self.bin_id = bin_id
        self.location_code = location_code

    def __lt__(self, other):
        return self.capacity < other.capacity

    def __repr__(self):
        return f"StorageBin(id={self.bin_id}, cap={self.capacity}, location={self.location_code})"

