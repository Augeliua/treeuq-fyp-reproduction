# Evaluation Metrics

The project requires evaluation at three different levels:

1. predictive performance,
2. uncertainty / OOD detection,
3. eventual prediction-interval quality.

## 1. Predictive Performance

### Mortality AUROC

AUROC evaluates how well the underlying classifier distinguishes patients who die in hospital from those who survive.

This is important because an uncertainty method should not be evaluated independently of the predictive model it is attached to.

Current Logistic Regression mortality AUROC:

- AUROC: 0.8371

Interpretation:

- 0.5 = random discrimination
- 1.0 = perfect discrimination

This metric answers:

"Does the underlying model predict mortality well?"

## 2. OOD / Uncertainty Detection

### OOD AUROC — Primary Metric

OOD AUROC measures whether the uncertainty or novelty score ranks OOD samples above ID samples.

Labels:

- ID = 0
- OOD = 1

Higher uncertainty / novelty scores should correspond to OOD samples.

Interpretation:

- 0.5 = random OOD discrimination
- > 0.5 = OOD samples tend to receive higher uncertainty
- < 0.5 = uncertainty tends to move in the wrong direction
- 1.0 = perfect ID/OOD separation

This is currently the primary metric for comparing:

- Logistic Regression uncertainty
- PPCA
- Autoencoder
- TreeUQ

### AUPRC — Secondary Metric

Area Under the Precision-Recall Curve can be reported as a secondary OOD metric.

It is useful because the OOD groups differ substantially in size, so AUROC alone may hide performance issues in imbalanced settings.

This metric answers:

"When the method identifies samples as OOD, how useful are those rankings under class imbalance?"

AUPRC should be added in later experiments once the main prototype is stable.

## 3. Prediction Interval Evaluation

The eventual TreeUQ goal is to produce a probability interval rather than only a point prediction.

Once lower and upper probability bounds are implemented, two metrics are particularly important.

### Prediction Interval Coverage

Coverage measures the proportion of outcomes that fall within the predicted interval.

A useful interval should achieve its intended nominal coverage level.

For example, if an interval is designed for 90% coverage, approximately 90% of relevant observations should be covered.

This answers:

"Are the intervals statistically reliable?"

### Mean Prediction Interval Width

Interval width measures how wide the prediction intervals are on average.

Narrower intervals are preferable when coverage remains adequate.

This answers:

"How precise are the intervals?"

Coverage and interval width must be considered together.

An extremely wide interval may achieve high coverage but provide little useful information.

## Evaluation Strategy

### Current prototype stage

Primary:
- OOD AUROC

Supporting:
- mortality AUROC

### Later prediction-interval stage

Evaluate:
- predictive AUROC
- OOD AUROC
- prediction interval coverage
- mean interval width

AUPRC can also be added as a secondary OOD metric, particularly because the OOD subgroup sizes are imbalanced.
