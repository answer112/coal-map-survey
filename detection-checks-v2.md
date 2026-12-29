# Detection checks, version 2

This additional release requires [the detection v1 package](mine-detection-v1.md). The earlier releases are unchanged. The extension contains derived predictions, interval calculations and short analysis programs for tests of visual components, phrase replacement, object size, coverage and suppression. No source images or weights are included.

Download the repository ZIP and extract it, or download all 3 consecutive parts listed below. From their directory use Python to concatenate and verify them, then extract the result.

```python
import hashlib, zipfile
from pathlib import Path
p = Path('detection-checks-v2.zip')
data = b''.join(Path(f'{p}.{i:03d}').read_bytes() for i in range(1, 4))
assert hashlib.sha256(data).hexdigest() == '944499dab915df1b4022fa5f8b395790a5dfb13084fbbbefb9b308248bca83af'
p.write_bytes(data)
with zipfile.ZipFile(p) as z:
    assert z.testzip() is None
    z.extractall('.')
```

Run the checks with NumPy and pycocotools installed, using the already unpacked first release.

    python -B detection-checks-v2/run_checks.py /path/to/mine-detection-v1

The extracted README gives field definitions and coverage of the checks.

| Part | SHA-256 |
| --- | --- |
| [detection-checks-v2.zip.001](detection-checks-v2.zip.001) | c74d6b4aa44e04a06773bddde22b8a72333209e6d41afa027a73e539b531e9b3 |
| [detection-checks-v2.zip.002](detection-checks-v2.zip.002) | 48280859d7360f355a06d276916b63160207f7c69ac859653164ba4cd4a10753 |
| [detection-checks-v2.zip.003](detection-checks-v2.zip.003) | a473a1117a517dee0ad92d3d8fd0fb2bf0a8c5feb155804afc6c6790fb68e5b3 |
