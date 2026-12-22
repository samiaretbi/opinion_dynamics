import sys
import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patheffects as path_effects

# Run like:
# python plot_distribution.py large severe 1

if len(sys.argv) > 3:
    population_size = sys.argv[1]
    extremist_level = sys.argv[2]
    run_number = sys.argv[3]
else:
    print(
        "Choose a population size, extremist level, and run number.\n"
        "Example: python plot_distribution.py large severe 1"
    )
    sys.exit()

condition_name = (
    f"{population_size}_{extremist_level}_run_{run_number}"
)

csv_file = os.path.join(
    "results",
    f"{population_size}_{extremist_level}",
    f"population_distribution_{condition_name}.csv"
)
graph_file = os.path.join(
    "results",
    f"{population_size}_{extremist_level}",
    f"population_distribution_{condition_name}_percent_graph.png"
)

if not os.path.exists(csv_file):
    print(f"Could not find: {csv_file}")
    sys.exit()

data = pd.read_csv(csv_file)

categories = [
    "severe_left",
    "high_left",
    "medium_left",
    "neutral",
    "medium_right",
    "high_right",
    "severe_right"
]

category_colours = {
    "severe_left":  "#020C57",
    "high_left":    "#06159E",
    "medium_left":  "#638ECF",
    "neutral":      "#FFFFFF",
    "medium_right": "#DA5B5B",
    "high_right":   "#B22222",
    "severe_right": "#720000"
}

data["total_agents"] = data[categories].sum(axis=1)

for category in categories:
    data[f"{category}_percent"] = (
        data[category] / data["total_agents"] * 100
    )

fig, ax = plt.subplots(figsize=(12, 7))

ax.set_facecolor("#E8E8E8")

for category in categories:
    label = category.replace("_", " ").title()

    line, = ax.plot(
        data["frame"],
        data[f"{category}_percent"],
        label=label,
        color=category_colours[category],
        linewidth=2
    )

    if category == "neutral":
        line.set_path_effects([
            path_effects.Stroke(
                linewidth=4,
                foreground="#555555"
            ),
            path_effects.Normal()
        ])

ax.set_xlabel("Frame")
ax.set_ylabel("Share of population (%)")

ax.set_title(
    "Population opinion distribution over time\n"
    f"Population size: {population_size.title()} | "
    f"Extremist level: {extremist_level.title()} | "
    f"Run: {run_number}"
)

ax.set_ylim(0, 100)

ax.legend(
    title="Opinion category",
    bbox_to_anchor=(1.02, 1),
    loc="upper left"
)

ax.grid(True, alpha=0.4)

fig.tight_layout()

fig.savefig(
    graph_file,
    dpi=300,
    bbox_inches="tight"
)

print("Graph saved to:", graph_file)

plt.show()