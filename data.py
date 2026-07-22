"""Load and prepare packet data from the CSV."""

from pathlib import Path

import pandas as pd

from config import COLUMN_MAP, COLUMNS_TO_KEEP, CSV_FILE, TIME_BIN_SECONDS


def load_csv(csv_path=None):
    """
    Read the CSV and rename columns.

    Argument:
        csv_path - path to the CSV file.
                   If None, uses CSV_FILE from config.py.

    Returns:
        A DataFrame with renamed columns (not cleaned yet).
    """
    if csv_path:
        path = Path(csv_path)
    else:
        path = CSV_FILE

    if not path.exists():
        raise FileNotFoundError("CSV not found: " + str(path))

    df = pd.read_csv(path)
    df = df.rename(columns=COLUMN_MAP)
    return df


def clean(df):
    """
    Keep useful columns, fix numbers, drop rows missing time or type.

    Argument:
        df - DataFrame from load_csv().

    Returns:
        Clean DataFrame ready for plotting.
    """
    # Only keep columns that exist in this CSV
    cols = []
    for c in COLUMNS_TO_KEEP:
        if c in df.columns:
            cols.append(c)

    out = df[cols].copy()

    # Make sure time and length are numbers
    out["time_sec"] = pd.to_numeric(out["time_sec"], errors="coerce")
    out["length"] = pd.to_numeric(out["length"], errors="coerce")

    # Drop rows with no time or no packet type
    out = out.dropna(subset=["time_sec", "packet_type"])
    out = out.reset_index(drop=True)
    return out


def type_order(df):
    """
    List packet types from most common to least common.

    Argument:
        df - clean packets DataFrame.

    Returns:
        A list of packet type names, e.g. ["Beacon frame", "Data", ...].
    """
    return df["packet_type"].value_counts().index.tolist()


def add_lanes(df, order):
    """
    Give each packet type a row number (0, 1, 2, ...) for plotting.

    Arguments:
        df    - clean packets DataFrame
        order - list of packet types from type_order()

    Returns:
        DataFrame with a new column called type_lane.
    """
    lanes = {}
    for i, name in enumerate(order):
        lanes[name] = i

    out = df.copy()
    out["type_lane"] = out["packet_type"].map(lanes)
    return out


def add_time_bins(df, seconds=TIME_BIN_SECONDS):
    """
    Group time into fixed windows.

    Example: if seconds=0.5, then time 1.7 becomes bin 1.5.

    Arguments:
        df      - packets DataFrame
        seconds - size of each time window (default from config)

    Returns:
        DataFrame with a new column called time_bin.
    """
    out = df.copy()
    out["time_bin"] = (out["time_sec"] // seconds) * seconds
    return out


def count_by_time_and_type(df):
    """
    Count how many packets of each type appear in each time bin.

    Argument:
        df - DataFrame that already has time_bin and packet_type.

    Returns:
        DataFrame with columns: time_bin, packet_type, count.
    """
    counts = df.groupby(["time_bin", "packet_type"], as_index=False).size()
    counts = counts.rename(columns={"size": "count"})
    return counts


def prepare(csv_path=None):
    """
    Full pipeline: load -> clean -> add lanes -> count.

    Argument:
        csv_path - optional path to a CSV file.

    Returns:
        packets - one row per packet (with type_lane column)
        counts  - packet counts per time bin and type
        order   - list of packet types (most common first)
    """
    raw = load_csv(csv_path)
    packets = clean(raw)
    order = type_order(packets)
    packets = add_lanes(packets, order)
    binned = add_time_bins(packets)
    counts = count_by_time_and_type(binned)
    return packets, counts, order
