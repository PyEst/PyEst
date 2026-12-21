# Tasks

## 1. Project Setup & Scaffolding

- [ ] 1.1 Initialize project structure: create `statistics/`, `ui/`, `core/`, `app.py`, `requirements.txt` or `pyproject.toml` and verify expected directories exist — `ls source/` shows all new directories and files
- [ ] 1.2 Add PyQt6, pandas, numpy, matplotlib, python-dateutil as dependencies via `uv` and verify `uv pip list` shows all installed — `uv pip install --python venv/bin/python pandas numpy matplotlib python-dateutil pyqt6` completes without errors

## 2. Model Layer — Statistical Computation (Pure Python)

- [ ] 2.1 Create `statistics/model.py` with `compute_mean()` function accepting a pandas DataFrame column and returning the arithmetic mean — unit test passes: `pytest tests/test_model.py::test_compute_mean`
- [ ] 2.2 Add `compute_median()` function — unit test passes: `pytest tests/test_model.py::test_compute_median`
- [ ] 2.3 Add `compute_mode()` function — unit test passes: `pytest tests/test_model.py::test_compute_mode`
- [ ] 2.4 Add `compute_variance()` function — unit test passes: `pytest tests/test_model.py::test_compute_variance`
- [ ] 2.5 Add `compute_std_dev()` function — unit test passes: `pytest tests/test_model.py::test_compute_std_dev`
- [ ] 2.6 Add `compute_quantile()` function — unit test passes: `pytest tests/test_model.py::test_compute_quantile`
- [ ] 2.7 Add `compute_covariance()` function — unit test passes: `pytest tests/test_model.py::test_compute_covariance`
- [ ] 2.8 Add `compute_correlation()` function — unit test passes: `pytest tests/test_model.py::test_compute_correlation`
- [ ] 2.9 Add `perform_linear_regression()` function — unit test passes: `pytest tests/test_model.py::test_perform_linear_regression`
- [ ] 2.10 Add CSV loading helper `load_csv()` that returns a pandas DataFrame from a file path — unit test passes: `pytest tests/test_model.py::test_load_csv`

## 3. ViewModel Layer — Signal/Slot Bridge

- [ ] 3.1 Create `core/viewmodel.py` with a `StatisticViewModel` QObject that connects Model results to UI signals — instantiation without QApplication raises no errors; `pytest -q` passes on ViewModel smoke test
- [ ] 3.2 Add signal for computation completion and emit after each Model call — signal emits exactly one time per computation
- [ ] 3.3 Add property bindings for current CSV path and loaded DataFrame — setting path triggers signal emission

## 4. View Layer — PyQt6 GUI Components

- [ ] 4.1 Create `ui/main_window.py` with QMainWindow showing menu bar: File, Central Tendency, Dispersion, Inference, Graphs — window opens without crash
- [ ] 4.2 Add File menu with "Carregar Arquivo" and "Salvar" actions — file dialog opens when clicking "Carregar Arquivo"
- [ ] 4.3 Add Central Tendency submenu items: Média, Mediana, Quantil, Moda — each action triggers ViewModel computation call
- [ ] 4.4 Add Dispersion submenu items: Amplitude, Variância, Desvio Padrão, Desvio Absoluto, Covariância, Correlação — each action triggers ViewModel computation call
- [ ] 4.5 Add Inference submenu item: Regressão Linear — dialog opens with X/Y variable selection comboboxes
- [ ] 4.6 Add Graphs submenu item: Gráficos — dialog opens with graph type combobox, variable selection, and plot button
- [ ] 4.7 Add scrollable QTextEdit output area in main window central widget — computation results append to output area
- [ ] 4.8 Add graph rendering using matplotlib FigureCanvasQTAgg within Qt — bar chart displays correctly for sample data

## 5. Application Orchestration & Integration

- [ ] 5.1 Create `app.py` entry point with QApplication instantiation and MainWindow.show() — running `python app.py` launches the application window
- [ ] 5.2 Wire File → "Carregar Arquivo" action to file dialog → load CSV → update ViewModel path — selected CSV path appears in ViewModel property
- [ ] 5.3 Wire ViewModel computation signals to MainWindow output area — computed results appear in output text area
- [ ] 5.4 Wire Graph dialog plot button to matplotlib rendering — plot window shows for all 8 supported chart types
- [ ] 5.5 Run full integration test: load CSV → select mean → see result → save output → verify saved file content — all steps complete without exceptions

## 6. Verification & Testing

- [ ] 6.1 Write `pytest` tests for every Model function covering edge cases (empty data, single value, missing columns) — all tests pass
- [ ] 6.2 Verify no circular imports between `statistics/`, `core/`, `ui/` modules — `python -c "import app"` runs without ImportError
- [ ] 6.3 Verify PyQt6 window renders on both light and dark desktop themes — window displays correctly on current environment

## 7. Migration & Cleanup

- [ ] 7.1 Archive the change after project review requirements are satisfied
- [ ] 7.2 Verify archived result matches all spec requirements
