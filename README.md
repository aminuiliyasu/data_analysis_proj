# Packet visualization

Shows **which 802.11 packet types/subtypes arrived at each time** from a Wireshark CSV.

Full Overleaf/LaTeX documentation: `docs/Project_Complete_Guide.tex`
(works with Overleaf default **pdfLaTeX**).

## Quick start

```bash
cd data_analysis_proj
source .venv/bin/activate      # if not already active
python main.py                 # opens dashboard in browser
```

## Project structure

```
data_analysis_proj/
├── S0_R01_01.csv       # your data (Wireshark export)
├── config.py           # settings (CSV path, time bin size)
├── data.py             # load and prepare the CSV
├── main.py             # entry point — run this
└── visualization/
    ├── style.py        # colors, labels, layout
    ├── dashboard.py    # default: timeline + heatmap
    ├── timeline.py     # one dot per packet
    ├── heatmap.py      # counts per time window
    └── counts_3d.py    # optional 3D view
```

## How it works

```
CSV file
   ↓
data.py          reads CSV, cleans it, groups by time
   ↓
main.py          picks a chart and opens it
   ↓
visualization/   draws the chart with Plotly
```

### Step 1 — `data.py` reads your CSV

The CSV has columns like `Time`, `Type/Subtype`, `Length`, etc.
`data.py` renames them to simple names and returns three things:

| Output | What it is |
|--------|------------|
| `packets` | One row per packet, with `time_sec`, `packet_type`, `type_lane` |
| `counts` | How many packets of each type per 0.5 s time window |
| `order` | List of packet types (most common first) |

### Step 2 — `main.py` picks a chart

```bash
python main.py                  # dashboard (timeline + heatmap)
python main.py --view timeline  # timeline only
python main.py --view heatmap   # heatmap only
python main.py --view 3d        # 3D counts
python main.py --csv other.csv  # different file
```

### Step 3 — charts explain the data

| Chart | X axis | Y axis | What you learn |
|-------|--------|--------|----------------|
| **Timeline** | Time | Packet type | When each individual packet arrived |
| **Heatmap** | Time | Packet type | Which types were busiest in each window |
| **Dashboard** | Both above | — | Full picture in one page |
| **3D** | Time | Type | Count as height (optional) |

Hover any point to see full details (type, source, length, etc.).

## Settings

Edit `config.py` to change:

- `CSV_FILE` — which CSV to load
- `TIME_BIN_SECONDS` — heatmap time window size (default `0.5`)
- `DEFAULT_VIEW` — chart shown when you run `python main.py`
