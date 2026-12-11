# Supervisor Check-in Notes

## What has been completed

### Dataset

MIMIC-III in-hospital mortality benchmark has been reproduced using the feature representation required by the Trust Issues implementation.

Current dataset:

- 21,139 ICU stays
- 14,681 training samples
- 3,222 validation samples
- 3,236 test samples
- 588 model features

### Baselines

The following uncertainty / OOD baselines have been reproduced:

- Logistic Regression predictive uncertainty
- Probabilistic PCA (PPCA)
- Autoencoder reconstruction error

They have been evaluated across eight currently available OOD subgroups.

### Proposed Tree-Based Method

A first prototype of the proposed leaf-distribution uncertainty method has been implemented.

Current procedure:

1. Train a decision tree on ID training data.
2. Route training samples to their corresponding leaves.
3. Estimate the feature distribution within each leaf.
4. Route a query to its corresponding leaf.
5. Measure how far the query lies from the training-sample distribution within that leaf.
6. Use this distance as an uncertainty / novelty score.
7. Evaluate the score using OOD AUROC.

Two versions have been tested:

- unweighted diagonal Mahalanobis-style distance
- distance weighted using fixed feature-importance values from the trained tree

## Preliminary Results

Mean OOD AUROC across eight OOD groups:

- LogReg: 0.486
- PPCA: 0.526
- Autoencoder: 0.532
- TreeUQ unweighted: 0.544
- TreeUQ feature-weighted: 0.518

The unweighted prototype currently has the highest mean OOD AUROC.

However, performance is heterogeneous across different OOD subgroups and no method consistently performs best.

Fixed feature-importance weighting does not consistently improve performance.

## Interpretation of Feature Weighting Result

Standard decision-tree feature importance measures the contribution of features to the predictive task.

A feature that is not useful for mortality prediction may receive very low or zero importance even if that feature contains useful information for detecting distribution shift.

Therefore, prediction-oriented feature importance may not necessarily be the optimal weighting scheme for OOD uncertainty estimation.

This motivates investigating more appropriate weighting schemes later.

## Evaluation Metrics

Current comparison:

- mortality AUROC for predictive discrimination
- OOD AUROC as the primary uncertainty / OOD metric

Future prediction-interval evaluation:

- prediction interval coverage
- mean prediction interval width

AUPRC can also be added as a secondary OOD metric due to subgroup imbalance.

## Current Limitations

1. The TreeUQ prototype uses a diagonal Mahalanobis-style approximation rather than a full covariance matrix.

2. Tree hyperparameters have not yet been tuned.

3. Fixed feature importance is currently based on standard tree feature importance.

4. Distance has not yet been converted into statistically meaningful upper and lower probability bounds.

5. The current MIMIC reconstruction supports eight OOD groups; thyroid disorders, epilepsy / convulsions and the separate newborn group remain unresolved.

6. Results are preliminary and should not yet be interpreted as general evidence that TreeUQ outperforms existing methods.

## Next Technical Steps

After supervisor feedback:

1. investigate full or regularized covariance Mahalanobis distance;
2. investigate alternative feature-weighting schemes;
3. determine a principled mapping from distance to prediction-interval bounds;
4. evaluate interval coverage and width;
5. expand experiments and conduct robustness / hyperparameter analysis.
