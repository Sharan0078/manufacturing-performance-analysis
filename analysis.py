# analysis.py
# Employee Equipment Efficiency — Quarterly Analysis (2024)
# Email for verification: 24f3004935@ds.study.iitm.ac.in
#
# This script:
# - Loads quarterly efficiency data
# - Computes average and compares to industry target
# - Saves a trend chart with a benchmark line
# - Prints key metrics to stdout
#
# Run:
#   python analysis.py
# Output:
#   efficiency_trend.png

from dataclasses import dataclass
import matplotlib.pyplot as plt

@dataclass
class QuarterlyData:
    labels: list
    values: list
    target: float

def compute_average(values):
    return round(sum(values) / len(values), 1)

def main():
    data = QuarterlyData(
        labels=["Q1", "Q2", "Q3", "Q4"],
        values=[75.67, 72.79, 75.54, 78.81],
        target=90.0,
    )
    avg = compute_average(data.values)
    print(f"Quarterly values: {data.values}")
    print(f"Average efficiency: {avg}")  # must be 75.7
    print(f"Industry target: {data.target}")
    gap = round(data.target - avg, 1)
    print(f"Gap to target: {gap}")

    # --- Visualization (trend + benchmark) ---
    # NOTE: Use matplotlib only, one chart per figure, no explicit colors.
    fig = plt.figure(figsize=(8, 5))
    ax = fig.add_subplot(111)
    ax.plot(data.labels, data.values, marker='o', linewidth=2)
    ax.axhline(data.target, linestyle='--', linewidth=1.5)
    ax.set_title("Equipment Efficiency — 2024 Quarterly Trend vs. Benchmark")
    ax.set_xlabel("Quarter")
    ax.set_ylabel("Efficiency Rate")
    # Annotate average
    ax.text(0.02, 0.93, f"Average: {avg}", transform=ax.transAxes)
    ax.text(0.02, 0.86, f"Target: {data.target}", transform=ax.transAxes)
    ax.text(0.02, 0.79, f"Gap: {gap}", transform=ax.transAxes)
    fig.tight_layout()
    fig.savefig("efficiency_trend.png", dpi=140)

if __name__ == "__main__":
    main()
