# main.py
from controller.logimaster import LogiMaster
from models.package import Package
from algorithms.cargo_backtracking import can_fit_packages

def add_package():
    tracking_id = input("Enter Tracking ID: ").strip()
    try:
        size = int(input("Enter Package Size (integer): ").strip())
    except ValueError:
        print("Invalid size — must be integer.")
        return None
    destination = input("Enter Destination: ").strip()
    return Package(tracking_id, size, destination)

def show_bins(system):
    print("\n---- AVAILABLE BINS ----")
    for b in system.bin_inventory:
        print(f"Bin {b.bin_id} | Capacity: {b.capacity} | Free: {b.free_space} | Location: {b.location_code}")
    print("------------------------\n")

def show_queue(system):
    # The stdlib Queue doesn't expose items; we'll print approximate info
    import queue
    q = system.conveyor_queue
    print("\n---- QUEUE STATUS ----")
    try:
        # Only safe peek: transfer items to temp list and put them back
        temp = []
        while True:
            pkg = q.get_nowait()
            temp.append(pkg)
    except queue.Empty:
        pass

    if not temp:
        print("Queue is empty.")
    else:
        for idx, pkg in enumerate(temp, start=1):
            print(f"{idx}. {pkg}")
    # put them back
    for pkg in temp:
        q.put(pkg)
    print("----------------------\n")

def assign_package(system, package):
    print(f"\nAssigning package {package.tracking_id} ...")
    ok = system.assign_package_to_bin(package)
    if ok:
        print("Assignment recorded in DB.")
    else:
        print("Assignment failed.")
    print()

def load_truck(system, package):
    system.load_truck(package)

def rollback(system):
    system.rollback_load()

def show_logs(system):
    rows = system.db.fetch("SELECT tracking_id, bin_id, timestamp, status FROM shipment_logs ORDER BY timestamp;")
    print("\n---- SHIPMENT LOGS ----")
    if not rows:
        print("No logs yet.")
    else:
        for row in rows:
            print(row)
    print("------------------------\n")

def fragile_shipment_demo():
    print("\nEnter sizes of fragile packages (comma separated, e.g. 5,10,8):")
    raw = input("Sizes: ").strip()
    try:
        sizes = [int(x.strip()) for x in raw.split(",") if x.strip() != ""]
    except ValueError:
        print("Invalid sizes. Use integers separated by commas.")
        return

    try:
        capacity = int(input("Enter truck remaining capacity (integer): ").strip())
    except ValueError:
        print("Invalid capacity — must be integer.")
        return

    class TempPackage:
        def __init__(self, size):
            self.size = size

    packages = [TempPackage(s) for s in sizes]

    print("\nChecking if fragile items can fit together...")
    if can_fit_packages(packages, capacity):
        print("✔ YES — Fragile set can be shipped together.\n")
    else:
        print("❌ NO — They cannot fit together.\n")

def main():
    system = LogiMaster()
    system.load_bins_from_db()
    print("📦 Bins loaded:", len(system.bin_inventory))

    while True:
        print("""
=========== LOGISTECH WAREHOUSE SYSTEM ===========
1. Add New Package
2. Show All Bins
3. Show Queue
4. Assign Package to Best-Fit Bin (dequeue)
5. Load Package to Truck (dequeue -> stack)
6. Rollback Last Loaded Package
7. Fragile Shipment Check (Backtracking)
8. Show Shipment Logs
9. Exit
===================================================
""")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            pkg = add_package()
            if pkg:
                system.enqueue_package(pkg)
                print(f"\n✔ Package {pkg.tracking_id} added to queue.\n")

        elif choice == "2":
            show_bins(system)

        elif choice == "3":
            show_queue(system)

        elif choice == "4":
            if system.conveyor_queue.empty():
                print("\n❌ No packages in queue!\n")
            else:
                package = system.conveyor_queue.get()
                assign_package(system, package)

        elif choice == "5":
            if system.conveyor_queue.empty():
                print("\n❌ No packages to load!\n")
            else:
                package = system.conveyor_queue.get()
                load_truck(system, package)

        elif choice == "6":
            rollback(system)

        elif choice == "7":
            fragile_shipment_demo()

        elif choice == "8":
            show_logs(system)

        elif choice == "9":
            print("Exiting system...")
            break

        else:
            print("Invalid option! Try again.")

if __name__ == "__main__":
    main()
