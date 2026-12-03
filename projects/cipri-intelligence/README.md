# CIPRI INTELLIGENCE

A reproducible machine-learning baseline using scikit-learn. The project demonstrates a complete small ML workflow: stratified train/test split, feature standardisation, logistic regression, deterministic random seed and evaluation with accuracy, ROC-AUC and a classification report.

## Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
cipri-intelligence --seed 42
pytest
```

The bundled dataset is scikit-learn's Wisconsin breast-cancer teaching dataset. This is strictly a public educational benchmark, **not a medical diagnostic tool**. Metrics are meaningful only in the context of this dataset and split; they do not establish clinical validity or fairness in deployment.
