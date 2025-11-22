# controller/logimaster.py
from queue import Queue
from db.database import Database
from algorithms.binary_search import find_best_fit_bin

class LogiMaster:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(LogiMaster, cls).__new__(cls)
        return cls._instance

    def __init__(self):
        if hasattr(self, "initialized"):
            return
        self.bin_inventory = []       # sorted list of StorageBin
        self.conveyor_queue = Queue() # FIFO
        self.loading_stack = []       # LIFO
        self.db = Database()
        self.initialized = True

    def load_bins_from_db(self):
        """
        Load bins from DB into self.bin_inventory and sort by capacity.
        """
        rows = self.db.fetch("SELECT bin_id, capacity, location_code FROM bins")
        from models.storage_bin import StorageBin
        self.bin_inventory = []
        for row in rows:
            bin_id, capacity, location = row
            self.bin_inventory.append(StorageBin(bin_id, capacity, location))
        self.bin_inventory.sort()

    def assign_package_to_bin(self, package):
        """
        Find best-fit bin, occupy space, and log to DB.
        Uses explicit transaction methods on Database to ensure consistency.
        """
        bin_obj = find_best_fit_bin(self.bin_inventory, package.size)
        if not bin_obj:
            print("❌ No suitable bin found for package", package)
            return False

        # occupy in-memory first
        if not bin_obj.occupy_space(package.size):
            print("❌ Bin found but insufficient free space:", bin_obj)
            return False

        # attempt DB write; roll back in-memory if it fails
        try:
            # explicit transaction
            self.db.begin()
            self.db.execute(
                "INSERT INTO shipment_logs (tracking_id, bin_id, status) VALUES (?, ?, ?)",
                (package.tracking_id, bin_obj.bin_id, "BIN_ASSIGNED")
            )
            self.db.commit()
        except Exception as e:
            try:
                self.db.rollback()
            except Exception:
                pass
            bin_obj.release_space(package.size)
            print("❌ DB write failed, rolled back bin occupation:", e)
            return False

        print(f"✔ Assigned {package} → Bin {bin_obj.bin_id}")
        return True

    def enqueue_package(self, package):
        self.conveyor_queue.put(package)

    def load_truck(self, package):
        self.loading_stack.append(package)
        print(f"📦 Loaded onto truck: {package}")

    def rollback_load(self):
        if not self.loading_stack:
            print("↩ No package to rollback.")
            return None
        removed = self.loading_stack.pop()
        print(f"↩ Rolled back: {removed}")
        return removed
