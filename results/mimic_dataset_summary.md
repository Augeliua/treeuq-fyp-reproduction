# MIMIC dataset summary

## Final verified counts

```text
Train:       14,681
Validation:   3,222
Test:         3,236
Total:       21,139
```

## Final generated table shapes

```text
Train: (14681, 622)
Val:   (3222, 622)
Test:  (3236, 622)
```

## Model feature count

```text
588 temporal features
```

## Output path on the working machine

```text
~/treeuq-fyp/data/trustissues-mimic/not_scaled
```

## GitHub-safe evidence to keep

Safe to commit:

- this aggregate summary;
- preprocessing scripts;
- exact command history;
- package/environment manifests;
- repository commit hashes;
- screenshots showing aggregate progress/counts if desired;
- non-patient-level logs.

Do not commit:

- raw MIMIC data;
- `mimic3-root`;
- `in-hospital-mortality`;
- generated Trust Issues CSVs;
- any patient-level or row-level derived outputs.
