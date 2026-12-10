# Preliminary TreeUQ Results

## Method

A decision tree classifier was trained on the ID MIMIC-III training samples.

For each leaf, the distribution of training samples was approximated using the feature-wise mean and variance.

For each query sample, uncertainty was measured using its distance from the training-sample distribution in its assigned leaf.

Two versions were evaluated:

1. Unweighted diagonal Mahalanobis-style distance
2. Feature-weighted diagonal Mahalanobis-style distance

For the weighted version, fixed feature-importance values obtained from the trained decision tree were used as feature weights.

These experiments use a diagonal approximation and therefore do not yet incorporate the full feature covariance matrix.

## OOD AUROC Results

| OOD subgroup | Unweighted | Feature-weighted | Change |
|---|---:|---:|---:|
| Emergency / Urgent admissions | 0.652 | 0.542 | -0.110 |
| Elective admissions | 0.571 | 0.422 | -0.149 |
| Black / African American | 0.503 | 0.560 | +0.057 |
| White | 0.503 | 0.498 | -0.005 |
| Female | 0.506 | 0.500 | -0.006 |
| Male | 0.516 | 0.493 | -0.023 |
| Acute and unspecified renal failure | 0.568 | 0.603 | +0.035 |
| Hypertension with complications / secondary hypertension | 0.533 | 0.526 | -0.008 |

## Preliminary Finding

Fixed tree feature-importance weighting does not consistently improve OOD discrimination.

It improves performance for some groups, including Black/African American and acute renal failure, but substantially reduces performance for Emergency/Urgent and Elective admissions.

One possible explanation is that standard tree feature importance is optimized for the predictive task rather than OOD detection. Features not used by the tree receive zero importance and therefore contribute nothing to the weighted distance, even if they contain useful information about distribution shift.

This motivates investigating alternative weighting schemes later.

## Current Limitations

- The current implementation uses feature-wise variances rather than the full covariance matrix.
- The distance has not yet been calibrated into prediction-interval bounds.
- Tree hyperparameters have not yet been tuned.
- Results are preliminary and intended as a proof of concept.
