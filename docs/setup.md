# Setup notes

## Repositories

The work used two upstream repositories:

```text
~/treeuq-fyp/ehr_ood_detection
~/treeuq-fyp/mimic3-benchmarks
```

Verified commits recorded during the work:

```text
Pacmed/ehr_ood_detection: 838c23f
YerevaNN/mimic3-benchmarks: ea0314c
```

You can record them again at any time with:

```bash
cd ~/treeuq-fyp/ehr_ood_detection
git rev-parse HEAD

cd ~/treeuq-fyp/mimic3-benchmarks
git rev-parse HEAD
```

## Conda environment

Environment name:

```text
trustissues
```

Activate with:

```bash
conda activate trustissues
```

The upstream Trust Issues stack uses an older Python environment; the successful run was performed under Python 3.7.x.

For an exact reproducibility snapshot from the working machine, export the environment rather than guessing package versions:

```bash
conda activate trustissues
conda env export > ~/treeuq-fyp-reproduction/environment-lock.yml
```

For a cleaner human-readable environment history:

```bash
conda env export --from-history > ~/treeuq-fyp-reproduction/environment.yml
```

Commit both only if they do not contain machine-specific secrets or private paths.

## Useful verification commands

```bash
python --version
conda info --envs

cd ~/treeuq-fyp/ehr_ood_detection
git rev-parse --short HEAD

cd ~/treeuq-fyp/mimic3-benchmarks
git rev-parse --short HEAD
```
