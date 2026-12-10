# MIMIC-III OOD Baseline Results

## Experimental setup

Dataset: MIMIC-III in-hospital mortality benchmark

- Total samples: 21,139 ICU stays
- Train: 14,681
- Validation: 3,222
- Test: 3,236
- Model features: 588
- Features were reconstructed following the MIMIC benchmark / Trust Issues feature representation.
- Preprocessing was fitted using ID training data only.
- OOD discrimination is evaluated using AUROC.
- OOD AUROC interpretation:
  - 0.5 = approximately random discrimination
  - > 0.5 = OOD samples generally receive higher uncertainty / novelty scores
  - < 0.5 = uncertainty tends to move in the opposite direction

## Mortality prediction baseline

Logistic Regression in-domain mortality AUROC:

**0.8371**

This shows that good predictive discrimination does not necessarily imply good OOD uncertainty estimation.

## OOD detection results

| OOD subgroup | LogReg | PPCA | Autoencoder |
|---|---:|---:|---:|
| Emergency / Urgent admissions | 0.515 | 0.613 | **0.666** |
| Elective admissions | 0.309 | **0.541** | 0.533 |
| Black / African American | 0.462 | **0.484** | 0.478 |
| White | **0.512** | 0.503 | 0.494 |
| Female | **0.523** | 0.500 | 0.497 |
| Male | 0.461 | 0.508 | **0.514** |
| Acute and unspecified renal failure | **0.613** | 0.565 | 0.573 |
| Hypertension with complications / secondary hypertension | 0.495 | 0.496 | **0.499** |

## Baselines

### Logistic Regression

Uses predictive uncertainty derived from the mortality classifier.

Scoring methods tested:
- predictive entropy
- max-probability uncertainty

Both produced the same OOD AUROC rankings for this binary classification task.

### PPCA

Probabilistic Principal Component Analysis is used as a density-estimation baseline.

MIMIC configuration:
- components: 15

Novelty score:
- negative log probability / negative sample likelihood

Intuition: patients with low probability under the learned ID distribution are treated as more unusual.

### Autoencoder

The autoencoder learns to reconstruct ID training samples.

MIMIC configuration:
- hidden size: 75
- latent dimension: 15
- epochs: 10
- batch size: 64

Novelty score:
- reconstruction error

Intuition: an unfamiliar patient should be reconstructed less accurately and therefore receive a larger novelty score.

## Preliminary finding

The three baseline approaches show substantially different behaviour across OOD subgroups, and no method consistently discriminates all OOD groups well.

PPCA and the Autoencoder improve detection for some shifts, particularly admission-type shifts, but several demographic and diagnosis-based groups remain close to random AUROC.

This provides motivation for investigating an alternative uncertainty measure for tree-based models that directly considers how far a query sample lies from the distribution of training samples associated with its leaf node.

## Current limitations

The reconstructed dataset currently supports eight OOD subgroup definitions.

The following Trust Issues groups have not yet been reconstructed:
- Thyroid disorders
- Epilepsy / convulsions
- Newborn admissions (separate group/file in the original implementation)

These can be added later for a more complete reproduction.
