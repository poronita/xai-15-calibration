"""Save a results table and its chart next to the code."""
import json
from pathlib import Path


def save(table, fig, outdir="."):
    out = Path(outdir)
    table.round(4).to_csv(out / "results.csv", index=False)
    rows = json.loads(table.round(4).to_json(orient="records"))
    (out / "results.json").write_text(json.dumps(rows, indent=2))
    fig.tight_layout()
    fig.savefig(out / "figure.png", dpi=150)
    print(table.round(4).to_string(index=False))
