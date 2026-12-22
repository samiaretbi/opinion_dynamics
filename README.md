# Opinion dynamics in a modified voter model

How do group size and extremist intensity affect the distribution of opinions? This Violet simulation tracks agents across seven opinion categories as they move between three sites and influence one another.

Read the [Group 20 research report](reports/group_20_opinion_dynamics.pdf) or inspect a [sample run](results/large_severe/population_distribution_large_severe_run_1_percent_graph.png).

## Run the simulation

Use Python 3.13 and [uv](https://docs.astral.sh/uv/). Run the commands from the project root so the scripts can find `images/` and `results/`.

```sh
uv run --frozen simulation.py
```

The simulation opens a graphical window. The supplied settings in `simulation.py` select a medium population and severe extremism. The script chooses the next available run number and records counts every 100 frames through frame 4,000.

## Plot a run

The plotting script takes population size, extremism level and run number. It requires pandas and Matplotlib in addition to the locked simulation dependencies.

```sh
uv run --frozen --with pandas --with matplotlib plot_distribution.py large severe 1
```

This command reads the corresponding CSV and replaces the matching PNG if it already exists. To view an existing graph without replacing it, open the PNG directly.

## Project guide

- `results/` contains 20 runs for each combination of population size (small, medium, large) and extremism (medium, high, severe). Each run has a CSV and a percentage plot.
- `images/` contains the agent and site graphics used by the simulation.
- `examples/flocking.py` is the original Violet starter example.
- `tools/generate_images.py` is an optional asset generator with fixed Windows paths. The images are already included.
- `reports/` contains the study and its statistical findings. The ANOVA and Tukey analysis scripts are not included.
