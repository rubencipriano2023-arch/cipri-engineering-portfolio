"""Train and evaluate a transparent baseline classifier on a bundled demo dataset."""
from dataclasses import dataclass
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

@dataclass
class Evaluation:
    accuracy: float
    roc_auc: float
    report: str
    train_size: int
    test_size: int

def train_and_evaluate(seed: int = 42) -> tuple[object, Evaluation]:
    dataset = load_breast_cancer()
    X_train, X_test, y_train, y_test = train_test_split(
        dataset.data, dataset.target, test_size=0.25, random_state=seed, stratify=dataset.target
    )
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=3000, random_state=seed))
    model.fit(X_train, y_train)
    predicted = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]
    result = Evaluation(
        accuracy=float(accuracy_score(y_test, predicted)),
        roc_auc=float(roc_auc_score(y_test, probabilities)),
        report=classification_report(y_test, predicted, target_names=dataset.target_names),
        train_size=len(X_train), test_size=len(X_test),
    )
    return model, result
