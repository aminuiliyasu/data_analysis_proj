"""3D view: time x type x count (optional)."""

import plotly.graph_objects as go

from visualization.style import short_labels, type_colors


def make_counts_3d(counts, order):
    """
    Build a 3D chart where height = packet count.

    Arguments:
        counts - DataFrame with time_bin, packet_type, count
        order  - list of packet types

    Returns:
        A Plotly 3D figure.
    """
    # Map each type name to a row number
    lanes = {}
    for i, name in enumerate(order):
        lanes[name] = i

    df = counts.copy()
    df["type_lane"] = df["packet_type"].map(lanes)
    colors = type_colors(order)
    y_text = short_labels(order)

    fig = go.Figure()

    # Thin vertical lines from 0 up to each count
    x = []
    y = []
    z = []
    for t, lane, c in zip(df["time_bin"], df["type_lane"], df["count"]):
        x.extend([t, t, None])
        y.extend([lane, lane, None])
        z.extend([0, c, None])

    fig.add_trace(
        go.Scatter3d(
            x=x,
            y=y,
            z=z,
            mode="lines",
            line=dict(color="rgba(160,160,160,0.35)", width=2),
            hoverinfo="skip",
            showlegend=False,
        )
    )

    # Small dots on top of each stem
    for ptype in order:
        s = df[df["packet_type"] == ptype]
        fig.add_trace(
            go.Scatter3d(
                x=s["time_bin"],
                y=s["type_lane"],
                z=s["count"],
                mode="markers",
                name=ptype,
                marker=dict(size=3, color=colors[ptype]),
                hovertemplate=(
                    "Type: %{customdata}<br>"
                    "Time: %{x:.1f} s<br>"
                    "Count: %{z}"
                    "<extra></extra>"
                ),
                customdata=s["packet_type"],
            )
        )

    fig.update_layout(
        title=dict(text="3D counts - height = packets in time window", x=0.5),
        height=620,
        legend=dict(title="Packet type", x=1.02),
        scene=dict(
            xaxis=dict(title="Time (s)", dtick=2),
            yaxis=dict(
                title="Type",
                tickmode="array",
                tickvals=list(range(len(order))),
                ticktext=y_text,
            ),
            zaxis=dict(title="Count"),
            aspectratio=dict(x=2.2, y=1.0, z=0.7),
            camera=dict(eye=dict(x=2.0, y=1.6, z=0.55)),
        ),
    )
    return fig
