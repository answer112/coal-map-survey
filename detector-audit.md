# Detector audit and image reconstruction

Download [detector-audit.zip](detector-audit.zip). The SHA-256 digest of the ZIP is

    9892342831a9043b2d8d0fc83e2aba0803ffadc416a884ad14f51f21e6a9d630

Keep the [fixed earlier repository snapshot](https://github.com/answer112/coal-map-survey/archive/2ce32e1ba37c6df67f64b9c5a5764f7382281352.zip) zipped. Use Python 3.11 or newer with NumPy and assertions enabled. In the extracted directory, run the following with the path to that snapshot.

    python -B replay.py repo.zip

The script reads the input files locally, checks the digests of the numerical archives it uses and creates a temporary directory for two regional CSVs. It needs no raster images, parameter files, network access or GPU.

* The bounds directory tests unpadded and padded box limits, score changes and decision consistency for requested windows. The full code reads the six groups of stored outputs and regenerates the 24 summary rows.
* The images directory compares predictions obtained by rerunning six original satellite tiles with the corresponding predictions in the six-description archive. It recomputes suppression, filtering, matches and overlaps and checks the loss and gain counts for the separate comparison with fixed boxes.
* The timing directory contains synchronized measurements for 229 screened images, six methods, three rounds and 969 requested decisions per pass. The script checks the masks and answers and recomputes elapsed-time summaries. Running planner.py rebuilds the plans from visual information and the reference layer, verifies them against every timed pass and compares every answer with an earlier set of six-description outputs. The matched comparison covers cached visual information only. It does not reuse the transformer image prefix.
* The regions directory aggregates 589 fragments into 73 connected regions from the 2019 labels. Each fit votes once per region. Label retention is assessed after summing pixels in each region.

The three-window comparison checks selected examples. The numerical release supports checking reported results without retraining and does not give an independent measurement of GPU latency. The separate image reconstruction procedure in images/README.md requires provider data and fitted parameters. No imagery, encoder or fitted parameters are included. All detector decisions are conditional on the specified preprocessing and execution settings. Labels and alert lists do not establish that a mine stopped operating.
