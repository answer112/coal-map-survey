# Fitted scoring heads for revising satellite mine detections

[Download original-heads.zip](original-heads.zip). This release adds the three original score files for the fixed-box study. It does not replace earlier downloads. To rerun a query on the same candidates, use the [input-check guide](https://github.com/answer112/coal-map-survey/blob/a8657c69d81ac6a6f06f936422865679d6a6875a/input-check.md) for the original RGB and Qwen sources, software requirements and wording format. Extract ranked-updates.zip, map-checks.zip and original-heads.zip together and work from ranked-updates. Leave score-heads.zip compressed. Example command with local paths:

    python -B plan/paired33/original48.py --params score-heads.zip --images mine_object_detection.zip --model Qwen3-VL-4B-Instruct --save original.npz

The optional --pair argument accepts two fragments. The code checks the 22-token suffix requirement. The default test checks the old scores against the original archive before comparing full and selective evaluation. The new scores and rankings should be compared within the same run. A device or software change may prevent agreement with the stored terms. For such a comparison run rebuild48.py with the same options (omit --pair, use a new output path) to test the original target and comparison revisions with freshly computed terms.

The three fit files are identical to those in the authors' four-file archive. Each contains only tensors for the visual prior, normalization, paired score and controls. They use seeds 11, 29 and 47. The common detector uses a COCO initialization from Torchvision. Its checkpoint is excluded. The fixed candidate boxes and raw probabilities in the ranked archive take its place here. No original imagery, image prefixes, Qwen or Torchvision model weights are redistributed.

SHA-256 of score-heads.zip is 785e4391c4dcf94225595b15eca13e2407a7a44f289075665822f01cb05fd8eb

- fit11.pt · 2aa103d33d7ff57db00ddfc9a14f31cb2a1ab95c79e286126eca2b2aed8aa0e7
- fit29.pt · e210a5a260390568a6b6f62e125f2755161fde312a86a4319d4aed6f5a38ebd0
- fit47.pt · 62de6e7a5d90e20b069ff67caacf3638bc5646509fe728f5d3077ce4cb460283

The programs original48, rebuild48, bank48 and example48 are copies of the published input47, cross41, word42 and query36, respectively. Only the expected SHA-256 of the parameter ZIP has changed. Use the original software inputs and call signatures, with --params score-heads.zip. See the [earlier release index](https://github.com/answer112/coal-map-survey/blob/a8657c69d81ac6a6f06f936422865679d6a6875a/input-check.md) for command dependencies. The public packages do not need the four-file copy.

## Credits

The training or calibration sources are [Zhu et al., CUG_MISDataset v2](https://doi.org/10.5281/zenodo.8281354), [Chen and Zhang, HLJ_MISDataset v1](https://doi.org/10.5281/zenodo.18654378) and [Yadav, Global Surface Coal Mine Polygons v1](https://doi.org/10.5281/zenodo.20759680). We converted geometries to image-local rectangles, clipping them to the windows and resampling satellite inputs. Contains modified Copernicus Sentinel data (2018–2021). The test uses [Chen et al., Mine Remote-Sensing Datasets](https://doi.org/10.5281/zenodo.8287181) on a screened subset. These data releases identify [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The source terms apply to the original data. The [Qwen3-VL-4B-Instruct model](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17) is used frozen. The heads are newly fitted networks.

SHA-256 of original-heads.zip is 5044c4c5d7e41d85e8b401ca42f8b9a4e56c158ac62a5ba6d359848a587509c5
