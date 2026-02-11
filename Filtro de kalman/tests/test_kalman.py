import pandas as pd
from kalman.kalman import simple_kalman


def test_simple_kalman_length():
    df = pd.read_csv('data/sample_data.csv')
    meas = df['measurement'].values
    preds = simple_kalman(meas)
    assert len(preds) == len(meas)
