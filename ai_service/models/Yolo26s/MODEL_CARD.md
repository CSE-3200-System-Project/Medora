# Medora supplied YOLO26s prescription-region detector

**Archive and scope clarification, 23 December 2026.** The authors report voluntary anonymous form submission, no deployment use of directly contributed images, and detector training attributed to public Roboflow data. The unfinished OCR register contains saved outputs for 34 unique records classified as direct contributions and 69 classified as dataset-sourced. These provisional classifications refer to offline development, with adjudication incomplete and detector-training membership unverified. The current prescription evaluation uses synthetic fixtures. A review found raw OCR-derived outputs in 726 files (including duplicates) in the deposited v1.0.5 archive, also bundled as a full source archive in the v6 capsule input. Original prescription images were withheld. Complete masking and permission for redistribution of the raw outputs remain unverified. The v1.0.6 archive excludes the identified historical output files. Access correction of the earlier deposits remains a separate matter. Earlier release-exclusion statements below describe the intended scope.

## Current artifacts and use

Architecture: Ultralytics YOLO26s, object detection, seven labels in order: Date,
Frequency, Lines, Medication, Passport-as2v, Pilgrim, Quantity. The application uses
Medication (index 3) as the prescription text-region parent class. The inherited label
names are not a declaration that private passport/identity images are distributed.

ONNX input: float32 RGB `[1,3,640,640]`, scaled to `[0,1]`; output `[1,300,6]` end-to-end
detection rows. Use the application's existing resize/coordinate mapping in
`ai_service/app/yolo.py`, not an invented new preprocessing pipeline.

- PT SHA-256: `5976dfe367bc4586b9c4c908570b03af17bfbacd1240ae52b8a615e9292f33a2`
- ONNX SHA-256: `476ed2eaacaa8452ddc96a3a18e38b5cb60237c8cf14b78473cf314cecfdf2a8`
- Private v1 training notebook SHA-256:
  `75435c7dbb16e52a5e5a9675ed7bf4c546b1f27e38e47e7ed9c0c05395d9c88e`

Checksums were recorded prospectively, not at training. Copying the same bytes from Colab
does not change their checksum. Retraining or a new export may change it. Permission for
retention and distribution requires its own assessment.

**22 December 2026 evaluation clarification.** The historical checkpoint remains recorded
in the archived software. The reported synthetic local OCR correction uses a detector-free
path. A network-disabled replay reproduced v6 extraction scores with no Medora detector
weights mounted and detector entry points disabled. The submission supplement contains the
verification receipt and training-lineage addendum.

## Training recipe and dataset availability

The released checkpoint matches the run logged with
`Prescription.v1-version-01_test.yolo26.zip`. The recovered Roboflow version 1 export
contains 5,768 training, 96 validation and 64 test images. Its SHA-256 is
`dbbf00f2286b7bd1b0384af2d41187516a651e0ccbd7515cab2a8bd518d02441`.
Its export notes record auto-orientation, 640×640 fitting with white padding, contrast
stretching and four generated variants per training source image.

The notebook logs Colab NVIDIA T4, Python 3.12.12, PyTorch 2.10.0+cu128, Ultralytics
8.4.21, 40 epochs, 640-pixel input, batch 16, seed 0 and deterministic training. Supplied
PT metadata independently records 8.4.21, detect/yolo26s, epochs 40, batch 16, image
size 640, seed 0, deterministic true and `/content/datasets/data.yaml`. That path does
not itself identify a Roboflow version.

The v1 notebook log names the archive and records 96 validation images with 1,290
annotations, matching the recovered files. All four logged validation metrics agree
with the released checkpoint's trace across all 40 epochs at the displayed precision.
The notebook recorded the export name and split counts. The archive checksum was
computed during recovery. The v2 notebook and its 4,805/513/128 split match a separate
checkpoint, `Yolo26s-prescription-5-dataset-2.pt`, with a different checksum. The
sanitized recipe in this directory is derived from the v1 notebook.

## Prospective verification and limitations

`docs/softwarex/generated/detector_metadata_inspection.json` records inspected metadata.
The ONNX identifies export library 8.4.19 and date 2026-03-19. The supplied PT and ONNX
have **204 matching named parameter tensors**, all agreeing exactly after standard PT
fusion in the verification environment. This links the currently supplied learned
parameters; it is not proof of the historical dataset/export process. The remaining
ONNX initializers are not asserted identical by this comparison.

Three non-patient synthetic inputs produce finite `[1,300,6]` outputs in both runtimes.
Raw row-wise predictions are not allclose; near-zero-confidence top-k rows differ while
confidence-vector differences are below 9×10^-8 in these probes. Consequently
full prediction equivalence is not claimed. The report retains both positive parameter
agreement and negative raw-output agreement; it is not an accuracy benchmark.

The v1 checkpoint's embedded precision of 0.96210, recall of 0.95353, mAP50 of
0.97719 and mAP50–95 of 0.68073 describe its historical validation split. The v2
notebook's metrics belong to the separate v2 run. The article reports the released
ONNX check and OCR scores on rendered fixtures. The historical test splits and
clinical handwriting are outside the reported measurements.

Intended use: experimental research integration, with mandatory user review of extracted
medication text. Handwritten OCR remains the paper's negative finding. See
AUTHOR_DISTRIBUTION_DECISION.md for private-image exclusion and DISTRIBUTION.md for
the AGPL/source distribution route.

## Reproducing artifact inspection without private images

Create an isolated environment and install the verification pins in
`tools/softwarex/requirements-detector-verification.txt` (CPU torch/torchvision index noted
there). The metadata inspector uses ONNX Runtime without executing arbitrary checkpoint
pickle globals. The numerical comparison loads the trusted author-provided PT through
Ultralytics.

```powershell
python tools/softwarex/inspect_detector_artifacts.py --pt ai_service/models/Yolo26s/Yolo26s-prescription-5.pt --onnx ai_service/models/Yolo26s/Yolo26s-prescription-5.onnx --output detector-metadata.json
python tools/softwarex/verify_detector_pair.py --pt ai_service/models/Yolo26s/Yolo26s-prescription-5.pt --onnx ai_service/models/Yolo26s/Yolo26s-prescription-5.onnx --output detector-pair.json
```

For a new prospective export, copy the frozen checkpoint to a new directory first and run
`yolo export model=<copy.pt> format=onnx imgsz=640 batch=1 opset=12 dynamic=False half=False simplify=True`.
Record the new hash and export environment as a new artifact. Do not overwrite the supplied
file or call this proof of the old historical export. Training uses the output-free
notebook and private authorized dataset access. Exact retraining cannot be reproduced from
the public package because the images are intentionally withheld.
