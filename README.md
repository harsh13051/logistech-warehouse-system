# LogisTech – Automated Warehouse Management System

LogisTech is a backend-driven warehouse orchestration system designed to automate real-world storage optimization, package handling, truck loading, and inventory auditing using efficient algorithms, data structures, and SQL persistence.

This project demonstrates **DSA + OOP + System Design + Database + CLI interaction** — all in one place.  
Perfect for submission and placements (Nolean Edutech Pvt Ltd).

---

## Problem Statement

Modern e-commerce warehouses process thousands of packages every hour. Without automation:

- Space is wasted  
- Fragile items get damaged  
- Truck loading becomes inefficient  
- Shipment logs can be lost  
- Incorrect bin assignment causes operational delays  

LogisTech solves all these problems using an intelligent backend orchestration engine.

---

# System Requirements Solved by LogisTech

### 1. Singleton "Control Tower"
A single global controller manages bins, queue, stack, and DB — avoiding inconsistent state.

### 2. FIFO Conveyor Belt Queue
Packages are processed in the exact order they arrive.

### 3. LIFO Truck Loading Stack
Simulates real-world loading:
- Last item loaded is the first to unload  
- Supports rollback (undo last loaded package)

### 4. Best-Fit Bin Selection (Binary Search)
Efficiently finds the smallest bin that can fit a package in **O(log n)** time.

### 5. Fragile Shipment Planner (Backtracking)
Determines if a set of fragile packages can fit together in the remaining truck capacity.

### 6. SQLite Persistence (Audit Logs)
Every assignment is stored in the database:
- Crash-safe  
- Persistent  
- Replayable logs  

---

# System Architecture

                 ┌────────────────────────────┐
                 │     LogiMaster (Singleton)  │
                 └──────────────┬──────────────┘
                                │
 ┌──────────────────────────────┼─────────────────────────────┐
 │                              │                             │
┌──────────────┐ ┌────────────────┐ ┌────────────────────┐
│ FIFO Queue │ │ LIFO Stack │ │ SQLite Database │
│ (Conveyor) │ │ (Truck Loader) │ │ (shipment_logs) │
└──────────────┘ └────────────────┘ └────────────────────┘
│
┌────────────────────────┐
│ Binary Search (Best-Fit)│
└────────────────────────┘
│
┌────────────────────────┐
│ Backtracking Algorithm │
└────────────────────────┘


---

# Features Implemented

### ✔ Singleton Controller  
Central brain of the warehouse.

### ✔ FIFO Queue for Intake  
Ensures first-come-first-serve processing.

### ✔ LIFO Stack for Truck Loading  
Supports rollback (undo last loaded package).

### ✔ Binary Search Best-Fit  
Efficient bin selection from sorted list.

### ✔ Backtracking Algorithm  
Finds valid fragile shipment combinations based on capacity constraints.

### ✔ SQLite Logging  
Every package/bin assignment stored persistently.

### ✔ Interactive CLI Application  
User-friendly menu to perform all operations.

---

# Project Structure

LogisTech Automated Warehouse System/
│── algorithms/
│ ├── binary_search.py
│ ├── cargo_backtracking.py
│── controller/
│ ├── logimaster.py
│── db/
│ ├── database.py
│ ├── schema.sql
│── models/
│ ├── storage_unit.py
│ ├── storage_bin.py
│ ├── package.py
│── test/
│ ├── test_core.py
│── main.py
│── README.md



---

# Technologies Used

- Python 3  
- SQLite3  
- Data Structures  
  - Queue (FIFO)  
  - Stack (LIFO)  
  - Binary Search  
  - Backtracking  
- OOP (Classes, Inheritance, Singleton Pattern)  
- CLI Application  
- Unit Testing (pytest)

---
