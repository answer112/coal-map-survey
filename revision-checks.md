# Revision of an existing inspection list

Download [revision-checks.zip](revision-checks.zip) and verify the SHA-256 digest before extraction.

    d50cb9d76c57379a6e31ad6d27d025aec57070c3e979557380ace11f8a46ebcb

For a minimal example, run the following command with NumPy. It traces the overlap bounds and suppression decisions from 32 proposals in one image, including strength selection and comparison with the reference.

    python -B revision-checks/worked/replay.py --trace

For the full numerical replay, also unpack the unchanged [first archive](mine-detection-v1.md), [second archive](detection-checks-v2.md) and [third archive](inspection-checks.md). Follow the environment instructions of the first archive. Place all four extracted directories in the same parent directory, and run from there

    python -B revision-checks/replay.py mine-detection-v1 detection-checks-v2 inspection-checks

This checks revisions from a common original list, alternative starts, reference coverage guarantees, score and geometry changes for revised descriptions, and a sensitivity analysis omitting one heavily annotated image. It includes code and derived numerical outputs only.
