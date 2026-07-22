"""Dashboard: timeline on top, heatmap below (default view)."""

import plotly.graph_objects as go
from plotly.subplots import make_subplots

from visualization.heatmap import count_table
from visualization.style import LEGEND, X_AXIS, Y_AXIS, short_labels, type_colors


def make_dashboard(packets, counts, order):
    """
    Build the dashboard (timeline + heatmap).

    Arguments:
        packets - one row per packet (with type_lane)
        counts  - counts per time bin and type
        order   - list of packet types

    Returns:
        A Plotly figure with two charts stacked.
    """
    colors = type_colors(order)
    table = count_table(counts, order)
    y_ticks = list(range(len(order)))
    y_text = short_labels(order)

    fig = make_subplots(
        rows=2,
        cols=1,
        row_heights=[0.52, 0.48],
        vertical_spacing=0.14,
        subplot_titles=("Timeline", "Activity heatmap"),
    )

    # Top chart: one scatter series per packet type
    for ptype in order:
        subset = packets[packets["packet_type"] == ptype]
        fig.add_trace(
            go.Scatter(
                x=subset["time_sec"],
                y=subset["type_lane"],
                mode="markers",
                name=ptype,
                marker=dict(size=3, color=colors[ptype], opacity=0.55),
                hovertemplate=(
                    "Type: %{customdata[0]}<br>"
                    "Time: %{x:.3f} s<br>"
                    "Length: %{customdata[1]} B"
                    "<extra></extra>"
                ),
                customdata=subset[["packet_type", "length"]],
            ),
            row=1,
            col=1,
        )

    # Bottom chart: heatmap of counts
    fig.add_trace(
        go.Heatmap(
            z=table.values,
            x=table.columns,
            y=table.index,
            colorscale="Blues",
            colorbar=dict(
                title="Count",
                orientation="h",
                thickness=14,
                len=0.55,
                y=-0.08,
                yanchor="top",
                x=0.45,
                xanchor="center",
            ),
            hovertemplate=(
                "Type: %{y}<br>"
                "Time: %{x} s<br>"
                "Count: %{z}"
                "<extra></extra>"
            ),
        ),
        row=2,
        col=1,
    )

    # Same axis titles on both rows
    for row in (1, 2):
        fig.update_xaxes(**X_AXIS, row=row, col=1)

    fig.update_yaxes(
        tickmode="array",
        tickvals=y_ticks,
        ticktext=y_text,
        **Y_AXIS,
        row=1,
        col=1,
    )
    fig.update_yaxes(**Y_AXIS, row=2, col=1)

    fig.update_layout(
        title=dict(
            text="802.11 packets - Type/Subtype over time",
            x=0.5,
            font=dict(size=16),
        ),
        height=920,
        margin=dict(l=80, r=220, t=90, b=80),
        legend=LEGEND,
    )
    return fig
