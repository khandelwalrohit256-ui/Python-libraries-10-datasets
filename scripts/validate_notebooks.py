"""Static repository checks. Does not run notebooks or validate data contents."""

import ast
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = ROOT / "notebooks"
CASE_STUDIES = ROOT / "case-studies"
DATASETS = ROOT / "datasets"
KNOWN_MISSING = {
    ("notebooks/03-matplotlib/01-matplotlib-fundamentals.ipynb", "cricket/sharma-kohli.csv"),
    ("notebooks/03-matplotlib/01-matplotlib-fundamentals.ipynb", "cricket/vk.csv"),
    ("notebooks/03-matplotlib/01-matplotlib-fundamentals.ipynb", "cricket/gayle-175.csv"),
}


def validate():
    errors = []
    notes = []
    count = 0
    notebook_paths = sorted([*NOTEBOOKS.rglob("*.ipynb"), *CASE_STUDIES.rglob("*.ipynb")])
    if not notebook_paths:
        errors.append("No notebooks found")
    if not CASE_STUDIES.is_dir():
        errors.append("Case-study directory is missing")
    if not DATASETS.is_dir():
        errors.append("Dataset directory is missing")

    for path in notebook_paths:
        rel = path.relative_to(ROOT).as_posix()
        if ".ipynb_checkpoints" in path.parts:
            errors.append(f"{rel}: committed Jupyter checkpoint")
            continue
        try:
            notebook = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            errors.append(f"{rel}: unreadable notebook ({exc})")
            continue
        if notebook.get("nbformat") != 4 or not isinstance(notebook.get("cells"), list):
            errors.append(f"{rel}: expected nbformat 4 with a cell list")
            continue

        ids = set()
        for index, cell in enumerate(notebook["cells"], start=1):
            label = f"{rel}: cell {index}"
            cell_id = cell.get("id")
            if not cell_id or cell_id in ids:
                errors.append(f"{label}: missing or duplicate cell ID")
            ids.add(cell_id)
            if cell.get("cell_type") != "code":
                continue
            count += 1
            source = cell.get("source", "")
            if isinstance(source, list):
                source = "".join(source)
            if not source.strip():
                errors.append(f"{label}: empty code cell")
                continue
            try:
                parsed = ast.parse(source)
            except SyntaxError as exc:
                errors.append(f"{label}: invalid Python ({exc})")
                continue

            for node in ast.walk(parsed):
                if not (
                    isinstance(node, ast.BinOp)
                    and isinstance(node.op, ast.Div)
                    and isinstance(node.left, ast.Name)
                    and node.left.id == "DATA_DIR"
                    and isinstance(node.right, ast.Constant)
                    and isinstance(node.right.value, str)
                ):
                    continue
                target = node.right.value
                candidate = (DATASETS / target).resolve()
                if not candidate.is_relative_to(DATASETS.resolve()):
                    errors.append(f"{label}: dataset path escapes datasets/: {target}")
                elif not candidate.is_file():
                    if (rel, target) in KNOWN_MISSING:
                        notes.append(f"{rel}: known missing input {target}")
                    else:
                        errors.append(f"{label}: dataset not found: {target}")

    for name in ("README.md", "DATASETS.md", "case-studies/README.md"):
        path = ROOT / name
        if not path.is_file():
            errors.append(f"{name}: missing")
            continue
        for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if link.startswith(("#", "http://", "https://", "mailto:")):
                continue
            if not (path.parent / link.split("#", 1)[0]).exists():
                errors.append(f"{name}: broken link {link}")

    for note in sorted(set(notes)):
        print(f"NOTE: {note}")
    for error in errors:
        print(f"ERROR: {error}")
    print(f"Checked {len(notebook_paths)} notebooks and {count} code cells.")
    print("Static validation failed." if errors else "Static validation passed (not notebook execution).")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(validate())
