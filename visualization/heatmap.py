"""Heatmap: packet counts per time window and type."""

import plotly.express as px

from visualization.style import COLORBAR, MARGIN, X_AXIS, Y_AXIS, short_labels


def count_table(counts, order):
    """
    Turn counts into a table for the heatmap.

    Rows = packet types, columns = time bins, values = count.

    Arguments:
        counts - DataFrame with time_bin, packet_type, count
        order  - list of packet types

    Returns:
        A pivoted table (DataFrame) with short row labels.
    """
    table = counts.pivot(
        index="packet_type",
        columns="time_bin",
        values="count",
    )
    table = table.fillna(0)
    table = table.reindex(order)
    table.index = short_labels(order)
    return table


def make_heatmap(counts, order):
    """
    Build a heatmap chart.

    Arguments:
        counts - DataFrame with time_bin, packet_type, count
        order  - list of packet types

    Returns:
        A Plotly figure.
    """
    table = count_table(counts, order)

    fig = px.imshow(
        table,
        aspect="auto",
        color_continuous_scale="Blues",
        labels=dict(color="Count"),
    )

    fig.update_layout(
        title=dict(text="Activity heatmap - darker = more packets", x=0.5),
        height=300 + 38 * len(order),
        margin=MARGIN,
        xaxis=X_AXIS,
        yaxis=Y_AXIS,
        coloraxis_colorbar=COLORBAR,
    )
    return fig
