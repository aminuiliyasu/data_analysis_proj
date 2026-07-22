"""
Run the project:
    python main.py
    python main.py --view timeline
    python main.py --view heatmap
    python main.py --view 3d
"""

import argparse
from pathlib import Path

from config import CSV_FILE, DEFAULT_VIEW
from data import prepare
from visualization.dashboard import make_dashboard
from visualization.timeline import make_timeline
from visualization.heatmap import make_heatmap
from visualization.counts_3d import make_counts_3d


def view_dashboard(packets, counts, order):
    return make_dashboard(packets, counts, order)


def view_timeline(packets, counts, order):
    # counts is not used for the timeline
    return make_timeline(packets, order)


def view_heatmap(packets, counts, order):
    # packets is not used for the heatmap
    return make_heatmap(counts, order)


def view_3d(packets, counts, order):
    # packets is not used for the 3D chart
    return make_counts_3d(counts, order)


# Map view name -> function that builds the chart
VIEWS = {
    "dashboard": view_dashboard,
    "timeline": view_timeline,
    "heatmap": view_heatmap,
    "3d": view_3d,
}


def main():
    """Read command-line options, prepare data, open the chart."""
    parser = argparse.ArgumentParser(
        description="Visualize packet Type/Subtype over time."
    )
    parser.add_argument(
        "--csv",
        type=Path,
        default=CSV_FILE,
        help="CSV file path",
    )
    parser.add_argument(
        "--view",
        choices=list(VIEWS.keys()),
        default=DEFAULT_VIEW,
        help="Chart to show: dashboard, timeline, heatmap, or 3d",
    )
    args = parser.parse_args()

    packets, counts, order = prepare(args.csv)

    print("Loaded " + str(len(packets)) + " packets from " + args.csv.name)
    print(packets["packet_type"].value_counts().to_string())
    print("")
    print("Opening: " + args.view)

    chart_function = VIEWS[args.view]
    fig = chart_function(packets, counts, order)
    fig.show()


if __name__ == "__main__":
    main()
