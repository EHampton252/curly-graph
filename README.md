# curly-graph
A playground for me to play with the concepts of a Knowledge Graph

## Setup (PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[viz,dev]"
```

## Run the demos

Each demo draws the same small directed, weighted graph (`src/curly_graph/sample.py`) into `output/`.

```powershell
python examples/pyvis_demo.py
python examples/matplotlib_demo.py
```

Open `output/pyvis.html` in a browser. Run the tests with `pytest`.

## Layout

- `src/curly_graph/` — your graph code (start with `sample.py`)
- `examples/` — one visualization demo per library
- `docs/visualization-options.md` — research on ways to visualize graphs Obsidian-style
