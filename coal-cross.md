# Which differences remain after a merger?

Download [coal-cross.py](coal-cross.py) and [coal-direct.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/92dcf78ce06f8599e627e599f500bec01c9a0aec/coal-direct.zip). Run the following in their folder using standard Python 3.10 or later. Leave the archive compressed.

```sh
python -I -B coal-cross.py coal-direct.zip
```

To separate the matched records that merge once from those that merge twice, download [coal-stability.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.zip) into the same folder and run

```sh
python -I -B coal-cross.py coal-direct.zip coal-stability.zip
```

Both checks use local data only. The script checks the file digests before reading the stored records. No image, reference raster or trained model is needed. See the [archive index](https://github.com/answer112/coal-map-survey/blob/3314ab318e7ee8e7f6d015e333207accbe5c2d5b/coal-guide.md) for the earlier stages.

## What the rows mean

Each initial peak has one Window copy status, assigned first to missing, then merged, then an indirect change of membership, otherwise kept. We join this status to the protected output by tile and one-based peak number. The given status pertains to Window copy throughout. Aligned requires the original assignment, retention of both box matches, the peak inside its assigned reference and mask overlap of at least one half at all three stages. It does not use a minimum difference area.

Q counts eligible records with a direct difference patch reaching the stated area. The u column applies the same threshold to a patch supported by a path to a unique peak. Strict applies the alignment conditions to Q. Final is the intersection of Strict and the supported queue. The script checks the identities of these sets for Region and Known pair at 64 pixels and checks Strict and Final at 16 pixels. The two methods can differ on individual candidates at the smaller area.

On the development images, 53 of the 154 merged records had an initial match. Under Known pair, 52 retained both box matches and 44 were aligned. In 40 cases both requests merged the peak. In these cases a unique origin is impossible under the path criterion. For the other 13 the largest supported patch had seven pixels. These statements concern the responses of a model to the two requests on a fixed image.

