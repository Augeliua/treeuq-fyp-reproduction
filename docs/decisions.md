# Decisions and findings

## Why a bridge script was required

The public Trust Issues repository references MIMIC files such as:

```text
train_data_processed_w_static.csv
val_data_processed_w_static.csv
test_data_processed_w_static.csv
```

but no public MIMIC preprocessing script in that repository was found that creates them.

The repository does, however, include:

- `common_mimic_params.pkl` with the exact 588 feature names;
- MIMIC mappings used downstream by the models / OOD experiments.

The official `mimic3-benchmarks` repository contains the feature extractor needed to produce the same temporal summary pattern.

## Exact temporal representation

The verified Trust Issues feature list contains:

```text
14 variables × 7 temporal windows × 6 statistics = 588 features
```

Temporal windows:

```text
full
first 10%
first 25%
first 50%
last 10%
last 25%
last 50%
```

Statistics:

```text
min
max
mean
standard deviation
skew
count
```

The public feature-name file preserves the benchmark's spelling `Glascow` for Glasgow Coma Scale variables, and also escapes `%` in the stored feature names.

## 14 temporal variables

```text
Diastolic blood pressure
Fraction inspired oxygen
Glascow coma scale eye opening
Glascow coma scale motor response
Glascow coma scale total
Glascow coma scale verbal response
Glucose
Heart Rate
Mean blood pressure
Oxygen saturation
Respiratory rate
Systolic blood pressure
Temperature
pH
```

The standard MIMIC benchmark also exposes Capillary refill rate, Height and Weight, but those are not among the 588 temporal Trust Issues features.

## Important implementation corrections discovered

During reconstruction, several assumptions were explicitly checked and corrected:

- GCS values can be categorical strings such as `1 No Response`; therefore the official benchmark categorical conversion must be used rather than direct `float()` conversion.
- The feature-name pickle uses `Glascow`, matching the benchmark typo.
- `phenotype_labels.csv` is not keyed by `ICUSTAY_ID`; static / phenotype information should instead be recovered from verified episode-level benchmark data or rebuilt with official benchmark helpers.
- `ADMISSION_TYPE` is sourced from raw `ADMISSIONS.csv` using `HADM_ID`.
- Episode time series are sorted chronologically by `Hours` by the benchmark before feature extraction.

## What is upstream vs reconstructed

Upstream / official:

- raw-to-benchmark MIMIC pipeline;
- train/test and train/validation benchmark splitting;
- categorical conversion;
- benchmark temporal feature extractor;
- exact Trust Issues feature names.

Reconstructed for this FYP:

- the bridge assembling the official benchmark temporal features plus the static / subgroup fields expected by the public Trust Issues repository.

This distinction should be stated clearly in reports and supervisor updates.
