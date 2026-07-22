"""2D timeline: one dot per packet, one row per type."""

import plotly.express as px

from visualization.style import LEGEND, MARGIN, X_AXIS, Y_AXIS, short_labels, type_colors


def make_timeline(packets, order):
    """
    Build a timeline chart.

    Arguments:
        packets - DataFrame with time_sec, type_lane, packet_type, ...
        order   - list of packet types (most common first)

    Returns:
        A Plotly figure (call .show() to open it).
    """
    fig = px.scatter(
        packets,
        x="time_sec",
        y="type_lane",
        color="packet_type",
        color_discrete_map=type_colors(order),
        category_orders={"packet_type": order},
        hover_data=["packet_type", "length", "source", "destination", "rssi"],
        labels={"time_sec": "Time (s)", "type_lane": "Type"},
    )

    fig.update_traces(marker=dict(size=3, opacity=0.55))

    fig.update_yaxes(
        tickmode="array",
        tickvals=list(range(len(order))),
        ticktext=short_labels(order),
        **Y_AXIS
    )
    fig.update_xaxes(**X_AXIS)

    fig.update_layout(
        title=dict(text="Timeline - one dot = one packet", x=0.5),
        height=380 + 42 * len(order),
        margin=MARGIN,
        legend=LEGEND,
    )
    return fig
