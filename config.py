"""Project settings. Change paths and options here."""

from pathlib import Path

# Folder that contains this file (= the project folder)
PROJECT_ROOT = Path(__file__).resolve().parent

# Default CSV file to visualize
CSV_FILE = PROJECT_ROOT / "S0_R01_01.csv"

# Rename Wireshark CSV columns to short names used in the code
COLUMN_MAP = {
    "No.": "packet_id",
    "Time": "time_sec",
    "Source": "source",
    "Destination": "destination",
    "Protocol": "protocol",
    "Length": "length",
    "RSSI": "rssi",
    "Type/Subtype": "packet_type",
}

# Columns we keep after loading
COLUMNS_TO_KEEP = [
    "packet_id",
    "time_sec",
    "source",
    "destination",
    "length",
    "rssi",
    "packet_type",
]

# Size of each time window for the heatmap and 3D chart (in seconds)
TIME_BIN_SECONDS = 0.5

# Chart shown when you run: python main.py
DEFAULT_VIEW = "dashboard"
