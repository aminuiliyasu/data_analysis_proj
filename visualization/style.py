"""Colors, short labels, and chart layout (margins, legend, axes)."""

import plotly.express as px

# Short names for the Y-axis.
# Full names still appear in the legend and on hover.
SHORT_NAMES = {
    "Beacon frame": "Beacon",
    "Data": "Data",
    "Probe Response": "Probe Resp",
    "Acknowledgement": "ACK",
    "Probe Request": "Probe Req",
    "QoS Null function (No data)": "QoS Null",
    "Null function (No data)": "Null",
}


def short_label(name):
    """
    Return a short label for one packet type.

    Argument:
        name - full packet type name, e.g. "Beacon frame"

    Returns:
        Short string for the axis, e.g. "Beacon"
    """
    if name in SHORT_NAMES:
        return SHORT_NAMES[name]

    if len(name) > 12:
        return name[:11] + "..."

    return name


def short_labels(order):
    """
    Return short labels for a list of packet types.

    Argument:
        order - list of full packet type names

    Returns:
        List of short labels in the same order
    """
    result = []
    for n in order:
        result.append(short_label(n))
    return result


def type_colors(order):
    """
    Give each packet type a color.

    Argument:
        order - list of packet type names

    Returns:
        Dictionary like {"Beacon frame": "#66c2a5", "Data": "#fc8d62", ...}
    """
    palette = px.colors.qualitative.Set2 + px.colors.qualitative.Pastel
    colors = {}
    for i, name in enumerate(order):
        colors[name] = palette[i % len(palette)]
    return colors


# Shared chart layout settings
MARGIN = dict(l=80, r=220, t=80, b=70)

LEGEND = dict(
    title=dict(text="Packet type"),
    orientation="v",
    x=1.01,
    xanchor="left",
    y=1.0,
    yanchor="top",
    font=dict(size=10),
    bgcolor="rgba(255,255,255,0.85)",
)

X_AXIS = dict(title="Time (s)", tickfont=dict(size=11))

Y_AXIS = dict(
    title="Type",
    title_standoff=12,
    automargin=True,
    tickfont=dict(size=11),
)

COLORBAR = dict(
    title="Count",
    orientation="h",
    thickness=14,
    len=0.55,
    y=-0.12,
    yanchor="top",
    x=0.5,
    xanchor="center",
)
