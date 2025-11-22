# tests/test_core.py
import os
import sqlite3
import tempfile
from controller.logimaster import LogiMaster
from models.package import Package
from algorithms.binary_search import find_best_fit_bin
from algorithms.cargo_backtracking import find_subset_for_capacity, can_fit_all_packages
from models.storage_bin import StorageBin

def test_binary_search():
    bins = [StorageBin(1,5,"A"), StorageBin(2,10,"B"), StorageBin(3,15,"C"), StorageBin(4,50,"D")]
    bins.sort()
    best = find_best_fit_bin(bins, 12)
    assert best.capacity == 15

def test_backtracking_subset():
    sizes = [20, 30, 10]
    # capacity 60 should return subset summing to 60 (20+30+10) or similar
    subset = find_subset_for_capacity(sizes, 60)
    assert subset is not None
    assert sum(subset) <= 60

def test_can_fit_all():
    assert can_fit_all_packages([5,10,8], 25) == True
    assert can_fit_all_packages([5,10,20], 30) == False

def test_assign_and_db(tmp_path):
    # create a temp db to avoid touching your real db
    db_file = tmp_path / "test.db"
    from db.database import Database
    db = Database(str(db_file))
    # create schema
    db.execute("""CREATE TABLE IF NOT EXISTS shipment_logs (
                    tracking_id TEXT,
                    bin_id INTEGER,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                    status TEXT);""")
    db.execute("""CREATE TABLE IF NOT EXISTS bins (
                    bin_id INTEGER PRIMARY KEY,
                    capacity INTEGER,
                    location_code TEXT);""")
    # insert sample bin
    db.execute("INSERT INTO bins (bin_id, capacity, location_code) VALUES (1,50,'A1');")
    # monkeypatch LogiMaster to use this db file
    lm = LogiMaster()
    lm.db = db
    lm.load_bins_from_db()
    p = Package("T123", 30, "Nowhere")
    ok = lm.assign_package_to_bin(p)
    assert ok is True
    rows = lm.db.fetch("SELECT * FROM shipment_logs;")
    assert len(rows) == 1
