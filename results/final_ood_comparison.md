# Final OOD Comparison for Supervisor Check-in

## OOD AUROC Comparison

Higher AUROC indicates better separation between ID and OOD samples.

| OOD subgroup | LogReg | PPCA | Autoencoder | TreeUQ Unweighted | TreeUQ Weighted |
|---|---:|---:|---:|---:|---:|
| Emergency / Urgent admissions | 0.515 | 0.613 | **0.666** | 0.652 | 0.542 |
| Elective admissions | 0.309 | 0.541 | 0.533 | **0.571** | 0.422 |
| Black / African American | 0.462 | 0.484 | 0.478 | 0.503 | **0.560** |
| White | **0.512** | 0.503 | 0.494 | 0.503 | 0.498 |
| Female | **0.523** | 0.500 | 0.497 | 0.506 | 0.500 |
| Male | 0.461 | 0.508 | 0.514 | **0.516** | 0.493 |
| Acute and unspecified renal failure | **0.613** | 0.565 | 0.573 | 0.568 | 0.603 |
| Hypertension with complications / secondary hypertension | 0.495 | 0.496 | 0.499 | **0.533** | 0.526 |

## Mean OOD AUROC Across 8 Groups

| Method | Mean AUROC |
|---|---:|
| LogReg | 0.486 |
| PPCA | 0.526 |
| Autoencoder | 0.532 |
| TreeUQ Unweighted | **0.544** |
| TreeUQ Weighted | 0.518 |

## Preliminary Observations

The unweighted TreeUQ prototype achieves the highest mean OOD AUROC across the eight currently available subgroups.

However, performance varies substantially by OOD type and the method does not dominate every subgroup.

The fixed feature-importance weighted version does not consistently improve performance. It improves some groups, such as Black/African American and acute renal failure, but substantially reduces performance for Emergency/Urgent and Elective admissions.

This suggests that standard tree feature importance, which is optimized for the predictive task, may not necessarily provide the best weighting for OOD detection.

These results should therefore be treated as preliminary proof-of-concept results rather than evidence that TreeUQ generally outperforms existing uncertainty methods.

## Important Experimental Notes

- All preprocessing is fitted using ID training data only.
- OOD AUROC uses OOD = 1 and ID = 0.
- Higher uncertainty / distance is interpreted as more OOD-like.
- TreeUQ currently uses a diagonal Mahalanobis-style distance based on feature-wise variance.
- Full covariance Mahalanobis distance has not yet been implemented.
- Tree hyperparameters have not yet been tuned.
- Standard decision-tree feature importance is used for the weighted version.
- The current dataset reconstruction supports eight OOD subgroup definitions.
