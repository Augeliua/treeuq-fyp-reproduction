# MIMIC-III preprocessing — successful command log

This document contains only the pipeline steps that ultimately produced the verified 21,139-sample in-hospital mortality dataset.

## 1. Prepare raw MIMIC files

The downloaded archive was:

```text
mimic-iii-clinical-database-1.4.zip
```

The required benchmark tables were extracted and decompressed into:

```text
~/treeuq-fyp/data/mimic-iii-1.4/mimic-iii-clinical-database-1.4/
```

Required tables:

```text
ADMISSIONS.csv
CHARTEVENTS.csv
DIAGNOSES_ICD.csv
D_ICD_DIAGNOSES.csv
ICUSTAYS.csv
LABEVENTS.csv
OUTPUTEVENTS.csv
PATIENTS.csv
```

## 2. Activate environment

```bash
conda activate trustissues
cd ~/treeuq-fyp/mimic3-benchmarks
```

## 3. Extract subjects

```bash
python -m mimic3benchmark.scripts.extract_subjects \
~/treeuq-fyp/data/mimic-iii-1.4/mimic-iii-clinical-database-1.4 \
~/treeuq-fyp/data/mimic3-root
```

For the long full run, the job was also successfully run under `nohup` so closing the terminal would not stop it:

```bash
nohup python -m mimic3benchmark.scripts.extract_subjects \
~/treeuq-fyp/data/mimic-iii-1.4/mimic-iii-clinical-database-1.4 \
~/treeuq-fyp/data/mimic3-root \
> ~/treeuq-fyp/data/extract_subjects.log 2>&1 &
```

Progress could be checked with:

```bash
pgrep -af "mimic3benchmark.scripts.extract_subjects"
tail -n 20 ~/treeuq-fyp/data/extract_subjects.log
```

## 4. Validate events

```bash
python -m mimic3benchmark.scripts.validate_events \
~/treeuq-fyp/data/mimic3-root
```

This completed over all eligible subjects.

## 5. Extract ICU episodes

```bash
python -m mimic3benchmark.scripts.extract_episodes_from_subjects \
~/treeuq-fyp/data/mimic3-root
```

This created episode-level files and chronologically sorted time-series data by `Hours`.

## 6. Official train/test split

```bash
python -m mimic3benchmark.scripts.split_train_and_test \
~/treeuq-fyp/data/mimic3-root
```

## 7. Create in-hospital mortality task

```bash
python -m mimic3benchmark.scripts.create_in_hospital_mortality \
~/treeuq-fyp/data/mimic3-root \
~/treeuq-fyp/data/in-hospital-mortality
```

Verified output:

```text
Train samples before train/validation split: 17,903
Test samples: 3,236
Total: 21,139
```

Line-count verification:

```bash
wc -l \
~/treeuq-fyp/data/in-hospital-mortality/train/listfile.csv \
~/treeuq-fyp/data/in-hospital-mortality/test/listfile.csv
```

Expected line counts including header:

```text
17904 train/listfile.csv
3237  test/listfile.csv
```

## 8. Official benchmark train/validation split

```bash
python -m mimic3models.split_train_val \
~/treeuq-fyp/data/in-hospital-mortality
```

Verification:

```bash
wc -l \
~/treeuq-fyp/data/in-hospital-mortality/train_listfile.csv \
~/treeuq-fyp/data/in-hospital-mortality/val_listfile.csv \
~/treeuq-fyp/data/in-hospital-mortality/test_listfile.csv
```

Verified line counts including header:

```text
14682 train_listfile.csv
3223  val_listfile.csv
3237  test_listfile.csv
```

Therefore:

```text
Train: 14,681
Validation: 3,222
Test: 3,236
Total: 21,139
```

## 9. Build Trust Issues-compatible representation

Run the FYP reconstruction script:

```bash
cd ~/treeuq-fyp/mimic3-benchmarks
python ~/treeuq-fyp/scripts/build_trustissues_mimic.py
```

Verified successful output:

```text
DONE
Train: (14681, 622)
Val  : (3222, 622)
Test : (3236, 622)
Total: 21139
Model features: 588
Output: /home/angelina/treeuq-fyp/data/trustissues-mimic/not_scaled
```

## 10. Final output location

```text
~/treeuq-fyp/data/trustissues-mimic/not_scaled/
```

Contains:

```text
train_data_processed_w_static.csv
val_data_processed_w_static.csv
test_data_processed_w_static.csv
```

These are local restricted / derived data files and should **not** be pushed to GitHub.
