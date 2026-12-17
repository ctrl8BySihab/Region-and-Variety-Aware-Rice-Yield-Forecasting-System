"""Run every model in src/models headlessly; save its plots and metrics to results/<model>/."""
import contextlib
import io
import runpy
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")  # model scripts print emoji
ROOT = Path(__file__).resolve().parents[1]

for script in sorted((ROOT / "src" / "models").glob("*.py")):
    out = ROOT / "results" / script.stem
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("figure_*.png"):
        old.unlink()
    saved = []

    def save_figures(*args, **kwargs):
        # replaces plt.show(): each figure the script would display is saved instead
        for num in plt.get_fignums():
            path = out / f"figure_{len(saved) + 1}.png"
            plt.figure(num).savefig(path, dpi=150, bbox_inches="tight")
            saved.append(path)
        plt.close("all")

    plt.show = save_figures
    print(f"=== {script.name}", flush=True)
    log = io.StringIO()
    with contextlib.redirect_stdout(log):
        runpy.run_path(str(script), run_name="__main__")
    save_figures()  # figures left open without a show() call

    metrics = [line.strip() for line in log.getvalue().splitlines() if any(k in line for k in ("MAE", "MSE"))]
    assert metrics, f"{script.name} printed no metrics"
    (out / "metrics.txt").write_text("\n".join(metrics) + "\n", encoding="utf-8")
    print("\n".join(metrics), f"\n{len(saved)} figure(s) -> {out.relative_to(ROOT)}", flush=True)
