import numpy as np
from ml.data import apply_label
from sklearn.ensemble import RandomForestClassifier
from ml.model import train_model
from ml.model import compute_model_metrics


# Test that predictions convert to correct salary labels
def test_apply_labels():
    assert apply_label(np.array([1])) == ">50K"
    assert apply_label(np.array([0])) == "<=50K"


# Test that the model uses the Random Forest algorithm
def test_train_model():
    X = np.array([[1, 2], [3, 4]])
    y = np.array([0, 1])
    model = train_model(X, y)
    assert isinstance(model, RandomForestClassifier)


# Test that the models performance metrics are calc correct
def test_compute_model_metrics():
    y = np.array([0, 1, 0, 1])
    preds = np.array([0, 1, 0, 1])

    precision, recall, fbeta = compute_model_metrics(y, preds)

    assert precision == 1.0
    assert recall == 1.0
    assert fbeta == 1.0
