from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# convert GTFS time strings into seconds
def to_seconds(s):
    p = s.str.split(":", expand=True)

    return (
        pd.to_numeric(p[0]) * 3600
        + pd.to_numeric(p[1]) * 60
        + pd.to_numeric(p[2])
    )

# find the project root directory
def get_project_root():
    root = Path.cwd()

    if not (root / "data" / "processed").exists():
        root = root.parent

    return root

def delay_frequency(df, threshold=60):
    """Calculate the percentage of observations exceeding a delay threshold."""
    return df[f"count_{threshold}s"] / df["observations"] * 100

def create_demographic_groups(df, column, group_name):
    """Divide unique stops into three demographic groups."""
    groups = (
        df[["from_stop_id", column]]
        .drop_duplicates(subset="from_stop_id")
        .dropna()
        .copy()
    )

    groups[group_name] = pd.qcut(
        groups[column],
        q=3,
        labels=["Low", "Medium", "High"]
    )

    return groups

def save_figure(fig, filename, dpi=200):
    """Save and display a static visualization."""
    root = get_project_root()
    output = root / "visualizations" / "figures"
    output.mkdir(parents=True, exist_ok=True)

    fig.tight_layout()
    fig.savefig(output / filename, dpi=dpi, bbox_inches="tight")
    plt.show()