CREATE TABLE IF NOT EXISTS shipment_logs (
    tracking_id TEXT,
    bin_id INTEGER,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    status TEXT
);

CREATE TABLE IF NOT EXISTS bins (
    bin_id INTEGER PRIMARY KEY,
    capacity INTEGER,
    location_code TEXT
);



