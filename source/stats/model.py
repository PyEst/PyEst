"""Pure statistical model (no GUI imports)."""
import numpy as np
import pandas as pd


def _series(data, column=None):
    if column is not None:
        df = data if isinstance(data, pd.DataFrame) else pd.DataFrame(data)
        if column not in df.columns:
            raise KeyError(f"column not found: {column}")
        s = df[column]
    elif isinstance(data, pd.DataFrame):
        s = data.select_dtypes(include="number")
        if s.empty: raise ValueError("no numeric columns")
        return s
    else:
        s = pd.Series(data)
    return s.dropna()

def _numeric(data, column=None):
    s = _series(data, column)
    if isinstance(s, pd.DataFrame):
        return s
    s = pd.to_numeric(s, errors="coerce").dropna()
    if s.empty: raise ValueError("empty or non-numeric data")
    return s

def load_csv(path):
    df = pd.read_csv(path)
    if df.empty and len(df.columns)==0: raise ValueError("empty CSV")
    return df

def compute_mean(data, column=None): return _numeric(data, column).mean()
def compute_median(data, column=None): return _numeric(data, column).median()
def compute_mode(data, column=None):
    s=_numeric(data,column); return s.mode() if isinstance(s,pd.Series) else s.mode()
def compute_variance(data, column=None): return _numeric(data, column).var()
def compute_std_dev(data, column=None): return _numeric(data, column).std()
def compute_quantile(data, column=None, q=0.5):
    if not 0<=q<=1: raise ValueError("q must be in [0,1]")
    return _numeric(data, column).quantile(q)
compute_amplitude=lambda data,column=None: _numeric(data,column).max()-_numeric(data,column).min()
compute_mean_absolute_deviation=lambda data,column=None: (_numeric(data,column)-_numeric(data,column).mean()).abs().mean()
def compute_covariance(data, column_x=None, column_y=None):
    df=_numeric(data,column_x) if column_y is None else data
    if column_y is None: return df.cov()
    return _numeric(data,column_x).cov(_numeric(data,column_y))
def compute_correlation(data, column_x=None, column_y=None, method="pearson"):
    if column_y is None: return _numeric(data,column_x).corr(method=method)
    return _numeric(data,column_x).corr(_numeric(data,column_y), method=method)
def perform_linear_regression(data, column_x, column_y):
    x=_numeric(data,column_x); y=_numeric(data,column_y)
    if len(x)!=len(y): raise ValueError("x and y length mismatch")
    slope, intercept = np.polyfit(x.astype(float), y.astype(float), 1)
    return {"slope": float(slope), "intercept": float(intercept),
            "equation": f"y = {slope} * x + {intercept}", "r_squared": float(np.corrcoef(x,y)[0,1]**2) if len(x)>1 else float("nan")}
