# Mining footprint detection v1

This is the separate detection study. The top-level README and replay.py describe the earlier survey study. For this version use the **eight** files mine-detection-v1.zip.001 through .008. Download the repository with Code > Download ZIP and extract it. No imagery or model weights are distributed.

## Reassemble offline

Open mine-detection-v1.zip.001 in 7-Zip with all parts present and extract. Alternatively, from the extracted repository directory, run this single Python command to check SHA-256 and unpack the detection archive.

    python -c "import hashlib,io,pathlib,zipfile; b=b''.join(pathlib.Path('mine-detection-v1.zip.%03d'%i).read_bytes() for i in range(1,9)); assert hashlib.sha256(b).hexdigest()=='2ffad2b6be2c9fba62407fb3cdd2ac3d39ed04b98148c8b41c94f6be1d8ead5b'; zipfile.ZipFile(io.BytesIO(b)).extractall('.')"

## Reproduce

In the newly extracted **mine-detection-v1** directory, use Python 3.13 with NumPy and pycocotools. Verify SHA256SUMS.txt before running the checks. Read DATA.md for data provenance, README.md for AP, and implementation/PROTOCOL.md for model fitting. The following checks use saved predictions and require no network or GPU.

    python -B replay.py
    python -B transfer_replay.py
    python -B check_survey.py

The first two commands recompute AP and paired intervals and replace the corresponding metric files in the extracted copy. The last verifies the design variances and cell errors. The reference detectors have one fit each. The calibration transfer uses three score fits with the same Faster R-CNN boxes.

## Checksums of the eight parts

```
0a81d60a9e59c1448dc2811e958380e2cd3effb077519334f47e3b3d87671f10  mine-detection-v1.zip.001
b0fca176ba3c001454b15ef8bf5e7960596ea08fd122e5ae434e39c166649bec  mine-detection-v1.zip.002
cdfa34a88fb711fd6ea84f32bcd4afdbe70841c195a1bdecaa4b67ca1ac9af6b  mine-detection-v1.zip.003
068af688fb6170beae09c12d62ee0c90aa5f101dadd6dbf050ef4979ff544bd6  mine-detection-v1.zip.004
a20172196df8f0c3613ccfb4c61bf6db1090f39665786c99fbf644940ba0e38f  mine-detection-v1.zip.005
d74baeeb6c9d7684703049b1f4e5f7928483a8e7c148dae5ea9019f08b15d67b  mine-detection-v1.zip.006
29f6cacfab68b9195fd71fdba061583e65262e06bb5a3d1e9622b601658efbbc  mine-detection-v1.zip.007
eaa88929ee4b2621c40dbcb30ff3dd417c679eeda2d0d1d9798402215a34fb4a  mine-detection-v1.zip.008
```
