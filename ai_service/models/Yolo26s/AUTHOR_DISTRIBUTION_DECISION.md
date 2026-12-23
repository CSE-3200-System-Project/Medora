# Author-supplied distribution decision — 28 September 2026

**Archive and scope clarification, 23 December 2026.** The authors report voluntary anonymous form submission, no deployment use of directly contributed images, and detector training attributed to public Roboflow data. The unfinished OCR register contains saved outputs for 34 unique records classified as direct contributions and 69 classified as dataset-sourced. These provisional classifications refer to offline development, with adjudication incomplete and detector-training membership unverified. The current prescription evaluation uses synthetic fixtures. A review found raw OCR-derived outputs in 726 files (including duplicates) in the deposited v1.0.5 archive, also bundled as a full source archive in the v6 capsule input. Original prescription images were withheld. Complete masking and permission for redistribution of the raw outputs remain unverified. The v1.0.6 archive excludes the identified historical output files. Access correction of the earlier deposits remains a separate matter. Earlier release-exclusion statements below describe the intended scope.

**Training provenance update, 13 December 2026.** The recovered v1 export and notebook
identify the run that produced the released checkpoint. All 40 validation epochs match
the v1 trace. The v2 notebook and export referenced in the original decision belong to a
separate checkpoint. See [the model card](MODEL_CARD.md) for the recovered split counts,
archive checksum and verification scope.

**Current evaluation scope.** The earlier distribution decision records the
corresponding author's authorization to release the supplied weights. No independently
issued institutional decision or complete source-permission record has been verified.
The corrected local prescription extraction uses fictional test inputs and reproduces
its scores without the historical weights.

The corresponding author has identified the supplied PT and ONNX artifacts as the
project's prescription-region detector, identified the corrected training notebook and
Roboflow workspace dataset version 2, and explicitly instructed that the detector weights
may be distributed. The author states that this is both the author and institution's
decision. This records that statement; it is not a separately issued ethics-committee
approval letter or approval number.

The author reports research-use consent for friend/family prescription contributions,
not permission to distribute those images. **No private prescription images, dataset
exports, notebook image outputs, consent forms or identifying annotations are included.**
The original notebook is retained in author-controlled storage; only an output-free
code/markdown recipe is included. Keeping those images private is the intended release
scope, not a missing public-data upload task.

Public-source attribution: MedicalImage, *Prescription Dataset*, Roboflow Universe,
https://universe.roboflow.com/medicalimage-z4t5b/prescription-oeiss , CC BY 4.0 as displayed
on the source project. Author workspace:
https://app.roboflow.com/sarwads-workspace/prescription-oeiss-f5hvb-v8dd2/2 . The original
project's exact forked version/export hash and the private export's historical hash were
not supplied. Source-project counts and workspace-generated image counts must not be
treated as the same dataset snapshot.

The supplied artifacts identify Ultralytics AGPL-3.0. Medora is therefore distributed
under AGPL-3.0-only with corresponding application/training/inference source; see
DISTRIBUTION.md and the root `LICENSE.txt`.
