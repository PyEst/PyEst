import os, sys, pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "source"))
import pandas as pd
from stats import model

@pytest.fixture
def df(): return pd.DataFrame({"x":[1,2,3,4],"y":[2,4,6,8]})
def test_compute_mean(df): assert model.compute_mean(df,"x")==2.5
def test_compute_median(df): assert model.compute_median(df,"x")==2.5
def test_compute_mode(): assert model.compute_mode([1,2,2,3]).iloc[0]==2
def test_compute_variance(df): assert model.compute_variance(df,"x")==pytest.approx(1.6666667)
def test_compute_std_dev(df): assert model.compute_std_dev(df,"x")==pytest.approx(1.2909944)
def test_compute_quantile(df): assert model.compute_quantile(df,"x",0.5)==2.5
def test_compute_covariance(df): assert model.compute_covariance(df,"x","y")==pytest.approx(3.3333333)
def test_compute_correlation(df): assert model.compute_correlation(df,"x","y")==pytest.approx(1.0)
def test_perform_linear_regression(df):
    r=model.perform_linear_regression(df,"x","y"); assert r["slope"]==pytest.approx(2) and r["intercept"]==pytest.approx(0)
def test_load_csv(tmp_path):
    p=tmp_path/"a.csv"; p.write_text("x,y\n1,2\n3,4\n"); assert list(model.load_csv(p).columns)==["x","y"]
def test_empty_raises(): pytest.raises(ValueError, model.compute_mean, [])
def test_single_value(): assert model.compute_mean([5])==5 and model.compute_median([5])==5
def test_missing_column(df): pytest.raises(KeyError, model.compute_mean, df, "nope")
def test_bad_quantile(df): pytest.raises(ValueError, model.compute_quantile, df, "x", 2)
