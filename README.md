# TreeUQ FYP — Trust Issues / MIMIC-III Reproduction

This repository documents the reproducible preprocessing work used to prepare the MIMIC-III in-hospital mortality benchmark for the public `Pacmed/ehr_ood_detection` ("Trust Issues") codebase.

## Purpose

The public Trust Issues repository expects preprocessed MIMIC CSVs such as:

- `train_data_processed_w_static.csv`
- `val_data_processed_w_static.csv`
- `test_data_processed_w_static.csv`

but the public repository does not include the MIMIC script that generated those files.

This repo records the reproducible bridge built from:

1. the official `YerevaNN/mimic3-benchmarks` pipeline;
2. the benchmark's official feature extractor;
3. the exact 588 MIMIC feature names bundled with `Pacmed/ehr_ood_detection`.

## External repositories used

- Trust Issues / EHR OOD detection: `Pacmed/ehr_ood_detection`
  - commit used during setup: `838c23f`
- MIMIC benchmark: `YerevaNN/mimic3-benchmarks`
  - commit used during setup: `ea0314c`

Keep those repositories separate from this repository so that upstream code and FYP code remain clearly distinguishable.

## Final verified dataset

The official MIMIC in-hospital mortality task produced:

| Split | Samples |
|---|---:|
| Train | 14,681 |
| Validation | 3,222 |
| Test | 3,236 |
| **Total** | **21,139** |

The reconstructed Trust Issues representation contains **588 model features**.

Final generated CSV shapes:

| Split | Shape |
|---|---|
| Train | `(14681, 622)` |
| Validation | `(3222, 622)` |
| Test | `(3236, 622)` |

The extra columns beyond the 588 model features contain the target and static / subgroup information used downstream by the Trust Issues code.

## Reproduction flow

```text
Raw MIMIC-III 1.4
    ↓
extract_subjects
    ↓
validate_events
    ↓
extract_episodes_from_subjects
    ↓
split_train_and_test
    ↓
create_in_hospital_mortality
    ↓
split_train_val
    ↓
official MIMIC benchmark feature extractor
    ↓
exact 588 Trust Issues temporal features
    + static / subgroup information
    ↓
Trust Issues-compatible CSVs
```

See [`docs/mimic_preprocessing.md`](docs/mimic_preprocessing.md) for the exact successful command sequence.

## Important reproducibility note

The final bridge script in `scripts/build_trustissues_mimic.py` is a reconstruction of a preprocessing step that is not present in the public Trust Issues repository.

The 588 temporal features are not invented: they are produced using the official MIMIC benchmark feature extractor and reordered to the exact feature names stored in `common_mimic_params.pkl`.

The static / subgroup columns are reconstructed from verified MIMIC benchmark outputs and the raw MIMIC admissions table where required.

## Data governance

**Do not commit or distribute MIMIC patient-level data.**

This repository intentionally excludes:

- raw MIMIC CSVs and ZIPs;
- per-subject / per-episode benchmark data;
- generated row-level CSVs;
- any other patient-level derived dataset.

Only code, aggregate counts, documentation and non-sensitive logs should be version-controlled.

## Resume commands

After reopening Ubuntu / WSL:

```bash
conda activate trustissues
cd ~/treeuq-fyp/ehr_ood_detection
```

The long preprocessing stages do not need to be rerun if the generated files are still present locally.
