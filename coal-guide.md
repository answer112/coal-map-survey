# Coal waste detections in satellite imagery

These files concern individual detections and changes under different descriptions. The repository's root README describes a separate area survey. This page indexes the detection experiments without changing that survey.

## Check the main counts in under 1 MB of input

Save [coal-check.py](coal-check.py), then run the following with a standard Python 3.10 or later installation and assertions enabled.

```sh
python -I -B coal-check.py --online
```

The program reads three ZIP files from the pinned GitHub revisions listed below and checks the byte counts and SHA-256 digests before reading JSON. It reads no image tiles, uploads nothing and does not run code from the downloads. To work offline, save the three linked ZIPs into one folder without extracting them, put the script there, open a terminal in that folder and run `python -I -B coal-check.py --folder .` instead.

- [coal-screening.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.zip) (280,978 bytes)
- [coal-limits.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/19e5211249f16b32a0d463a8a14fd52534d408cd/coal-limits.zip) (138,914 bytes)
- [coal-direct.zip](https://raw.githubusercontent.com/answer112/coal-map-survey/92dcf78ce06f8599e627e599f500bec01c9a0aec/coal-direct.zip) (284,383 bytes)

### Reading the output

The fixed list, overlay, regional and per-record methods appear first. “D” in this output is the per-record method applied to the C/D request pair. The second block includes direct comparison methods that skip records. Each record is identified by the image and the initial peak. The queue uses no annotations. Final is an assessment against the reference annotations after the common-path check. It is unavailable for ranking a new image.

For the 64-pixel cutoff on the 911 validation tiles, window copy and per-record selection give 28 and 29 Final records respectively. They both give 24 in the first 59 inspections. On the 435 geographic holdouts both give 10 overall. The script recounts the queues, checks the retrospective candidate bounds and repeats the group omissions. It checks saved numerical records, not the upstream imagery, label interpretation, training or prediction pipeline.

## Where to start a full reconstruction

- Read [the geometry replay](coal-geometry.md) for a CPU check of boxes and [the training guide](coal-records.md) to refit the models. The full pretrained visual and language networks are not distributed here.
- Start with [direct inspection](coal-direct.md) for the steps and inputs needed to rebuild masks and screening results, including the original CWDset annotations. Follow the linked dependency guides for earlier stages. Use a separate folder for each archive unless its guide explicitly describes merging inputs.
- For a visual check of individual records, open the offline viewer in [the paths archive](coal-paths.md). It includes derived geometry and selection information.
- The archive order below follows the analysis sequence. All links in the table refer to fixed commits. Each guide explains its own inputs and scope.

## Archive index

| No. | Analysis and instructions | ZIP | Size in bytes |
|---:|---|---|---:|
| 1 | [Geometry replay](https://github.com/answer112/coal-map-survey/blob/6fbff1e76ee911789d05f8b4a080da302c9e9192/coal-geometry.md) | [coal-geometry](https://raw.githubusercontent.com/answer112/coal-map-survey/6fbff1e76ee911789d05f8b4a080da302c9e9192/coal-geometry.zip) | 41,792,835 |
| 2 | [Data, fitted responses and training source](https://github.com/answer112/coal-map-survey/blob/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.md) | [coal-records](https://raw.githubusercontent.com/answer112/coal-map-survey/b5aaf05b999a48f2fca796bffacabd9810241404/coal-records.zip) | 32,893,126 |
| 3 | [Fixed records, crop calculations and scoring controls](https://github.com/answer112/coal-map-survey/blob/94a6ce8db9e5a5b6dc21e73efa74edab44f516b6/coal-calculations.md) | [coal-calculations](https://raw.githubusercontent.com/answer112/coal-map-survey/94a6ce8db9e5a5b6dc21e73efa74edab44f516b6/coal-calculations.zip) | 36,310 |
| 4 | [Paired requests, score units and review windows](https://github.com/answer112/coal-map-survey/blob/74a0966afef6fd7f11662b80dc86959e3d6a6018/coal-updates.md) | [coal-updates](https://raw.githubusercontent.com/answer112/coal-map-survey/74a0966afef6fd7f11662b80dc86959e3d6a6018/coal-updates.zip) | 38,357,951 |
| 5 | [Protection lists and projections](https://github.com/answer112/coal-map-survey/blob/41d77a24af9c915b606e1104bc43383f9d002516/coal-windows.md) | [coal-windows](https://raw.githubusercontent.com/answer112/coal-map-survey/41d77a24af9c915b606e1104bc43383f9d002516/coal-windows.zip) | 2,008,212 |
| 6 | [Viewing changes at a fixed detection](https://github.com/answer112/coal-map-survey/blob/021a2a052985ae121a2e94dbbe32a2f4048312f1/coal-display.md) | [coal-display](https://raw.githubusercontent.com/answer112/coal-map-survey/021a2a052985ae121a2e94dbbe32a2f4048312f1/coal-display.zip) | 2,364,541 |
| 7 | [Shape and box overlap](https://github.com/answer112/coal-map-survey/blob/9bdfabc18b2a73618c386f86e06a91f8751facd7/coal-shape.md) | [coal-shape](https://raw.githubusercontent.com/answer112/coal-map-survey/9bdfabc18b2a73618c386f86e06a91f8751facd7/coal-shape.zip) | 37,800,023 |
| 8 | [Testing two text requests on a single image](https://github.com/answer112/coal-map-survey/blob/7e5e96eef85707f287df4a65cd35a882bd53e421/coal-comparison.md) | [coal-comparison](https://raw.githubusercontent.com/answer112/coal-map-survey/7e5e96eef85707f287df4a65cd35a882bd53e421/coal-comparison.zip) | 2,335,346 |
| 9 | [Fixed records and new descriptions](https://github.com/answer112/coal-map-survey/blob/b5c4f21f20dde69b8dc4e10f8b5db9d93e2e33b4/coal-list.md) | [coal-list](https://raw.githubusercontent.com/answer112/coal-map-survey/b5c4f21f20dde69b8dc4e10f8b5db9d93e2e33b4/coal-list.zip) | 30,224,037 |
| 10 | [Selecting two compatible footprints per record](https://github.com/answer112/coal-map-survey/blob/a6ecbab8dd4970843c0be832642ad525bf2d99c3/coal-pairs.md) | [coal-pairs](https://raw.githubusercontent.com/answer112/coal-map-survey/a6ecbab8dd4970843c0be832642ad525bf2d99c3/coal-pairs.zip) | 647,614 |
| 11 | [Record geometry, spatial checks and additional descriptions](https://github.com/answer112/coal-map-survey/blob/5d830c9e3f1f56ec3ccce798a05d2b71f48723b1/coal-audit.md) | [coal-audit](https://raw.githubusercontent.com/answer112/coal-map-survey/5d830c9e3f1f56ec3ccce798a05d2b71f48723b1/coal-audit.zip) | 22,679,533 |
| 12 | [Reference masks and repeated comparisons](https://github.com/answer112/coal-map-survey/blob/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.md) | [coal-trace](https://raw.githubusercontent.com/answer112/coal-map-survey/9c8aafa0638bf42abb2954150ba09e0def94d169/coal-trace.zip) | 1,692,897 |
| 13 | [Which pixels and which records change](https://github.com/answer112/coal-map-survey/blob/428dd060f2d68990820a6f7f5e8b81d25595c955/coal-scope.md) | [coal-scope](https://raw.githubusercontent.com/answer112/coal-map-survey/428dd060f2d68990820a6f7f5e8b81d25595c955/coal-scope.zip) | 5,846,702 |
| 14 | [Shared edits, reference footprints and contacts](https://github.com/answer112/coal-map-survey/blob/da6395d270259ef76270998d0468b665d872a6bc/coal-edits.md) | [coal-edits](https://raw.githubusercontent.com/answer112/coal-map-survey/da6395d270259ef76270998d0468b665d872a6bc/coal-edits.zip) | 75,479 |
| 15 | [Selection rules and geographic refits](https://github.com/answer112/coal-map-survey/blob/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.md) | [coal-stability](https://raw.githubusercontent.com/answer112/coal-map-survey/4429addde513dab991082b3a39365b5c36ab0e1b/coal-stability.zip) | 20,890,337 |
| 16 | [Inspection budgets and component connectivity](https://github.com/answer112/coal-map-survey/blob/9af436b6628b6c6c7c1e68abcbb2e5c3db1e190e/coal-inspection.md) | [coal-inspection](https://raw.githubusercontent.com/answer112/coal-map-survey/9af436b6628b6c6c7c1e68abcbb2e5c3db1e190e/coal-inspection.zip) | 221,297 |
| 17 | [Paths, merged footprints and inspection order](https://github.com/answer112/coal-map-survey/blob/d67b607b184305049c974d33673b1ba5653361ce/coal-paths.md) | [coal-paths](https://raw.githubusercontent.com/answer112/coal-map-survey/d67b607b184305049c974d33673b1ba5653361ce/coal-paths.zip) | 536,084 |
| 18 | [Path support across descriptions and inspection budgets](https://github.com/answer112/coal-map-survey/blob/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.md) | [coal-screening](https://raw.githubusercontent.com/answer112/coal-map-survey/86a6eab11ae7011b720b6bb0672e982c445ef302/coal-screening.zip) | 280,978 |
| 19 | [Limits on the number of records with traceable changes](https://github.com/answer112/coal-map-survey/blob/19e5211249f16b32a0d463a8a14fd52534d408cd/coal-limits.md) | [coal-limits](https://raw.githubusercontent.com/answer112/coal-map-survey/19e5211249f16b32a0d463a8a14fd52534d408cd/coal-limits.zip) | 138,914 |
| 20 | [Screening individual records and retaining full inventories](https://github.com/answer112/coal-map-survey/blob/92dcf78ce06f8599e627e599f500bec01c9a0aec/coal-direct.md) | [coal-direct](https://raw.githubusercontent.com/answer112/coal-map-survey/92dcf78ce06f8599e627e599f500bec01c9a0aec/coal-direct.zip) | 284,383 |

## SHA-256 digests

The following list can be saved in the directory that holds the ZIPs and used with a SHA-256 checksum utility.

```text
42ae962d3b0642241dbcfdcf3bc21bc3d51f66f420b20d952de2cfdc96b36fc6  coal-geometry.zip
54eeec9a7be9e398f01cbae5788cc4b5a745175fb8b19bd87c453cef836f0143  coal-records.zip
46fd925bfe623937237b5cde617312ea1b4db8bca47b9df8d75f5780a062d425  coal-calculations.zip
b5c4b009f783a91ba8e26d18098c6c6f7dc91d00122e50922c17b0d36fe6f2f2  coal-updates.zip
da56f9a8025b58ba646cf8ac6a38ab556d8e56211c7a0ce118e3993d895563d6  coal-windows.zip
1dd749947945f9b820e48d587b8eb72518e0ab34e62bdbf6e8802c3da72dacf6  coal-display.zip
654bd0caf87cf72844fe650877aa5cd805391c46f07419cf382572da7ca41066  coal-shape.zip
cf44a83c39a6fdff0f5e106c7669fd72f4836551512d415fbd2faeaf292b266c  coal-comparison.zip
97570ba25e21cc6aa4b99de6fb8c6121e10516ac9f83b98e96e1694e9af3539f  coal-list.zip
0ffe47aef68566382bae0b3d110ed88123efb4593bb42b6950b606650632e8d0  coal-pairs.zip
d4fac01865cd2853f77eea174347cc9d37de986dbb7bb532fa183c08192be662  coal-audit.zip
a59f98442396b0978ca6e5168217e5646c884c24ae665fe1364f14e8a1e36fae  coal-trace.zip
f5bad7e939e9ef4f38fdac7e9b8c8dc00bf787468bc26e138f8fc8853f8e0f40  coal-scope.zip
f1dbd194c9c6167bdaf82f03e0a85d865a6b8ff267ec6e176c77385edbafdb25  coal-edits.zip
8174e3bbc438ad86064c61d1a6ba1f187262a0ebe3d3ac1e33a4925a8b790396  coal-stability.zip
e57a80d3c3f3adf2b925d95137fa7bbb5b20438fa0dc9d0bd6eabbc8af033231  coal-inspection.zip
874a8e9a47e080e734e7f5b10b9780756f1021074e190db7c6110c27f9252ec0  coal-paths.zip
3bed3f4966a8ff1e236c4e657105e50e931206ff8d6c25f815d39ac06c239020  coal-screening.zip
df43ea5e19b5052611b7be856ff2dff43495fa78abe646bee055a1c5aa4bc34c  coal-limits.zip
4f0d1c8df05e41db0ef24125fb374b0486b947a7a121656bef4aae61eb16beac  coal-direct.zip
```

