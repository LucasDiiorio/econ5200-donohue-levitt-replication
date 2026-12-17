"""Run the notebook in a fresh Python process and check Table IV against the report."""
import os
import sys
import time

from pathlib import Path
from download_data import ROOT, download

def main():
    start = time.perf_counter()
    os.chdir(ROOT)
    if sys.version_info[:2] != (3, 12):
        raise SystemExit("Use Python 3.12 for this environment.")
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[key] = "1"
    import nbformat
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    out = ROOT / "outputs"
    out.mkdir(exist_ok=True)
    for filename in ["table_iv.csv", "runtime.txt"]:
        (out / filename).unlink(missing_ok=True)
    local = download()
    nb = nbformat.read(ROOT / "Replication.ipynb", as_version=4)
    # Only replace download locations, in memory. The original file is preserved.
    for url, path in local.items():
        if not any(url in c.source for c in nb.cells if c.cell_type == "code"):
            raise ValueError(f"Notebook source URL changed: {url}")
        for c in nb.cells:
            if c.cell_type == "code":
                c.source = c.source.replace(url, path.as_uri())
    for c in nb.cells:
        if c.cell_type == "code":
            c.outputs = []
            c.execution_count = None
    nb.cells.append(nbformat.v4.new_code_cell("""
from pathlib import Path
import pandas as pd
check = replication_table.copy()
if check.shape[0] != 6 or check["Crime category"].tolist() != ["Violent crime","Violent crime","Property crime","Property crime","Murder","Murder"] or check["Controls"].tolist() != ["No","Yes"]*3:
    raise ValueError("Unexpected Table IV rows")
targets = {
    "Corrected": ["-0.1369","-0.1286","-0.0947","-0.0909","-0.1080","-0.1206"],
    "Replicated SE": ["0.0231","0.0241","0.0178","0.0178","0.0357","0.0468"]
}
for key, expected in targets.items():
    observed = [format(x, ".4f") for x in check[key]]
    if observed != expected:
        raise ValueError(f"{key} differs from report: {observed} vs {expected}")
if not table4_corrected["Observations"].eq(663).all():
    raise ValueError("Unexpected sample size")
check.to_csv("outputs/table_iv.csv", index=False, float_format="%.10f")
print(check.to_string(index=False))
"""))
    # The submitted notebook uses standard Python cells and display().
    ns = {"__name__": "__main__", "display": print}
    def save_plots(*args, **kwargs):
        label = ns["name"].lower().replace(" ", "_")
        plt.gcf().savefig(out / f"curve_{label}.png", dpi=160, bbox_inches="tight")
        plt.close(plt.gcf())
    plt.show = save_plots
    for i, cell in enumerate(nb.cells, 1):
        if cell.cell_type != "code":
            continue
        print(f"Running cell {i}", flush=True)
        exec(compile(cell.source, f"Replication.ipynb cell {i}", "exec"), ns)
        plt.close("all")
    for table in ("robustness_1", "robustness_2", "specification_summary",
                  "robustness_3", "unemployment_benchmark", "robustness_4"):
        ns[table].to_csv(out / f"{table}.csv", index=False)
    print((out / "table_iv.csv").read_text())
    elapsed = time.perf_counter() - start
    report = f"Verified Table IV in {elapsed:.1f} seconds including data checks and downloads, excluding installation."
    print(report)
    (out / "runtime.txt").write_text(report + "\n")

if __name__ == "__main__":
    main()
