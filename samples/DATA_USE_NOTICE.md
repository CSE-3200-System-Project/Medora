# Prescription image data-use notice

**Archive and scope clarification, 23 December 2026.** The authors report voluntary anonymous form submission, no deployment use of directly contributed images, and detector training attributed to public Roboflow data. The unfinished OCR register contains saved outputs for 34 unique records classified as direct contributions and 69 classified as dataset-sourced. These provisional classifications refer to offline development, with adjudication incomplete and detector-training membership unverified. The current prescription evaluation uses synthetic fixtures. A review found raw OCR-derived outputs in 726 files (including duplicates) in the deposited v1.0.5 archive, also bundled as a full source archive in the v6 capsule input. Original prescription images were withheld. Complete masking and permission for redistribution of the raw outputs remain unverified. The v1.0.6 archive excludes the identified historical output files. Access correction of the earlier deposits remains a separate matter. Earlier release-exclusion statements below describe the intended scope.

This notice describes the historical 105-record prescription-image register. The
source images are restricted research material. The original notice flagged names,
registration numbers, clinic details, and dates as possible identifiers in the
archived files. The authors report voluntary anonymous form submission and pre-masking
for directly contributed prescriptions. Earlier accounts describe research-use permission.
Complete masking and the scope of subsequent processing remain unverified. An audit found
capture-date metadata in some archived copies. Upstream participant consent remains
unverified. The current prescription software tests use independently rendered fictional
fixtures. The corrected local extraction replay bypasses the historical detector.

## Provenance

The corpus is of **mixed provenance**. All 105 records were classified on 2026-08-04:

1. **Directly collected — 35 records** (`RX-0001..RX-0010`, `RX-0041..RX-0053`,
   `RX-0072..RX-0083`). Prescriptions belonging to the authors, their family members,
   and neighbours. Volunteers chose to share these copies through an anonymous form.
2. **Publicly released dataset — 70 records** (`RX-0011..RX-0040`, `RX-0054..RX-0071`,
   `RX-0084..RX-0105`). Obtained from the *Prescription Computer Vision Dataset* by
   Jannat, published on Roboflow Universe as `jannat-nmkds/prescription-3xf5s` v1
   (213 images) under **CC BY 4.0**, and reached this project through the derivative
   export `sarwad/prescription-oeiss-f5hvb` v1.

Per-record provenance is recorded in
`tests/benchmarks/datasets/ocr_corpus_manifest.json`, together with the classification
method. Records not individually classified carry `provenance_reviewed: false` and block
the corpus freeze, so the split between the two sources cannot be left unstated at
release.

**How the split was determined.** The Roboflow export pipeline resizes every image to
exactly 640×640 with white edge fill. The 70 records at that resolution were classified
as dataset-sourced; the remaining 35 carry native camera dimensions (4624×3468,
960×1280, 4000×3000). The two sets fall in contiguous ingestion-order blocks, which
corroborates the split independently of pixel size. The discriminator identifies images
that passed through a Roboflow export rather than their ultimate origin: an
author-collected photograph routed through the same workspace would be classified as
dataset-sourced. That is the conservative direction of error, because it declines to
assert patient consent for a record rather than assuming it.

## Attribution required for the dataset-sourced subset

CC BY 4.0 obliges attribution. Any use or redistribution of `RX-0011..RX-0040`,
`RX-0054..RX-0071`, or `RX-0084..RX-0105`, or of annotations derived from them, must
credit:

> *Prescription Computer Vision Dataset* by Jannat, Roboflow Universe,
> `jannat-nmkds/prescription-3xf5s` v1, licensed under CC BY 4.0.
> <https://universe.roboflow.com/jannat-nmkds/prescription-3xf5s>

CC BY 4.0 provides copyright permissions. Participant consent, privacy rights and
other research requirements must be assessed separately. The recovered v1 training
export is identified in the detector provenance record, which cites a separate
MedicalImage listing. File-level links between that export and this register remain unverified.

## Approval basis

**No institutional review board or research ethics committee reviewed this collection.**
The work was carried out as an undergraduate software project. The authors document
voluntary anonymous submission for the direct contributions.

## Research-use and release scope

The journal's prescription evaluation uses synthetic images. Any future sharing of corpus files or
derived images needs its own assessment of identifiability, consent scope, and
applicable permissions. For public-source images, record the publisher's licence
and assess participant privacy separately.

## Scope of permitted use

These images are **not** covered by Medora's AGPL-3.0-only software licence or by the open license
applied to release-reviewed annotations and aggregate benchmark results. Raw OCR or
provider responses, prelabels, crops, bounding boxes, and other derived artifacts that
reproduce or reveal identifiers are governed by this same notice.

Access does not grant permission to re-identify, contact, profile, discriminate against,
or otherwise harm a depicted or named person. Users must not combine the images with
other data for re-identification. Secondary use must remain within applicable law,
ethics requirements, and the scope of the underlying consent.

Report suspected misuse or accidental exposure through the support contact in
`CITATION.cff`. Public availability cannot guarantee downstream deletion after a
download; this limitation must be explained to data subjects and archive users.
