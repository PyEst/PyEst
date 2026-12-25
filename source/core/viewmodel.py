from PyQt6.QtCore import QObject, pyqtSignal, pyqtProperty
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from stats import model

def _fmt(v):
    try: return f"{float(v):.4g}"
    except (TypeError, ValueError): return str(v)

def to_table(label, result):
    import pandas as pd
    if isinstance(result, dict):
        return label, ["Parâmetro", "Valor"], [[str(k), _fmt(v)] for k, v in result.items()]
    if isinstance(result, pd.DataFrame):
        rows = [[str(idx)] + [_fmt(v) for v in row] for idx, row in zip(result.index, result.to_numpy())]
        return label, [""] + [str(c) for c in result.columns], rows
    if isinstance(result, pd.Series):
        return label, ["Variável", "Valor"], [[str(k), _fmt(v)] for k, v in result.items()]
    return label, ["Valor"], [[_fmt(result)]]

class StatisticViewModel(QObject):
    computation_completed = pyqtSignal(str)
    result_table_ready = pyqtSignal(str, list, list)
    csv_path_changed = pyqtSignal(str)
    data_changed = pyqtSignal(object)
    error_occurred = pyqtSignal(str)
    
    def __init__(self, parent=None):
        super().__init__(parent); self._csv_path=""; self._data=None; self._last_result=""
    
    @property
    def csv_path(self): return self._csv_path
    
    @csv_path.setter
    def csv_path(self, path):
        self._csv_path=path; self.csv_path_changed.emit(path)
        if path:
            try:
                self._data=model.load_csv(path); self.data_changed.emit(self._data)
            except Exception as e: self.error_occurred.emit(str(e))
    @property
    def dataframe(self): return self._data
    @property
    def last_result(self): return self._last_result
    def _emit(self, label, func):
        try:
            if self._data is None: raise ValueError("Nenhum CSV carregado")
            result=func(self._data); text=f"{label}:\n{result}"
            self._last_result=text; self.computation_completed.emit(text)
            title, cols, rows = to_table(label, result); self.result_table_ready.emit(title, cols, rows); return result
        except Exception as e:
            self.error_occurred.emit(str(e)); raise
    def compute_mean(self, col=None): return self._emit("Média", lambda d: model.compute_mean(d,col))
    def compute_median(self, col=None): return self._emit("Mediana", lambda d: model.compute_median(d,col))
    def compute_mode(self, col=None): return self._emit("Moda", lambda d: model.compute_mode(d,col))
    def compute_variance(self, col=None): return self._emit("Variância", lambda d: model.compute_variance(d,col))
    def compute_std_dev(self, col=None): return self._emit("Desvio Padrão", lambda d: model.compute_std_dev(d,col))
    def compute_quantile(self, col=None, q=0.5): return self._emit("Quantil", lambda d: model.compute_quantile(d,col,q))
    def compute_amplitude(self, col=None): return self._emit("Amplitude", lambda d: model.compute_amplitude(d,col))
    def compute_mean_absolute_deviation(self, col=None): return self._emit("Desvio Absoluto", lambda d: model.compute_mean_absolute_deviation(d,col))
    def compute_covariance(self): return self._emit("Covariância", lambda d: model.compute_covariance(d))
    def compute_correlation(self): return self._emit("Correlação", lambda d: model.compute_correlation(d))
    def compute_summary(self): return self._emit("Resumo", lambda d: d.describe())
    def perform_linear_regression(self, x, y): return self._emit("Regressão Linear", lambda d: model.perform_linear_regression(d,x,y))
    def columns(self): return list(self._data.columns) if self._data is not None else []
