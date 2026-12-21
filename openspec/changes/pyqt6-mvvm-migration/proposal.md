# Proposal

## Why

PyEst is a statistical analysis tool that has been maintained since 2018 using Tkinter, a very outdated GUI toolkit. The application currently suffers from a monolithic codebase (538 lines in a single file), global state everywhere, and no separation of concerns. This makes adding new features difficult, testing nearly impossible, and the user interface feels dated. A modern rewrite is needed to:

1. Use PyQt6 for a professional, responsive desktop interface
2. Apply MVVM (Model-View-ViewModel) pattern for testable, modular code
3. Enable offline desktop use with proper architecture
4. Create a foundation for future statistical capabilities

## What Changes

- **Migrate from Tkinter to PyQt6** — entire GUI rewritten with modern widgets, layouts, and signals/slots
- **Refactor to MVVM pattern** — separate Model (data/statistics), View (Qt widgets/QWidgets), and ViewModel (binders/logic) layers
- **Split monolithic source/PyEst.py into modules** — statistical models, UI components, and application orchestration
- **Preserve all current functionality** — central tendency, dispersion, correlation, regression, chart types (bar, hist, box, scatter, kde, etc.), CSV import/export
- **Add proper testing structure** — unit tests for statistical functions, no GUI dependencies in test layer
- **Modern project tooling** — uv-based virtual environments, proper dependency management

## Capabilities

### New Capabilities

- `statistics/model`: Statistical computation layer (pure Python, no GUI) — provides all current statistical measures (mean, median, mode, variance, std deviation, correlation, regression, quantiles, etc.) as testable functions
- `statistics/view`: PyQt6-based View layer — all UI windows, widgets, dialogs, and chart rendering using Qt's graphics framework
- `statistics/viewmodel`: MVVM bridge — connects statistical model outputs to View widgets via PyQt signals/slots and property bindings
- `application/orchestration`: Application entry point, main window, file dialog integration, and app lifecycle management

### Modified Capabilities

- N/A — no existing OpenSpec capabilities in the project; this is a greenfield migration

## Impact

- **Code organization**: 538-line monolith → modular package structure under `source/` or `pyest/`
- **GUI framework**: Tkinter 8.5 → PyQt6 6.12 with modern look and feel
- **Testability**: Previously impossible (GUI-coupled logic) → pure statistical functions testable with pytest
- ** extensibility**: Adding new charts/statistics requires adding model functions + View widgets, not modifying one giant file
- **Dependencies**: Add PyQt6, python-dateutil; keep pandas, numpy, matplotlib for data handling and charts
- **User experience**: Modern academic-tool interface (clean typography, proper spacing, professional dialogs) vs current plain Tkinter look
