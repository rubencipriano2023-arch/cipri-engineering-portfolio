from cipri_intelligence.model import train_and_evaluate

def test_training_is_reproducible_and_metrics_are_valid():
    _, first = train_and_evaluate(42)
    _, second = train_and_evaluate(42)
    assert first.accuracy == second.accuracy
    assert 0.0 <= first.accuracy <= 1.0
    assert 0.0 <= first.roc_auc <= 1.0
    assert first.train_size + first.test_size == 569
