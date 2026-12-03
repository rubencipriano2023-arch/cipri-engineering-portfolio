# ML workflow and interpretation

1. Load a documented public benchmark dataset.
2. Split into training and hold-out test partitions with stratification.
3. Fit `StandardScaler` and logistic regression as one pipeline, preventing preprocessing leakage from the test set.
4. Evaluate once on the held-out partition using accuracy and ROC-AUC.
5. Fix the seed so the experiment is reproducible.

**Accuracy** is the fraction of correct predictions. **ROC-AUC** measures ranking discrimination across classification thresholds. Neither metric alone captures calibration, subgroup performance, operational costs or clinical usefulness. Next steps: nested cross-validation, calibration curves, confusion-matrix cost analysis, explainability and dataset-card documentation.
