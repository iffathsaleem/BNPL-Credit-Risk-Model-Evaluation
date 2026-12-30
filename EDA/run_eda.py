"""Execute each EDA notebook in a fresh kernel, one at a time."""

from pathlib import Path
import os
import tempfile

import nbformat
from nbclient import NotebookClient


NOTEBOOKS = ("Indonesia_E_Paylater", "FraudNLP", "Olist", "Home_Credit")


def run_all(source_dir, dataset_root, output_dir):
    source_dir = Path(source_dir).resolve()
    dataset_root = Path(dataset_root).resolve()
    output_dir = Path(output_dir).resolve()
    if not dataset_root.is_dir():
        raise FileNotFoundError(dataset_root)
    if output_dir == source_dir:
        raise ValueError("Choose a separate directory for executed notebooks.")
    output_dir.mkdir(parents=True, exist_ok=True)
    for name in NOTEBOOKS:
        print(f"Running {name}", flush=True)
        notebook = nbformat.read(source_dir / f"{name}.ipynb", as_version=4)
        for cell in notebook.cells:
            if cell.cell_type == "code":
                cell.outputs = []
                cell.execution_count = None
        with tempfile.TemporaryDirectory() as work:
            client = NotebookClient(
                notebook, kernel_name="python3", timeout=900,
                allow_errors=False, resources={"metadata": {"path": work}},
            )
            environment = {**os.environ, "FYP_DATA_ROOT": str(dataset_root)}
            environment["MPLBACKEND"] = "module://matplotlib_inline.backend_inline"
            client.execute(env=environment)
        code = [cell for cell in notebook.cells if cell.cell_type == "code"]
        if any(cell.execution_count is None for cell in code):
            raise RuntimeError(f"Incomplete execution of {name}")
        figures = sum("image/png" in out.get("data", {}) for cell in code for out in cell.outputs)
        if not figures:
            raise RuntimeError(f"No figures rendered for {name}")
        nbformat.validate(notebook)
        target = output_dir / f"{name}.ipynb"
        with target.open("x", encoding="utf-8") as stream:
            nbformat.write(notebook, stream)
        print(f"Saved {target.name} | {len(code)} code cells | {figures} figures", flush=True)
