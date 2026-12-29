# Rechecking coverage from detector outputs

Download [part 1](coverage-checks.zip.001) and [part 2](coverage-checks.zip.002) from this folder. In the directory containing these two files, join them using Python.

    python -c "from pathlib import Path as P; P('coverage-checks.zip').write_bytes(b''.join(P('coverage-checks.zip.00'+str(i)).read_bytes() for i in (1,2)))"

The combined file has 45,365,052 bytes. Its SHA-256 is

    da691ff0012c9c6936e73fa7223fc2919d9acec28217d8836d0edffc6eba4669

Extract the combined ZIP alongside the five earlier directories. With the Python dependencies from the first package, use

    python -B coverage-checks/replay.py mine-detection-v1 detection-checks-v2 inspection-checks revision-checks archive-checks

The earlier releases include [the detector](mine-detection-v1.md), [reference data](detection-checks-v2.md), [inspection controls](inspection-checks.md), [the revision example](revision-checks.md) and [screened images represented by numerical outputs](archive-checks.md). This sixth package reconstructs the provincial and inventory analysis from proposal coordinates and logits, checks which coverage queries can be omitted under each rule, and examines the effects of rounding. It contains numerical outputs and code only.
